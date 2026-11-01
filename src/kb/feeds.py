"""Sync podcast RSS feeds into the episode catalog.

Feeds are untrusted and often broken, so parsing keeps whatever it can recover. An episode's
ID is assigned once per GUID and never changes, and an episode that drops out of a feed stays
in the catalog, because feeds often expose only their latest items.
"""

from __future__ import annotations

import hashlib
import json
import re
import threading
import time
from collections.abc import Iterator
from contextlib import suppress
from dataclasses import dataclass
from datetime import date, datetime
from email.utils import parsedate_to_datetime
from urllib.parse import urljoin

import httpx
from lxml import etree
from pydantic import BaseModel, Field
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_exponential

from kb.config import Paths
from kb.http import get, get_bounded
from kb.io import atomic_write_json, read_jsonl, write_jsonl
from kb.models import Episode, Show, TranscriptRef
from kb.textutil import decode_references, html_to_text, parse_ts, slugify

# IDs name files, and the longest such name, kb.io's temp file, adds 19 characters. A file name can
# hold 255 bytes, and because an ID is permanent, one too long would stay unusable for good.
MAX_ID_CHARS = 120
ID_COUNTER_ROOM = 10  # for the `-2` that tells apart two episodes with one title
ID_HASH_CHARS = 8
MAX_DESCRIPTION_CHARS = 20_000
MAX_DURATION_SEC = 7 * 24 * 3600
MAX_PAGES = 50
MAX_FEED_BYTES = 100 * 1024 * 1024  # Per page, decompressed.
MAX_SYNC_SEC = 300  # For the bodies of all of one show's pages together.
STATE_FILE = "feeds_state.json"
# Validators are opaque bytes that may be non-ASCII. This one maps every byte to one character,
# so they can sit in the JSON state file and go back to the server unchanged.
VALIDATOR_ENCODING = "latin-1"
DIRECTORY_URL = "https://itunes.apple.com/search"

ITUNES = "itunes"
CONTENT = "content"
DUBLIN_CORE = "purl.org/dc"
PODCAST = "podcast"
ATOM = "atom"

# What a bad page or directory answer raises. FeedError and pydantic errors are ValueErrors.
FETCH_ERRORS = (httpx.HTTPError, httpx.InvalidURL, ValueError)

# What _repair looks at: a CDATA section, a `<` that no XML name can follow, or an ampersand with
# the reference it starts, if any. `\Z` ends an unterminated section, so a hostile feed cannot
# force a rescan per `<![CDATA[`. Decimal lengths are bounded because int() refuses very long
# decimal strings.
_REPAIRABLE = re.compile(
    rb"<!\[CDATA\[.*?(?:\]\]>|\Z)"
    rb"|<(?![A-Za-z_:/!?\x80-\xff])"
    rb"|&(?:#(\d{1,7});|#x([0-9a-fA-F]+);|[A-Za-z]\w*;)?",
    re.DOTALL,
)
_BARE_CHARACTERS = {b"&": b"&amp;", b"<": b"&lt;"}
# The C0 controls XML forbids, then U+FFFE and U+FFFF as UTF-8.
_FORBIDDEN_CHARACTER = re.compile(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]|\xef\xbf[\xbe\xbf]")
# Only the first field may pass 59, because some hosts write 90 minutes as 90:00.
_DURATION = re.compile(r"\d{1,9}(?::[0-5]?\d){0,2}(?:\.\d{1,9})?", re.ASCII)

_state_lock = threading.Lock()


class FeedError(ValueError):
    """The fetched document is not a feed."""


@dataclass
class FeedParseResult:
    episodes: list[Episode]
    skipped: int
    next_url: str | None
    truncated: bool = False


@dataclass
class SyncResult:
    show_id: str
    status: str
    new: int = 0
    total: int = 0
    skipped: int = 0
    error: str | None = None


class DirectoryShow(BaseModel):
    """One show as the Apple Podcasts directory describes it."""

    name: str = Field(alias="collectionName")
    publisher: str = Field(default="", alias="artistName")
    apple_id: int = Field(alias="collectionId")
    feed_url: str | None = Field(default=None, alias="feedUrl")
    episode_count: int | None = Field(default=None, alias="trackCount")


class _DirectoryAnswer(BaseModel):
    results: list[DirectoryShow]


def describe_error(error: Exception) -> str:
    """Reduce an error to one line. httpx appends boilerplate, and some errors have no text."""
    return str(error).partition("\n")[0] or type(error).__name__


def _repair_match(match: re.Match[bytes]) -> bytes:
    if match[0] in _BARE_CHARACTERS:
        return _BARE_CHARACTERS[match[0]]
    digits = match[1] or match[2]
    if digits and 0xD800 <= int(digits, 16 if match[2] else 10) <= 0xDFFF:
        return b""
    return match[0]


def _repair(xml: bytes) -> bytes:
    """Fix what recovery handles badly.

    A bare ampersand is dropped with the text after it, so `Q&A` becomes `Q` and
    `a.mp3?x=1&y=2` becomes the broken `a.mp3?x=1=2`. A bare `<` is dropped alone, so `<2,300 MW`
    silently says the opposite. A surrogate reference, which is how some generators write an
    emoji, stays in the tree as bytes that lxml refuses to read. A character XML forbids abandons
    the CDATA section it is in, which loses the text before it and can turn a title into a
    permanent `-untitled` ID. Outside CDATA it costs only that character.
    """
    if b"\0" in xml[:4]:  # UTF-16 cannot be patched byte by byte.
        return xml
    return _REPAIRABLE.sub(_repair_match, _FORBIDDEN_CHARACTER.sub(b"", xml))


def _parse_xml(xml: bytes) -> etree._Element:
    repaired = _repair(xml)
    # The second pass is for a false label: utf-16 on UTF-8 bytes leaves libxml2 nothing to read.
    for encoding in (None, "utf-8"):
        # huge_tree lifts libxml2's limits, so entities stay unexpanded to rule out amplification.
        parser = etree.XMLParser(
            recover=True, huge_tree=True, resolve_entities=False, encoding=encoding
        )
        with suppress(etree.XMLSyntaxError):
            root = etree.fromstring(repaired, parser=parser)
            if root is not None:
                return root
    raise FeedError("not XML")


def _split_tag(tag: str) -> tuple[str, str]:
    """Return a tag's lowercase namespace and local name.

    Recovery leaves an undeclared prefix inside the tag, as in `itunes:duration`, so the
    prefix stands in for the namespace.
    """
    if tag.startswith("{"):
        namespace, _, local = tag[1:].partition("}")
    else:
        namespace, _, local = tag.rpartition(":")
    return namespace.lower(), local


def _children(
    parent: etree._Element, local: str, namespace: str | None = None
) -> Iterator[etree._Element]:
    """Yield children named `local` in a namespace containing `namespace`.

    With no `namespace`, only the parent's own namespace matches, so that `media:title`
    cannot stand in for `title`.
    """
    own_namespace, _ = _split_tag(parent.tag)
    for child in parent.iterchildren(etree.Element):
        child_namespace, child_local = _split_tag(child.tag)
        if child_local != local:
            continue
        if namespace in child_namespace if namespace else child_namespace == own_namespace:
            yield child


def _text(parent: etree._Element, local: str, namespace: str | None = None) -> str:
    """Return the first non-blank text among matching children, or an empty string."""
    for child in _children(parent, local, namespace):
        text = "".join(child.itertext()).strip()
        if text:
            return text
    return ""


def _title(item: etree._Element) -> str:
    """Return the title, decoding what would otherwise end up in a permanent episode ID.

    Unexpanded entities such as `&nbsp;` stay in the tree as text, and some feeds escape twice.
    """
    return decode_references(_text(item, "title"))


def _resolve(base_url: str, url: str | None) -> str | None:
    """Return `url` as an absolute URL, or None when it is blank or cannot be parsed."""
    url = (url or "").strip()
    if not url:
        return None
    try:
        return urljoin(base_url, url)
    except ValueError:
        return None


def _parse_date(value: str) -> date | None:
    for parser in (parsedate_to_datetime, datetime.fromisoformat):
        try:
            return parser(value).date()
        except (ValueError, OverflowError):
            continue
    return None


def _item_date(item: etree._Element) -> date | None:
    return _parse_date(_text(item, "pubDate")) or _parse_date(_text(item, "date", DUBLIN_CORE))


def _parse_duration(value: str) -> int | None:
    """Return seconds for HH:MM:SS, MM:SS or bare seconds, or None for anything else.

    parse_ts is lenient for timestamps, where `3,600` would be a decimal comma, so the shape is
    checked first. A wrong duration is worse than none: it drives selection and the quality gate.
    """
    if not _DURATION.fullmatch(value):
        return None
    seconds = int(parse_ts(value))
    return seconds if 0 < seconds <= MAX_DURATION_SEC else None


def _parse_int(value: str) -> int | None:
    try:
        return int(value)
    except ValueError:
        return None


def _enclosure_url(item: etree._Element) -> str:
    """Return the first audio enclosure's URL, or else the first enclosure of any type."""
    fallback = ""
    for enclosure in _children(item, "enclosure"):
        url = (enclosure.get("url") or "").strip()
        if url and (enclosure.get("type") or "").startswith("audio/"):
            return url
        fallback = fallback or url
    return fallback


def _description(item: etree._Element) -> str:
    candidates = (
        _text(item, "encoded", CONTENT),
        _text(item, "summary", ITUNES),
        _text(item, "description"),
    )
    plain = map(html_to_text, candidates)
    return next((text for text in plain if text), "")[:MAX_DESCRIPTION_CHARS]


def _transcript_refs(item: etree._Element, base_url: str) -> list[TranscriptRef]:
    refs = []
    for tag in _children(item, "transcript", PODCAST):
        url = _resolve(base_url, tag.get("url"))
        if url:
            refs.append(
                TranscriptRef(
                    url=url,
                    mime=tag.get("type"),
                    language=tag.get("language"),
                    rel=tag.get("rel"),
                )
            )
    return refs


def _hash_guid(title: str, published: date) -> str:
    return hashlib.sha1(f"{title}|{published.isoformat()}".encode()).hexdigest()


def _within_cap(base: str, title: str) -> str:
    """Cut an ID to size. A hash of the full title keeps two cut IDs apart, and stable."""
    limit = MAX_ID_CHARS - ID_COUNTER_ROOM
    if len(base) <= limit:
        return base
    digest = hashlib.sha1(title.encode()).hexdigest()[:ID_HASH_CHARS]
    return f"{base[: limit - ID_HASH_CHARS - 1].rstrip('-')}-{digest}"


def _new_id(show_id: str, published: date, title: str, taken: dict[str, int]) -> str:
    """Return an unused ID. `taken` maps each ID in use to the next suffix to try after it.

    Remembering that suffix keeps a feed of one repeated title from being quadratic, and it
    cannot change the result, because every suffix below it is already taken.
    """
    base = _within_cap(f"{show_id}-{published.isoformat()}-{slugify(title)}", title)
    episode_id = base
    suffix = taken.get(base, 2)
    while episode_id in taken:
        episode_id = f"{base}-{suffix}"
        suffix += 1
    taken[episode_id] = 2
    taken[base] = suffix
    return episode_id


def _next_page(channel: etree._Element, base_url: str) -> str | None:
    with suppress(ValueError):  # A link that cannot be read cannot be followed, but items stand.
        for link in _children(channel, "link", ATOM):
            if link.get("rel") == "next":
                return _resolve(base_url, link.get("href"))
    return None


def _parse_item(
    item: etree._Element,
    show: Show,
    base_url: str,
    known: dict[str, Episode],
    taken: dict[str, int],
) -> Episode | None:
    """Build one episode, or return None when the item has no usable date."""
    published = _item_date(item)
    if published is None:
        return None
    title = _title(item)
    enclosure = _enclosure_url(item)
    link = _text(item, "link")
    # The raw enclosure URL, because a resolved one would change if the feed moved.
    guid = _text(item, "guid") or enclosure or link or _hash_guid(title, published)
    existing = known.get(guid)
    return Episode(
        id=existing.id if existing else _new_id(show.id, published, title, taken),
        show_id=show.id,
        guid=guid,
        title=title,
        date=published,
        duration_sec=_parse_duration(_text(item, "duration", ITUNES)),
        description=_description(item),
        link=_resolve(base_url, link),
        audio_url=_resolve(base_url, enclosure),
        season=_parse_int(_text(item, "season", ITUNES)),
        number=_parse_int(_text(item, "episode", ITUNES)),
        transcript_refs=_transcript_refs(item, base_url),
    )


def _ends_early(xml: bytes, root: etree._Element) -> bool:
    """Return whether `xml` stops before the end tag of `root`.

    Recovery closes whatever is open at the end, so a cut reads as a shorter feed. libxml2's own
    "premature end" error misses too many cuts to rely on: any inside a tag or a CDATA section,
    any after an unclosed tag, and any past the 100 errors it logs.
    """
    _, local = _split_tag(root.tag)
    end_tag = rb"</(?:[^\s<>:]+:)?" + re.escape(local.encode()) + rb"\s*>"
    return re.search(end_tag, xml.replace(b"\0", b"")) is None  # UTF-16 writes ASCII with NULs.


def parse_feed(xml: bytes, show: Show, base_url: str, known: dict[str, Episode]) -> FeedParseResult:
    """Parse one feed document. `known` maps catalogued GUIDs to their episodes.

    Items with no usable date, or that cannot be read, are skipped and counted. A document cut
    off before its end is read as far as it goes and flagged `truncated`, and its last item is
    skipped: the cut can leave that item with half a title or a fallback GUID, and both would
    outlive the repair, because IDs are permanent and episodes never leave the catalog. Raises
    FeedError when the document is not a feed.
    """
    root = _parse_xml(xml)
    channel = next(root.iter("{*}channel"), None)
    items = list(root.iter("{*}item"))
    if channel is None and not items:
        raise FeedError(f"not a feed: root element is {root.tag}")

    truncated = _ends_early(xml, root)
    whole_items = items[:-1] if truncated else items
    taken = {episode.id: 2 for episode in known.values()}
    episodes: dict[str, Episode] = {}
    skipped = len(items) - len(whole_items)
    for item in whole_items:
        try:
            episode = _parse_item(item, show, base_url, known, taken)
        except ValueError:  # Text lxml cannot decode, say. One item must not cost the feed.
            episode = None
        if episode is None:
            skipped += 1
        else:
            episodes.setdefault(episode.guid, episode)

    next_url = _next_page(root if channel is None else channel, base_url)
    return FeedParseResult(list(episodes.values()), skipped, next_url, truncated)


def _read_state(paths: Paths) -> dict[str, dict]:
    try:
        return json.loads((paths.catalog / STATE_FILE).read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {}  # The state only saves requests, so losing it costs one full fetch.


def _conditional_headers(paths: Paths, show: Show) -> dict[str, bytes]:
    entry = _read_state(paths).get(show.id, {})
    if entry.get("url") != show.rss:  # Validators belong to the URL that issued them.
        return {}
    # As bytes, because httpx refuses non-ASCII text. A character the encoding cannot hold came
    # from an older run, and replacing it just misses the match, which costs one full fetch.
    return {
        header: entry[key].encode(VALIDATOR_ENCODING, "replace")
        for header, key in (("If-None-Match", "etag"), ("If-Modified-Since", "last_modified"))
        if entry.get(key)
    }


def _store_validators(paths: Paths, show: Show, response: httpx.Response) -> None:
    response.headers.encoding = VALIDATOR_ENCODING
    with _state_lock:  # Workers share one state file, so this read and write must not interleave.
        state = _read_state(paths)
        state[show.id] = {
            "url": show.rss,
            "etag": response.headers.get("etag"),
            "last_modified": response.headers.get("last-modified"),
        }
        atomic_write_json(paths.catalog / STATE_FILE, state)


def _read_pages(
    client: httpx.Client,
    show: Show,
    first: tuple[httpx.Response, bytes],
    known: dict[str, Episode],
    deadline: float,
) -> tuple[dict[str, Episode], int, str | None]:
    """Read a feed from its first response, following next links until the end or a failure.

    Returns the episodes by GUID, the skipped item count and any error, so that the pages
    read before a failure are kept. Where pages overlap, the newer page's copy wins.
    """
    episodes: dict[str, Episode] = {}
    skipped = 0
    seen = {show.rss}
    url = show.rss
    for number in range(1, MAX_PAGES + 1):
        try:
            fetched = first if number == 1 else get_bounded(client, url, MAX_FEED_BYTES, deadline)
            response, body = fetched
            page = parse_feed(body, show, str(response.url), known | episodes)
        except FETCH_ERRORS as error:
            return episodes, skipped, f"page {number}: {describe_error(error)}"
        skipped += page.skipped
        for episode in page.episodes:
            episodes.setdefault(episode.guid, episode)
        if page.truncated:
            return episodes, skipped, f"page {number}: document ends early"
        url = page.next_url
        if url is None or url in seen:
            break
        seen.add(url)
    return episodes, skipped, None


def _catalog_order(episode: Episode) -> tuple[int, str]:
    """Newest first. Ties break on ID, so the bytes depend on neither feed nor arrival order."""
    return -episode.date.toordinal(), episode.id


def _sync(client: httpx.Client, show: Show, paths: Paths, force: bool, result: SyncResult) -> None:
    catalog_path = paths.catalog_episodes / f"{show.id}.jsonl"
    known = {episode.guid: episode for episode in read_jsonl(catalog_path, Episode)}
    result.total = len(known)

    # A missing catalog cannot be rebuilt from a 304, so it must not earn one.
    conditional = not force and catalog_path.exists()
    headers = _conditional_headers(paths, show) if conditional else {}
    deadline = time.monotonic() + MAX_SYNC_SEC
    response, body = get_bounded(client, show.rss, MAX_FEED_BYTES, deadline, headers=headers)
    if response.status_code == 304:
        result.status = "unchanged"
        return

    fetched, result.skipped, result.error = _read_pages(
        client, show, (response, body), known, deadline
    )
    if fetched or result.error is None:
        merged = known | fetched
        write_jsonl(catalog_path, sorted(merged.values(), key=_catalog_order))
        result.new = len(merged) - len(known)
        result.total = len(merged)
    if result.error is None:
        # Last, so that a run stopped before this reads the feed again instead of trusting it.
        _store_validators(paths, show, response)
        result.status = "synced"


def sync_show(client: httpx.Client, show: Show, paths: Paths, force: bool = False) -> SyncResult:
    """Fetch one show's feed and merge it into its catalog file.

    Failures are returned rather than raised, so that one show cannot abort a batch.
    """
    result = SyncResult(show.id, "failed")
    if not show.rss:
        result.status = "skipped"
        return result
    try:
        _sync(client, show, paths, force, result)
    except Exception as error:  # The batch boundary: a failure of any kind is this show's alone.
        result.error = describe_error(error)
    return result


def is_rate_limited(error: BaseException) -> bool:
    return isinstance(error, httpx.HTTPStatusError) and error.response.status_code == 403


# Apple refuses many uncached searches with a 403 that comes and goes: the same term can fail for
# two minutes and then succeed. kb.http rightly never retries a 403, which elsewhere is final.
@retry(
    retry=retry_if_exception(is_rate_limited),
    stop=stop_after_attempt(4),
    wait=wait_exponential(multiplier=5, max=20),
    reraise=True,
)
def search_directory(client: httpx.Client, term: str) -> list[DirectoryShow]:
    """Search the Apple Podcasts directory for shows matching `term`."""
    params = {"term": term, "media": "podcast", "entity": "podcast"}
    response = get(client, DIRECTORY_URL, params=params)
    return _DirectoryAnswer.model_validate_json(response.content).results
