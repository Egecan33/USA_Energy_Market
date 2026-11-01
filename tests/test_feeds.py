"""Tests for the podcast feed sync: parsing, merging, conditional GET and the CLI."""

import gzip
import json
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime
from pathlib import Path

import httpx
import pytest
import respx
import yaml
from typer.testing import CliRunner

import kb.commands.feeds
import kb.feeds
import kb.http
from kb.commands.feeds import NAME, app
from kb.config import get_paths
from kb.feeds import FeedError, SyncResult, parse_feed, search_directory, sync_show
from kb.http import make_client
from kb.io import read_jsonl
from kb.models import Episode, Segment, Show, Transcript, TranscriptRef
from kb.transcripts.store import has_transcript, save_transcript

FIXTURES = Path(__file__).parent / "fixtures" / "feeds"
FEED_URL = "https://feeds.example/gridtalk/rss.xml"
SHOW = Show(id="gridtalk", name="Grid Talk", rss=FEED_URL)

NAMESPACES = (
    'xmlns:atom="http://www.w3.org/2005/Atom" '
    'xmlns:content="http://purl.org/rss/1.0/modules/content/" '
    'xmlns:dc="http://purl.org/dc/elements/1.1/" '
    'xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" '
    'xmlns:podcast="https://podcastindex.org/namespace/1.0"'
)
PUB_DATE = "<pubDate>Tue, 03 Mar 2026 09:30:00 GMT</pubDate>"


def item(*tags: str, title: str = "An episode", guid: str = "g1", pub: str = PUB_DATE) -> str:
    """Build one RSS item. Pass guid="" or pub="" to leave that tag out."""
    guid_tag = f"<guid>{guid}</guid>" if guid else ""
    return f"<item><title>{title}</title>{guid_tag}{pub}{''.join(tags)}</item>"


def feed(*items: str, channel: str = "") -> bytes:
    body = "".join(items)
    return (
        f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" {NAMESPACES}><channel>'
        f"<title>Grid Talk</title>{channel}{body}</channel></rss>"
    ).encode()


def parse(xml: bytes, known: dict[str, Episode] | None = None):
    return parse_feed(xml, SHOW, FEED_URL, known or {})


def only_episode(*tags: str, **fields: str) -> Episode:
    result = parse(feed(item(*tags, **fields)))
    assert len(result.episodes) == 1
    return result.episodes[0]


@pytest.fixture(autouse=True)
def kb_root(tmp_path, monkeypatch):
    """Point every path at a temp tree and remove the politeness and retry delays."""
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    monkeypatch.setattr("kb.http.MIN_HOST_INTERVAL_SEC", 0)
    monkeypatch.setattr(kb.http.get.retry, "sleep", lambda _seconds: None)
    monkeypatch.setattr(kb.http.get_bounded.retry, "sleep", lambda _seconds: None)
    monkeypatch.setattr(kb.feeds.search_directory.retry, "sleep", lambda _seconds: None)
    return tmp_path


def sync(show: Show = SHOW, force: bool = False) -> SyncResult:
    with make_client() as client:
        return sync_show(client, show, get_paths(), force=force)


def catalog_path(show_id: str = "gridtalk") -> Path:
    return get_paths().catalog_episodes / f"{show_id}.jsonl"


def catalog(show_id: str = "gridtalk") -> list[Episode]:
    return read_jsonl(catalog_path(show_id), Episode)


def state_text() -> str:
    path = get_paths().catalog / "feeds_state.json"
    return path.read_text(encoding="utf-8") if path.exists() else "{}"


def ok(body: bytes) -> httpx.Response:
    return httpx.Response(200, content=body)


def origin(body: bytes, etag: str | None = '"v1"', last_modified: str | None = None):
    """Answer the way a feed host does: 304 when a validator matches, else the full document."""

    def respond(request: httpx.Request) -> httpx.Response:
        if etag and request.headers.get("if-none-match") == etag:
            return httpx.Response(304)
        if last_modified and request.headers.get("if-modified-since") == last_modified:
            return httpx.Response(304)
        headers = {"ETag": etag} if etag else {}
        if last_modified:
            headers["Last-Modified"] = last_modified
        return httpx.Response(200, content=body, headers=headers)

    return respond


def next_link(page: int) -> str:
    return f'<atom:link rel="next" href="{FEED_URL}?page={page}"/>'


def write_failure(*_args, **_kwargs):
    raise OSError("disk full")


# parse_feed: a realistic feed


def test_parse_feed_reads_every_field_of_a_full_item():
    result = parse((FIXTURES / "realistic.xml").read_bytes())

    assert result.skipped == 0
    assert result.next_url is None
    assert result.episodes[0] == Episode(
        id="gridtalk-2026-03-03-pjm-capacity-auction-what-the-2026",
        show_id="gridtalk",
        guid="gridtalk-0142",
        title="PJM Capacity Auction: What the 2026 Results Really Mean for Ratepayers",
        date=date(2026, 3, 3),
        duration_sec=3723,
        description="Prices cleared at $329 per MW-day.\n\nHere's why.",
        link="https://gridtalk.example/episodes/142",
        audio_url="https://cdn.example/gridtalk/142.mp3",
        season=4,
        number=142,
        transcript_refs=[
            TranscriptRef(
                url="https://cdn.example/gridtalk/142.vtt",
                mime="text/vtt",
                language="en",
                rel="captions",
            ),
            TranscriptRef(url="https://cdn.example/gridtalk/142.json", mime="application/json"),
            TranscriptRef(
                url="https://cdn.example/gridtalk/142.html", mime="text/html", language="en"
            ),
        ],
    )


def test_parse_feed_reads_sparser_items_and_ignores_channel_level_tags():
    _, second, third = parse((FIXTURES / "realistic.xml").read_bytes()).episodes

    assert second.id == "gridtalk-2026-02-20-ercot-the-heat-dome"
    assert second.title == "ERCOT & the Heat Dome"
    assert second.duration_sec == 2730
    assert second.description == "Scarcity pricing, explained."
    assert second.link is None
    assert second.season is None
    assert second.number is None
    assert second.transcript_refs == []
    assert third.duration_sec == 3600
    assert third.description == "Welcome to Grid Talk."


def test_item_without_enclosure_is_kept_with_no_audio():
    episode = only_episode("<link>https://gridtalk.example/post</link>")

    assert episode.audio_url is None
    assert episode.link == "https://gridtalk.example/post"


@pytest.mark.parametrize("raw", ["three", "1.5", ""])
def test_garbage_season_and_episode_numbers_become_none(raw):
    episode = only_episode(
        f"<itunes:season>{raw}</itunes:season>", f"<itunes:episode>{raw}</itunes:episode>"
    )

    assert (episode.season, episode.number) == (None, None)


def test_feed_with_a_default_namespace_is_read_like_plain_rss():
    xml = (
        b'<rss xmlns="http://backend.userland.com/rss2"><channel><item><title>Namespaced</title>'
        b"<guid>n1</guid><pubDate>Tue, 03 Mar 2026 09:30:00 GMT</pubDate>"
        b"<description>Body</description></item></channel></rss>"
    )

    episode = parse(xml).episodes[0]

    assert (episode.guid, episode.title, episode.description) == ("n1", "Namespaced", "Body")


def test_empty_channel_is_a_valid_feed_with_no_episodes():
    result = parse(feed())

    assert (result.episodes, result.skipped, result.next_url) == ([], 0, None)


# parse_feed: dates


@pytest.mark.parametrize(
    "tags",
    [
        "<pubDate>Tue, 03 Mar 2026 09:30:00 GMT</pubDate>",
        "<pubDate>\n  Tue, 03 Mar 2026 09:30:00 GMT\n</pubDate>",
        "<pubDate>2026-03-03T09:30:00Z</pubDate>",
        # The publisher's calendar day counts, not the UTC day it falls on.
        "<pubDate>Tue, 03 Mar 2026 23:30:00 -0500</pubDate>",
        "<dc:date>2026-03-03T09:30:00Z</dc:date>",
        "<dc:date>2026-03-03</dc:date>",
        "<pubDate>next Tuesday</pubDate><dc:date>2026-03-03T09:30:00+00:00</dc:date>",
        "<pubDate></pubDate><dc:date>2026-03-03</dc:date>",
    ],
)
def test_item_date_comes_from_pubdate_then_dc_date(tags):
    assert only_episode(tags, pub="").date == date(2026, 3, 3)


def test_pubdate_wins_over_dc_date():
    episode = only_episode("<dc:date>2020-01-01</dc:date>")

    assert episode.date == date(2026, 3, 3)


@pytest.mark.parametrize(
    "tags",
    [
        "",
        "<pubDate></pubDate>",
        "<pubDate>next Tuesday</pubDate>",
        "<pubDate>Tue, 32 Mar 2026 09:30:00 GMT</pubDate>",
        "<pubDate>Mon, 1 Jan 99999999999999999999 00:00:00 GMT</pubDate>",
        "<pubDate>never</pubDate><dc:date>also never</dc:date>",
    ],
)
def test_item_with_no_usable_date_is_skipped_and_counted(tags):
    result = parse(feed(item(tags, pub="", guid="undated"), item(guid="dated")))

    assert [episode.guid for episode in result.episodes] == ["dated"]
    assert result.skipped == 1


# parse_feed: GUIDs

ENCLOSURE = '<enclosure url="https://cdn.example/a.mp3" type="audio/mpeg"/>'
LINK = "<link>https://gridtalk.example/a</link>"


@pytest.mark.parametrize(
    ("tags", "expected"),
    [
        (f"<guid>  real-guid\n</guid>{ENCLOSURE}{LINK}", "real-guid"),
        (f"{ENCLOSURE}{LINK}", "https://cdn.example/a.mp3"),
        (f"<guid>   </guid>{ENCLOSURE}{LINK}", "https://cdn.example/a.mp3"),
        (LINK, "https://gridtalk.example/a"),
        # sha1 of "An episode|2026-03-03". Changing the recipe would orphan catalogued episodes.
        ("", "84076c281d22d439316d0c04d1218746e1420639"),
    ],
)
def test_guid_falls_back_to_enclosure_then_link_then_hash(tags, expected):
    assert only_episode(tags, guid="").guid == expected


def test_relative_enclosure_guid_ignores_where_the_feed_is_hosted():
    enclosure = '<enclosure url="/audio/a.mp3" type="audio/mpeg"/>'
    xml = feed(item(enclosure, guid=""))

    moved = parse_feed(xml, SHOW, "https://new-host.example/rss.xml", {})

    assert moved.episodes[0].guid == parse(xml).episodes[0].guid


def test_repeated_guid_in_one_feed_yields_one_episode():
    result = parse(feed(item(title="Newest copy"), item(title="Older copy")))

    assert [episode.title for episode in result.episodes] == ["Newest copy"]
    assert result.skipped == 0


# parse_feed: durations


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("01:02:03", 3723),
        ("1:02:03", 3723),
        ("02:03", 123),
        ("2:03", 123),
        ("45", 45),
        ("3600", 3600),
        (" 3600 ", 3600),
        ("00:45:10.500", 2710),
        ("1830.7", 1830),
        ("", None),
        ("unknown", None),
        ("45 minutes", None),
        ("1:2:3:4", None),
        ("::", None),
        ("nan", None),
        ("inf", None),
        ("1:inf", None),
        ("-30", None),
        ("0", None),
        ("00:00:00", None),
        # Only the first field may pass 59, because some hosts write 90 minutes as 90:00.
        ("90:00", 5400),
        ("125:30", 7530),
        ("100:00:00", 360000),
    ],
)
def test_itunes_duration_forms(raw, expected):
    assert only_episode(f"<itunes:duration>{raw}</itunes:duration>").duration_sec == expected


@pytest.mark.parametrize(
    "raw",
    [
        "3,600",
        "1,234",
        "00:45:10,500",
        "1e3",
        "1e308",
        "99:99:99",
        "12:75:99",
        "1:60",
        "1:60:00",
        "1:-5:00",
        "1_000",
        "+60",
        "1.",
        ".5",
        "١٢٣",
        "9" * 400,
        "9" * 5000,
        "604801",
        "168:00:01",
    ],
    ids=lambda raw: raw if len(raw) < 20 else f"{len(raw)}-digits",
)
def test_duration_that_only_parses_by_accident_is_none(raw):
    assert only_episode(f"<itunes:duration>{raw}</itunes:duration>").duration_sec is None


def test_missing_duration_is_none():
    assert only_episode().duration_sec is None


# parse_feed: enclosures


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("/audio/a.mp3", "https://feeds.example/audio/a.mp3"),
        ("a.mp3", "https://feeds.example/gridtalk/a.mp3"),
        ("../a.mp3", "https://feeds.example/a.mp3"),
        ("//cdn.example/a.mp3", "https://cdn.example/a.mp3"),
        ("https://cdn.example/a.mp3", "https://cdn.example/a.mp3"),
        ("  https://cdn.example/a.mp3\n", "https://cdn.example/a.mp3"),
    ],
)
def test_enclosure_url_is_resolved_against_the_feed_url(url, expected):
    episode = only_episode(f'<enclosure url="{url}" type="audio/mpeg"/>')

    assert episode.audio_url == expected


def test_audio_enclosure_is_preferred_over_an_earlier_image():
    episode = only_episode(
        '<enclosure url="https://cdn.example/cover.jpg" type="image/jpeg"/>',
        '<enclosure url="https://cdn.example/a.mp3" type="audio/mpeg"/>',
    )

    assert episode.audio_url == "https://cdn.example/a.mp3"


def test_enclosure_of_unknown_type_is_used_when_nothing_is_audio():
    episode = only_episode('<enclosure url="https://cdn.example/a.bin"/>')

    assert episode.audio_url == "https://cdn.example/a.bin"


def test_enclosure_with_a_blank_url_is_ignored():
    episode = only_episode('<enclosure url="  " type="audio/mpeg"/>', "<enclosure/>")

    assert episode.audio_url is None


def test_unparseable_urls_do_not_lose_the_item():
    bad_url = "http://[not-a-host"
    episode = only_episode(
        f'<enclosure url="{bad_url}" type="audio/mpeg"/>',
        f"<link>{bad_url}</link>",
        f'<podcast:transcript url="{bad_url}" type="text/vtt"/>',
    )

    assert episode.audio_url is None
    assert episode.link is None
    assert episode.transcript_refs == []


def test_relative_link_is_resolved_against_the_feed_url():
    assert only_episode("<link>/episodes/1</link>").link == "https://feeds.example/episodes/1"


# parse_feed: encodings and broken XML


def test_byte_invalid_in_the_declared_encoding_loses_nothing_else():
    xml = feed(item(title="It@@s the grid", guid="a"), item(title="Next", guid="b"))

    result = parse(xml.replace(b"@@", b"\x92"))

    assert [episode.guid for episode in result.episodes] == ["a", "b"]
    assert result.episodes[0].title.startswith("It")
    assert result.episodes[0].title.endswith("s the grid")
    assert result.episodes[1].title == "Next"


@pytest.mark.parametrize("encoding", ["ISO-8859-1", "windows-1252", "UTF-16"])
def test_declared_encoding_is_honoured(encoding):
    body = item(title="Café au lait")
    text = f'<?xml version="1.0" encoding="{encoding}"?><rss><channel>{body}</channel></rss>'

    assert parse(text.encode(encoding)).episodes[0].title == "Café au lait"


@pytest.mark.parametrize(
    "label",
    [
        "utf-16",
        "UTF-16",
        "utf16",
        "utf-16le",
        "UTF-16BE",
        "ucs-2",
        "UCS-4",
        "utf-32",
        "iso-10646-ucs-2",
    ],
)
def test_wide_encoding_label_on_utf8_bytes_is_ignored(label):
    body = item(title="Café au lait", guid="a") + item(title="Next", guid="b")
    text = f'<?xml version="1.0" encoding="{label}"?><rss><channel>{body}</channel></rss>'

    result = parse(text.encode())

    assert [episode.title for episode in result.episodes] == ["Café au lait", "Next"]


def test_undeclared_latin1_bytes_keep_the_item():
    xml = feed(item(title="Caf@@", guid="a"), item(guid="b")).replace(b"@@", b"\xe9")
    xml = xml.replace(b'<?xml version="1.0" encoding="UTF-8"?>', b"")

    assert [episode.guid for episode in parse(xml).episodes] == ["a", "b"]


def test_malformed_feed_recovers_every_salvageable_item():
    xml = (FIXTURES / "malformed.xml").read_bytes() + b"</description></item></channel></rss>"

    result = parse(xml)

    assert [episode.guid for episode in result.episodes] == ["broken-1", "broken-2", "broken-4"]
    assert result.skipped == 1
    assert not result.truncated
    first, second, _ = result.episodes
    assert first.title == "First episode survives"
    assert first.description == "Unescaped markup and an & ampersand."
    assert second.duration_sec == 600
    assert second.transcript_refs == [
        TranscriptRef(url="https://cdn.example/broken-2.vtt", mime="text/vtt")
    ]


def test_malformed_feed_that_stops_early_loses_only_its_last_item():
    result = parse((FIXTURES / "malformed.xml").read_bytes())

    assert [episode.guid for episode in result.episodes] == ["broken-1", "broken-2"]
    assert result.skipped == 2
    assert result.truncated


THREE_ITEMS = feed(
    item(title="First", guid="a"), item(title="Second", guid="b"), item(title="Third", guid="c")
)
CUTS = {
    "before-the-first-item": (THREE_ITEMS[: THREE_ITEMS.index(b"<item>")], []),
    "between-items": (THREE_ITEMS[: THREE_ITEMS.index(b"<item><title>Third")], ["a"]),
    "inside-an-item": (THREE_ITEMS[: THREE_ITEMS.index(b"Third")], ["a", "b"]),
    "after-the-last-item": (THREE_ITEMS[: THREE_ITEMS.index(b"</channel>")], ["a", "b"]),
    "after-the-channel": (THREE_ITEMS[: THREE_ITEMS.index(b"</rss>")], ["a", "b"]),
    "inside-the-last-tag": (THREE_ITEMS[:-1], ["a", "b"]),
}


@pytest.mark.parametrize(("xml", "kept"), CUTS.values(), ids=CUTS.keys())
def test_document_cut_short_is_flagged_and_its_last_item_is_dropped(xml, kept):
    result = parse(xml)

    assert result.truncated
    assert [episode.guid for episode in result.episodes] == kept


def cut_at(marker: bytes, xml: bytes = THREE_ITEMS, extra: int = 0) -> bytes:
    return xml[: xml.index(marker) + extra]


@pytest.mark.parametrize(
    "xml",
    [
        cut_at(b"<title>Third", extra=3),
        cut_at(b"</title>", extra=3),
        cut_at(b"</channel>", extra=5),
        cut_at(b"Third", THREE_ITEMS.replace(b"Third", b"<![CDATA[Third]]>"), extra=-5),
        cut_at(b"</channel>", THREE_ITEMS.replace(b"Second", b"Second<br>")),
        cut_at(b"</channel>", THREE_ITEMS.replace(b"Second", b"Second" + b"<a b>" * 150)),
    ],
    ids=[
        "in-a-start-tag",
        "in-an-end-tag",
        "in-the-channel-end-tag",
        "in-cdata",
        "after-an-unclosed-tag",
        "past-100-errors",
    ],
)
def test_cut_that_libxml2_reports_no_premature_end_for_is_still_flagged(xml):
    assert parse(xml).truncated


RDF_NAMESPACES = (
    'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns="http://purl.org/rss/1.0/"'
)
RSS_1_0 = (
    f"<rdf:RDF {RDF_NAMESPACES}><channel><title>Grid Talk</title></channel>"
    f"{item(guid='a')}{item(guid='b')}</rdf:RDF>"
).encode()
UTF_16 = f"﻿<rss><channel>{item()}</channel></rss>".encode("UTF-16-LE")


@pytest.mark.parametrize(
    "xml",
    [
        feed(item()),
        feed(),
        feed(item()) + b"\n<!-- generated in 0.31 seconds -->\n",
        feed(item()) + b"<br />\n<b>Warning</b>: a PHP notice after the feed\n",
        feed(item()).replace(b"</rss>", b"</rss  >"),
        # Recovery reports a premature end for this, though every byte arrived.
        feed(item(title="Unclosed <br> tag")),
        feed(item(title="Two <br><br> tags")),
        feed(item()).replace(b'encoding="UTF-8"', b'encoding="utf-16"'),
        RSS_1_0,
        RSS_1_0.replace(RDF_NAMESPACES.encode(), b""),
        UTF_16,
    ],
    ids=[
        "plain",
        "empty-channel",
        "trailing-comment",
        "trailing-text",
        "space-in-end-tag",
        "unclosed-tag",
        "unclosed-tags",
        "false-label",
        "rss-1.0",
        "undeclared-prefix",
        "utf-16",
    ],
)
def test_document_that_arrived_whole_is_not_flagged(xml):
    assert not parse(xml).truncated


@pytest.mark.parametrize(
    "xml",
    [
        RSS_1_0[: RSS_1_0.index(b"</rdf:RDF>")],
        UTF_16[: UTF_16.index("</channel>".encode("UTF-16-LE"))],
    ],
    ids=["rss-1.0", "utf-16"],
)
def test_cut_is_seen_whatever_the_root_or_encoding(xml):
    assert parse(xml).truncated


@pytest.mark.parametrize(
    "document",
    [
        b"",
        b"   \n",
        b"this is not xml at all",
        b'{"error": "nope"}',
        b"<!DOCTYPE html><html><head><title>Not found</title></head><body>gone</body></html>",
    ],
)
def test_document_that_is_not_a_feed_raises(document):
    with pytest.raises(FeedError):
        parse(document)


@respx.mock
def test_feed_with_a_false_wide_label_syncs():
    xml = feed(item()).replace(b'encoding="UTF-8"', b'encoding="utf-16"')
    respx.get(FEED_URL).mock(return_value=ok(xml))

    result = sync()

    assert (result.status, result.new, result.error) == ("synced", 1, None)


def test_internal_entities_are_not_expanded():
    levels = ['<!ENTITY a0 "aaaaaaaaaa">']
    for level in range(1, 4):
        levels.append(f'<!ENTITY a{level} "' + f"&a{level - 1};" * 10 + '">')
    xml = (
        f"<!DOCTYPE rss [{''.join(levels)}]><rss><channel>{item(title='&a3;')}</channel></rss>"
    ).encode()

    assert len(parse(xml).episodes[0].title) < 20


def test_external_entities_are_not_read(tmp_path):
    local_file = tmp_path / "local.txt"
    local_file.write_text("file contents", encoding="utf-8")
    xml = (
        f'<!DOCTYPE rss [<!ENTITY leak SYSTEM "{local_file.as_uri()}">]><rss><channel>'
        f"{item(title='&leak;')}</channel></rss>"
    ).encode()

    assert "file contents" not in parse(xml).episodes[0].title


def test_html_entity_outside_cdata_survives_into_the_description():
    episode = only_episode("<description>Foo&nbsp;Bar</description>")

    assert episode.description == "Foo Bar"


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Foo&nbsp;Bar", "Foo\xa0Bar"),
        ("Gas &mdash; Power", "Gas \u2014 Power"),
        ("AT&amp;amp;T", "AT&T"),
        ("The Grid&amp;#8217;s Future", "The Grid\u2019s Future"),
        # Only a complete reference is decoded, which html.unescape alone would not ensure.
        ("Rates &amp;not costs", "Rates &not costs"),
    ],
)
def test_html_entities_in_a_title_are_decoded(raw, expected):
    assert only_episode(title=raw).title == expected


def test_html_entity_names_never_reach_a_permanent_episode_id():
    episode = only_episode(title="Grid&nbsp;Talk &mdash; Part&nbsp;One")

    assert episode.id == "gridtalk-2026-03-03-grid-talk-part-one"


def test_escaped_markup_in_a_description_keeps_its_comparisons():
    markup = "&lt;p&gt;Prices &amp;lt; $30 and load &amp;gt; 100 GW&lt;/p&gt;"

    episode = only_episode(f"<description>{markup}</description>")

    assert episode.description == "Prices < $30 and load > 100 GW"


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Q&A with PJM", "Q&A with PJM"),
        ("Oil & Gas", "Oil & Gas"),
        ("T&D, O&M &amp; E&P", "T&D, O&M & E&P"),
        ("Fish &#38; Chips", "Fish & Chips"),
        ("Fish &#x26; Chips", "Fish & Chips"),
    ],
)
def test_bare_ampersand_in_a_title_keeps_the_text_after_it(raw, expected):
    assert only_episode(title=raw).title == expected


def test_bare_ampersands_do_not_damage_urls_or_guids():
    audio = "https://cdn.example/a.mp3?x=1&y=2"
    link = "https://gridtalk.example/a?x=1&y=2"
    transcript = "https://cdn.example/a.vtt?x=1&y=2"

    episode = only_episode(
        f'<enclosure url="{audio}" type="audio/mpeg"/>',
        f"<link>{link}</link>",
        f'<podcast:transcript url="{transcript}" type="text/vtt"/>',
        guid="https://gridtalk.example/?p=1&q=2",
    )

    assert episode.audio_url == audio
    assert episode.link == link
    assert episode.transcript_refs[0].url == transcript
    assert episode.guid == "https://gridtalk.example/?p=1&q=2"


def test_ampersands_inside_cdata_are_left_alone():
    episode = only_episode(
        "<link><![CDATA[https://gridtalk.example/a?x=1&y=2]]></link>",
        title="<![CDATA[Q&A]]>",
        guid="<![CDATA[https://gridtalk.example/?p=1&q=2]]>",
    )

    assert episode.title == "Q&A"
    assert episode.link == "https://gridtalk.example/a?x=1&y=2"
    assert episode.guid == "https://gridtalk.example/?p=1&q=2"


@pytest.mark.parametrize("encoding", ["UTF-16-LE", "UTF-16-BE"])
def test_bare_ampersand_in_utf16_does_not_garble_the_document(encoding):
    body = item(title="Q&A", guid="a") + item(title="Next", guid="b")
    text = f"\ufeff<rss><channel>{body}</channel></rss>"

    result = parse(text.encode(encoding))

    assert [episode.guid for episode in result.episodes] == ["a", "b"]
    assert result.episodes[1].title == "Next"


FORBIDDEN_CHARACTERS = (
    "\x00",
    "\x01",
    "\x08",
    "\x0b",
    "\x0c",
    "\x0e",
    "\x1b",
    "\x1f",
    "￾",
    "￿",
)


@pytest.mark.parametrize("character", FORBIDDEN_CHARACTERS)
def test_forbidden_character_in_a_cdata_title_costs_only_that_character(character):
    episode = only_episode(title=f"<![CDATA[Transmission{character} planning]]>")

    assert episode.title == "Transmission planning"
    assert episode.id == "gridtalk-2026-03-03-transmission-planning"


@pytest.mark.parametrize("tag", ["content:encoded", "description"])
@pytest.mark.parametrize("character", FORBIDDEN_CHARACTERS)
def test_forbidden_character_in_cdata_keeps_the_text_before_it(character, tag):
    markup = f"<p>Scarcity pricing.{character} More notes</p><p>And more.</p>"

    episode = only_episode(f"<{tag}><![CDATA[{markup}]]></{tag}>")

    assert episode.description == "Scarcity pricing. More notes\n\nAnd more."


def test_forbidden_character_in_cdata_of_a_latin1_feed_costs_only_that_character():
    xml = feed(item(title="<![CDATA[Caf@@\x0b au lait]]>")).replace(b"@@", b"\xe9")

    result = parse(xml.replace(b'encoding="UTF-8"', b'encoding="ISO-8859-1"'))

    assert result.episodes[0].title == "Café au lait"


@pytest.mark.parametrize("character", ["\t", "\n"])
def test_whitespace_inside_cdata_is_kept(character):
    assert only_episode(title=f"<![CDATA[Grid{character}Talk]]>").title == f"Grid{character}Talk"


def test_control_character_with_a_false_wide_label_is_still_removed():
    xml = feed(item(title="<![CDATA[Grid\x0b Talk]]>"))

    result = parse(xml.replace(b'encoding="UTF-8"', b'encoding="utf-16"'))

    assert result.episodes[0].title == "Grid Talk"


@pytest.mark.parametrize("reference", ["&#55357;&#56832;", "&#xD83D;&#xDE00;", "&#xd800;"])
def test_surrogate_references_are_dropped_and_the_item_is_kept(reference):
    episode = only_episode(
        f"<description>Great show {reference}</description>",
        title=f"Hello {reference}",
        guid=f"guid{reference}",
    )

    assert episode.title == "Hello"
    assert episode.description == "Great show"
    assert episode.guid == "guid"


def test_surrogate_reference_in_an_attribute_keeps_the_item():
    episode = only_episode('<enclosure url="https://cdn.example/a&#xD800;.mp3" type="audio/mpeg"/>')

    assert episode.audio_url == "https://cdn.example/a.mp3"


def test_surrogate_reference_inside_cdata_is_plain_text():
    episode = only_episode("<description><![CDATA[<p>Hello &#55357;</p>]]></description>")

    assert episode.description.startswith("Hello")


@pytest.mark.parametrize(
    "reference",
    ["&#99999999999;", "&#xFFFFFFFFFF;", "&#x0000D83D;", f"&#{'9' * 5000};"],
    ids=["decimal", "hex", "padded-surrogate", "beyond-int-limit"],
)
def test_numeric_reference_past_any_code_point_keeps_the_item(reference):
    title = only_episode(title=f"Odd {reference} ref").title

    assert title.startswith("Odd ")
    assert title.endswith(" ref")


def test_uppercase_hex_reference_is_decoded_in_a_title():
    assert only_episode(title="Upper &#X41; hex").title == "Upper A hex"


def test_item_lxml_cannot_read_is_skipped_without_losing_the_feed():
    # UTF-16 cannot be repaired byte by byte, so this reference reaches the tree as bad bytes.
    body = item(title="&#xD800;", guid="unreadable") + item(guid="readable")
    text = f"\ufeff<rss><channel>{body}</channel></rss>"

    result = parse(text.encode("UTF-16-LE"))

    assert [episode.guid for episode in result.episodes] == ["readable"]
    assert result.skipped == 1


def test_unreadable_next_link_keeps_the_items_and_ends_pagination():
    # As above, UTF-16 lets the bad reference reach the tree, here on a channel-level tag.
    link = '<a:link xmlns:a="http://www.w3.org/2005/Atom" rel="next" href="https://x/&#xD800;"/>'
    text = f"\ufeff<rss><channel>{link}{item()}</channel></rss>"

    result = parse(text.encode("UTF-16-LE"))

    assert [episode.guid for episode in result.episodes] == ["g1"]
    assert result.next_url is None


@pytest.mark.parametrize(
    "link",
    [
        '<atom:link rel="<![CDATA[&#xD800;" href="https://feeds.example/next"/>',
        '<x:link xmlns:x="<![CDATA[&#xD800;" rel="next" href="https://feeds.example/next"/>',
    ],
    ids=["attribute", "namespace"],
)
def test_cdata_lookalike_cannot_carry_a_bad_reference_past_the_items(link):
    # The parser does not see CDATA inside an attribute, so the repair leaves this reference in.
    result = parse(feed(item(), channel=link))

    assert [episode.guid for episode in result.episodes] == ["g1"]
    assert result.next_url is None


def test_unterminated_cdata_cannot_stall_parsing():
    xml = feed(item()).replace(b"</channel>", b"<![CDATA[" * 20_000 + b"</channel>")

    started = time.monotonic()
    parse(xml)

    assert time.monotonic() - started < 1


# parse_feed: transcripts


def test_every_transcript_tag_on_an_item_is_collected():
    episode = only_episode(
        '<podcast:transcript url="https://cdn.example/a.vtt" type="text/vtt" language="en"/>',
        '<podcast:transcript url="https://cdn.example/a.srt" type="application/x-subrip"/>',
        '<podcast:transcript url="https://cdn.example/a.txt" type="text/plain" rel="captions"/>',
    )

    assert episode.transcript_refs == [
        TranscriptRef(url="https://cdn.example/a.vtt", mime="text/vtt", language="en"),
        TranscriptRef(url="https://cdn.example/a.srt", mime="application/x-subrip"),
        TranscriptRef(url="https://cdn.example/a.txt", mime="text/plain", rel="captions"),
    ]


@pytest.mark.parametrize(
    "namespace",
    [
        "https://podcastindex.org/namespace/1.0",
        "http://podcastindex.org/namespace/1.0",
        "https://github.com/Podcastindex-org/podcast-namespace/blob/main/docs/1.0.md",
        "https://PodcastIndex.org/Namespace/1.0",
        "urn:example:podcast",
    ],
)
def test_transcript_tag_matches_any_namespace_containing_podcast(namespace):
    tag = f'<pod:transcript xmlns:pod="{namespace}" url="https://cdn.example/a.vtt"/>'

    assert only_episode(tag).transcript_refs == [TranscriptRef(url="https://cdn.example/a.vtt")]


@pytest.mark.parametrize(
    "tag",
    [
        '<transcript url="https://cdn.example/a.vtt"/>',
        '<x:transcript xmlns:x="https://example.com/ns" url="https://cdn.example/a.vtt"/>',
        '<podcast:transcript type="text/vtt"/>',
        '<podcast:transcript url="  " type="text/vtt"/>',
    ],
)
def test_transcript_tags_outside_the_namespace_or_without_a_url_are_ignored(tag):
    assert only_episode(tag).transcript_refs == []


def test_relative_transcript_url_is_resolved_against_the_feed_url():
    episode = only_episode('<podcast:transcript url="/t/a.vtt" type="text/vtt"/>')

    assert episode.transcript_refs[0].url == "https://feeds.example/t/a.vtt"


# parse_feed: descriptions

ENCODED = "<content:encoded><![CDATA[<p>From <b>encoded</b></p>]]></content:encoded>"
BLANK_ENCODED = "<content:encoded><![CDATA[<p> </p>]]></content:encoded>"
SUMMARY = "<itunes:summary>From summary</itunes:summary>"
DESCRIPTION = "<description>From description</description>"


@pytest.mark.parametrize(
    ("tags", "expected"),
    [
        ((DESCRIPTION, SUMMARY, ENCODED), "From encoded"),
        ((DESCRIPTION, SUMMARY), "From summary"),
        ((DESCRIPTION,), "From description"),
        ((BLANK_ENCODED, DESCRIPTION), "From description"),
        (("<itunes:summary>  </itunes:summary>", DESCRIPTION), "From description"),
        (("<description>one <b>two</b> three</description>",), "one two three"),
        ((), ""),
    ],
)
def test_description_prefers_encoded_then_summary_then_description(tags, expected):
    assert only_episode(*tags).description == expected


def test_description_from_another_namespace_is_ignored():
    tag = '<media:description xmlns:media="http://search.yahoo.com/mrss/">Nope</media:description>'

    assert only_episode(tag).description == ""


LONG = 200_000


@pytest.mark.parametrize(
    "markup",
    [
        "<" * LONG,
        "<p" * (LONG // 2),
        "</" * (LONG // 2),
        # A last tag cannot save these: html_to_text removes it, leaving the run with no > at all.
        "<" * LONG + "<p>",
        "<" * LONG + "</p>",
        "< " * (LONG // 2) + "<p>",
        "<a " * (LONG // 3) + "<br>end",
    ],
    ids=["lt", "lt-p", "lt-slash", "lt-then-tag", "lt-then-end-tag", "spaced", "open-tags"],
)
def test_unclosed_tags_in_a_description_cannot_stall_parsing(markup):
    started = time.monotonic()
    episode = only_episode(f"<description><![CDATA[{markup}]]></description>")

    assert time.monotonic() - started < 2
    assert len(episode.description) == 20000


@pytest.mark.parametrize(
    ("markup", "expected"),
    [
        ("<p>Prices < $30</p><p>Load</p>", "Prices < $30\n\nLoad"),
        ("a < b", "a < b"),
        ("tail <", "tail <"),
        ("load < 5 <b>GW</b>", "load < 5 GW"),
        ("<!-- note --><p>after</p>", "after"),
        ("<br/>one<br />two", "one\ntwo"),
    ],
)
def test_stray_angle_brackets_in_a_description_stay_text(markup, expected):
    assert only_episode(f"<description><![CDATA[{markup}]]></description>").description == expected


RESERVES = "When reserves fall <2,300 MW prices hit >$1000/MWh."


@pytest.mark.parametrize(
    "text",
    [
        RESERVES.replace("<", "&lt;").replace(">", "&gt;"),
        f"<![CDATA[{RESERVES}]]>",
        RESERVES,
    ],
    ids=["escaped", "cdata", "raw"],
)
def test_a_comparison_in_a_description_is_stored_whole(text):
    assert only_episode(f"<description>{text}</description>").description == RESERVES


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Load <5 GW", "Load <5 GW"),
        ("Prices < $30", "Prices < $30"),
        ("tail <", "tail <"),
        ("<$5 power", "<$5 power"),
    ],
)
def test_a_raw_bracket_in_a_title_keeps_its_place(raw, expected):
    assert only_episode(title=raw).title == expected


def test_a_bracket_is_not_repaired_inside_cdata():
    episode = only_episode(title="<![CDATA[Load <5 GW &amp; <b>more</b>]]>")

    assert episode.title == "Load <5 GW & <b>more</b>"


@pytest.mark.parametrize("markup", ["<" * 200_000, "< " * 100_000, "<1 " * 66_000])
def test_a_run_of_raw_brackets_cannot_stall_parsing(markup):
    started = time.monotonic()
    episode = only_episode(f"<description>{markup}</description>")

    assert time.monotonic() - started < 2
    assert len(episode.description) == 20000


def test_real_markup_in_a_feed_is_still_read_as_markup():
    markup = "<description><![CDATA[<p>One <b>two</b></p><p>Three</p>]]></description>"

    assert only_episode(markup).description == "One two\n\nThree"


@pytest.mark.parametrize("digits", [5000, 19_000])
def test_a_reference_too_long_for_int_costs_no_episode(digits):
    reference = f"&amp;#{'9' * digits};"

    episode = only_episode(f"<description>Hi {reference} there</description>", title="Fine")

    assert episode.description.startswith("Hi ")
    assert episode.description.endswith(" there")


def test_description_is_capped_after_markup_is_removed():
    markup = "<b>x</b>" * 25000

    description = only_episode(f"<description><![CDATA[{markup}]]></description>").description

    assert description == "x" * 20000


# parse_feed: episode IDs


def catalogued(guid: str, episode_id: str, title: str = "Old title") -> Episode:
    return Episode(id=episode_id, show_id="gridtalk", guid=guid, title=title, date=date(2020, 1, 1))


def test_new_id_is_show_date_and_six_word_slug():
    episode = only_episode(title="Café: One Two Three Four Five Six Seven")

    assert episode.id == "gridtalk-2026-03-03-cafe-one-two-three-four-five"


@pytest.mark.parametrize("title", ["", "!!!"])
def test_title_without_words_gets_a_placeholder_slug(title):
    assert only_episode(title=title).id == "gridtalk-2026-03-03-untitled"


LONG_TITLE = "x" * 400


def test_a_long_title_gets_an_id_within_the_cap_that_keeps_show_and_date():
    episode = only_episode(title=LONG_TITLE)

    assert len(episode.id) <= kb.feeds.MAX_ID_CHARS
    assert episode.id.startswith("gridtalk-2026-03-03-xxxx")


def test_long_titles_that_differ_only_past_the_cut_get_different_ids():
    result = parse(
        feed(
            item(title=f"{LONG_TITLE}a", guid="a"),
            item(title=f"{LONG_TITLE}b", guid="b"),
        )
    )

    first, second = (episode.id for episode in result.episodes)
    assert first[:80] == second[:80]
    assert first[-8:] != second[-8:]
    assert not first.endswith("-2")
    assert not second.endswith("-2")


def test_long_titles_with_equal_slugs_get_different_ids():
    words = f"{LONG_TITLE} one two three four five"
    result = parse(
        feed(
            item(title=f"{words} six seven", guid="a"),
            item(title=f"{words} six eight", guid="b"),
        )
    )

    assert not result.episodes[1].id.endswith("-2")
    assert result.episodes[0].id != result.episodes[1].id


def test_a_long_title_gives_the_same_id_on_a_run_from_nothing():
    assert only_episode(title=LONG_TITLE).id == only_episode(title=LONG_TITLE).id


def test_a_repeated_long_title_is_numbered_within_the_cap():
    result = parse(feed(item(title=LONG_TITLE, guid="a"), item(title=LONG_TITLE, guid="b")))

    first, second = (episode.id for episode in result.episodes)
    assert second == f"{first}-2"
    assert len(second) <= kb.feeds.MAX_ID_CHARS


def test_a_long_show_id_is_cut_with_the_rest():
    show = Show(id="s" * 300, name="Long", rss=FEED_URL)

    episode = parse_feed(feed(item(title=LONG_TITLE)), show, FEED_URL, {}).episodes[0]

    assert len(episode.id) <= kb.feeds.MAX_ID_CHARS


def test_an_id_at_the_limit_is_left_whole():
    prefix = "gridtalk-2026-03-03-"
    longest = "x" * (kb.feeds.MAX_ID_CHARS - kb.feeds.ID_COUNTER_ROOM - len(prefix))

    assert only_episode(title=longest).id == f"{prefix}{longest}"
    assert only_episode(title=f"{longest}x").id != f"{prefix}{longest}x"


def test_a_catalogued_id_past_the_cap_is_never_regenerated():
    old_id = f"gridtalk-2020-01-01-{LONG_TITLE}"
    known = {"g1": catalogued("g1", old_id)}

    assert parse(feed(item(title=LONG_TITLE, guid="g1")), known).episodes[0].id == old_id


def test_an_episode_with_a_long_title_can_be_stored():
    episode = only_episode(title="x" * 5000)
    transcript = Transcript(
        episode_id=episode.id,
        source="publisher-rss",
        fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
        segments=[Segment(text="Hello.")],
    )

    save_transcript(get_paths(), episode, transcript)

    assert has_transcript(get_paths(), episode)


def test_same_day_same_title_ids_get_numbered_suffixes():
    result = parse(feed(item(guid="a"), item(guid="b"), item(guid="c")))

    assert [episode.id for episode in result.episodes] == [
        "gridtalk-2026-03-03-an-episode",
        "gridtalk-2026-03-03-an-episode-2",
        "gridtalk-2026-03-03-an-episode-3",
    ]


def test_collision_suffixes_fill_the_gaps_a_catalog_leaves():
    base = "gridtalk-2026-03-03-an-episode"
    known = {
        guid: catalogued(guid, episode_id)
        for guid, episode_id in (("x", base), ("y", f"{base}-2"), ("z", f"{base}-4"))
    }

    result = parse(feed(item(guid="a"), item(guid="b"), item(guid="c")), known)

    assert [episode.id for episode in result.episodes] == [f"{base}-3", f"{base}-5", f"{base}-6"]


def test_thousands_of_identical_titles_cannot_stall_parsing():
    xml = feed(*(item(guid=f"g{number}") for number in range(20_000)))

    started = time.monotonic()
    result = parse(xml)

    assert time.monotonic() - started < 10
    assert len({episode.id for episode in result.episodes}) == 20_000


def test_known_guid_keeps_its_id_while_its_metadata_refreshes():
    known = {"g1": catalogued("g1", "gridtalk-2020-01-01-old-title")}

    episode = parse(feed(item(title="A brand new title")), known).episodes[0]

    assert episode.id == "gridtalk-2020-01-01-old-title"
    assert episode.title == "A brand new title"
    assert episode.date == date(2026, 3, 3)


def test_new_episode_cannot_take_an_id_already_in_the_catalog():
    known = {"vanished": catalogued("vanished", "gridtalk-2026-03-03-an-episode")}

    episode = parse(feed(item(guid="new")), known).episodes[0]

    assert episode.id == "gridtalk-2026-03-03-an-episode-2"


def test_parse_feed_does_not_change_the_known_mapping():
    known = {"g1": catalogued("g1", "gridtalk-2020-01-01-old-title")}

    parse(feed(item(), item(guid="g2")), known)

    assert list(known) == ["g1"]


# parse_feed: pagination links


@pytest.mark.parametrize(
    ("channel", "expected"),
    [
        ("", None),
        ('<atom:link rel="self" href="https://feeds.example/rss.xml"/>', None),
        (
            '<atom:link rel="self" href="https://feeds.example/rss.xml"/>'
            '<atom:link rel="next" href="https://feeds.example/rss.xml?page=2"/>',
            "https://feeds.example/rss.xml?page=2",
        ),
        (
            '<atom:link rel="next" href="rss.xml?page=2"/>',
            "https://feeds.example/gridtalk/rss.xml?page=2",
        ),
        ('<atom:link rel="next"/>', None),
        ('<atom:link rel="next" href="http://[not-a-host"/>', None),
        ('<link rel="next" href="https://feeds.example/rss.xml?page=2"/>', None),
    ],
)
def test_next_page_comes_from_the_channel_atom_link(channel, expected):
    assert parse(feed(channel=channel)).next_url == expected


def test_next_link_inside_an_item_is_not_a_next_page():
    tag = '<atom:link rel="next" href="https://feeds.example/other"/>'

    assert parse(feed(item(tag))).next_url is None


# sync_show: the catalog


@respx.mock
def test_sync_writes_the_catalog_newest_first():
    older = item(title="Older", guid="old", pub="<pubDate>Mon, 02 Mar 2026 09:30:00 GMT</pubDate>")
    respx.get(FEED_URL).mock(return_value=ok(feed(older, item(title="Newer", guid="new"))))

    result = sync()

    assert (result.status, result.new, result.total, result.error) == ("synced", 2, 2, None)
    assert [episode.guid for episode in catalog()] == ["new", "old"]


@respx.mock
def test_sync_reports_undated_items():
    undated = item(pub="", guid="undated")
    respx.get(FEED_URL).mock(return_value=ok(feed(undated, item())))

    result = sync()

    assert (result.status, result.total, result.skipped) == ("synced", 1, 1)


@respx.mock
def test_episodes_missing_from_a_new_fetch_stay_in_the_catalog():
    route = respx.get(FEED_URL).mock(return_value=ok(feed(item(guid="a"), item(guid="b"))))
    sync()
    route.mock(return_value=ok(feed(item(guid="c"))))

    result = sync()

    assert (result.new, result.total) == (1, 3)
    assert {episode.guid for episode in catalog()} == {"a", "b", "c"}


@respx.mock
def test_episode_id_survives_a_title_change_across_syncs():
    route = respx.get(FEED_URL).mock(return_value=ok(feed(item(title="First title"))))
    sync()
    route.mock(return_value=ok(feed(item(title="Second title"))))

    result = sync()

    assert result.new == 0
    assert [(episode.id, episode.title) for episode in catalog()] == [
        ("gridtalk-2026-03-03-first-title", "Second title")
    ]


@respx.mock
def test_catalog_bytes_do_not_depend_on_feed_order():
    route = respx.get(FEED_URL).mock(return_value=ok(feed(item(guid="a"), item(guid="b"))))
    sync()
    first_write = catalog_path().read_bytes()
    route.mock(return_value=ok(feed(item(guid="b"), item(guid="a"))))

    sync()

    assert catalog_path().read_bytes() == first_write


@respx.mock
def test_same_day_episodes_sort_by_id_whatever_order_they_arrived_in():
    route = respx.get(FEED_URL).mock(return_value=ok(feed(item(title="Zebra", guid="z"))))
    sync()
    both = feed(item(title="Alpha", guid="a"), item(title="Zebra", guid="z"))
    route.mock(return_value=ok(both))

    sync()

    assert [episode.guid for episode in catalog()] == ["a", "z"]


@respx.mock
def test_relative_enclosure_resolves_against_the_redirected_feed_url():
    final_url = "https://final.example/shows/rss.xml"
    enclosure = '<enclosure url="a.mp3" type="audio/mpeg"/>'
    respx.get(FEED_URL).mock(return_value=httpx.Response(301, headers={"Location": final_url}))
    respx.get(final_url).mock(return_value=ok(feed(item(enclosure))))

    sync()

    assert catalog()[0].audio_url == "https://final.example/shows/a.mp3"


# sync_show: conditional GET


@respx.mock
def test_feed_unchanged_by_etag_is_not_rewritten():
    route = respx.get(FEED_URL).mock(side_effect=origin(feed(item()), etag='W/"abc"'))
    sync()
    written_at = catalog_path().stat().st_mtime_ns

    result = sync()

    assert route.calls[-1].response.status_code == 304
    assert (result.status, result.new, result.total) == ("unchanged", 0, 1)
    assert catalog_path().stat().st_mtime_ns == written_at


@respx.mock
def test_feed_unchanged_by_last_modified_is_not_rewritten():
    stamp = "Tue, 03 Mar 2026 14:30:00 GMT"
    route = respx.get(FEED_URL).mock(
        side_effect=origin(feed(item()), etag=None, last_modified=stamp)
    )
    sync()

    result = sync()

    assert route.calls[-1].response.status_code == 304
    assert result.status == "unchanged"


@respx.mock
def test_validators_are_stored_in_the_catalog_state_file():
    stamp = "Tue, 03 Mar 2026 14:30:00 GMT"
    respx.get(FEED_URL).mock(side_effect=origin(feed(item()), last_modified=stamp))

    sync()

    state = json.loads((get_paths().catalog / "feeds_state.json").read_text(encoding="utf-8"))
    assert state["gridtalk"]["etag"] == '"v1"'
    assert state["gridtalk"]["last_modified"] == stamp


@respx.mock
def test_force_sends_no_validators_and_reads_the_feed():
    route = respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    sync()

    result = sync(force=True)

    assert route.calls[-1].response.status_code == 200
    assert "if-none-match" not in route.calls[-1].request.headers
    assert result.status == "synced"


@respx.mock
def test_changed_feed_replaces_the_stored_validators():
    route = respx.get(FEED_URL).mock(side_effect=origin(feed(item()), etag='"v1"'))
    sync()
    route.mock(side_effect=origin(feed(item(), item(guid="g2")), etag='"v2"'))

    assert sync().new == 1
    assert sync().status == "unchanged"


@respx.mock
def test_catalog_deleted_by_hand_is_rebuilt_despite_stored_validators():
    respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    sync()
    catalog_path().unlink()

    result = sync()

    assert (result.status, result.new) == ("synced", 1)
    assert len(catalog()) == 1


@respx.mock
def test_validators_are_not_sent_to_a_new_feed_url():
    respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    sync()
    moved = SHOW.model_copy(update={"rss": "https://new-host.example/rss.xml"})
    route = respx.get(moved.rss).mock(side_effect=origin(feed(item())))

    result = sync(moved)

    assert route.calls[-1].response.status_code == 200
    assert result.status == "synced"


@respx.mock
def test_parallel_syncs_keep_every_shows_validators(monkeypatch):
    real_write = kb.feeds.atomic_write_json

    def slow_write(path, value):
        time.sleep(0.01)  # Holds the gap between reading and replacing the state file open.
        real_write(path, value)

    monkeypatch.setattr("kb.feeds.atomic_write_json", slow_write)
    shows = [
        Show(id=f"show-{number}", name=f"Show {number}", rss=f"https://feeds.example/{number}.xml")
        for number in range(8)
    ]
    for show in shows:
        respx.get(show.rss).mock(side_effect=origin(feed(item())))

    with make_client() as client, ThreadPoolExecutor(max_workers=8) as pool:
        paths = get_paths()
        first_pass = list(pool.map(lambda show: sync_show(client, show, paths), shows))
        second_pass = list(pool.map(lambda show: sync_show(client, show, paths), shows))

    assert {result.status for result in first_pass} == {"synced"}
    assert {result.status for result in second_pass} == {"unchanged"}


def raw_header(request: httpx.Request, name: bytes) -> bytes | None:
    return next((value for key, value in request.headers.raw if key.lower() == name), None)


@pytest.mark.parametrize(
    "raw",
    ['"caf\xe9"'.encode("latin-1"), '"café"'.encode(), b'W/"\xc3\xa9\xe9"'],
    ids=["latin-1", "utf-8", "mixed"],
)
@respx.mock
def test_non_ascii_etag_goes_back_byte_for_byte(raw):
    sent = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(raw_header(request, b"if-none-match"))
        if sent[-1] == raw:
            return httpx.Response(304)
        return httpx.Response(200, content=feed(item()), headers=[(b"ETag", raw)])

    respx.get(FEED_URL).mock(side_effect=respond)

    assert sync().status == "synced"
    assert sync().status == "unchanged"
    assert sent == [None, raw]


@respx.mock
def test_non_ascii_last_modified_goes_back_byte_for_byte():
    raw = "Mié, 01 Ene 2024 10:00:00 GMT".encode()
    sent = []

    def respond(request: httpx.Request) -> httpx.Response:
        sent.append(raw_header(request, b"if-modified-since"))
        return httpx.Response(200, content=feed(item()), headers=[(b"Last-Modified", raw)])

    respx.get(FEED_URL).mock(side_effect=respond)

    assert [sync().status, sync().status] == ["synced", "synced"]
    assert sent == [None, raw]


@respx.mock
def test_force_does_not_bring_back_a_failing_validator():
    raw = '"caf\xe9"'.encode("latin-1")
    body = httpx.Response(200, content=feed(item()), headers=[(b"ETag", raw)])
    respx.get(FEED_URL).mock(return_value=body)

    statuses = [sync().status, sync(force=True).status, sync().status]

    assert statuses == ["synced", "synced", "synced"]


@pytest.mark.parametrize("stored", ['"café"', '"€"'], ids=["latin-1-range", "beyond-latin-1"])
@respx.mock
def test_validator_stored_as_text_by_an_older_run_cannot_fail_the_show(stored):
    route = respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    sync()
    state_path = get_paths().catalog / "feeds_state.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["gridtalk"]["etag"] = stored
    state_path.write_text(json.dumps(state), encoding="utf-8")

    result = sync()

    assert (result.status, result.error) == ("synced", None)
    assert route.calls[-1].response.status_code == 200
    assert sync().status == "unchanged"


# sync_show: pagination


@respx.mock
def test_sync_follows_next_links_and_resolves_each_page_on_its_own_url():
    page_two = FIXTURES / "page2.xml"
    respx.get(f"{FEED_URL}?page=2").mock(return_value=ok(page_two.read_bytes()))
    respx.get(FEED_URL).mock(return_value=ok((FIXTURES / "page1.xml").read_bytes()))

    result = sync()

    assert (result.status, result.new, result.total) == ("synced", 4, 4)
    assert [episode.guid for episode in catalog()] == ["p1-a", "p1-b", "p2-a", "p2-b"]
    assert catalog()[-1].audio_url == "https://feeds.example/gridtalk/audio/p2-b.mp3"


@respx.mock
def test_each_page_resolves_relative_urls_against_its_own_address():
    archive = "https://archive.example/old/2.xml"
    enclosure = '<enclosure url="a.mp3" type="audio/mpeg"/>'
    channel = f'<atom:link rel="next" href="{archive}"/>'
    respx.get(archive).mock(return_value=ok(feed(item(enclosure, guid="b"))))
    respx.get(FEED_URL).mock(return_value=ok(feed(item(guid="a"), channel=channel)))

    sync()

    audio_urls = {episode.guid: episode.audio_url for episode in catalog()}
    assert audio_urls["b"] == "https://archive.example/old/a.mp3"


@respx.mock
def test_unchanged_first_page_reads_no_later_pages():
    later = respx.get(f"{FEED_URL}?page=2").mock(return_value=ok(feed(item(guid="b"))))
    respx.get(FEED_URL).mock(side_effect=origin(feed(item(guid="a"), channel=next_link(2))))
    sync()

    result = sync()

    assert (result.status, result.total) == ("unchanged", 2)
    assert later.call_count == 1


@respx.mock
def test_episode_on_two_pages_counts_once_and_keeps_the_newer_pages_copy():
    respx.get(f"{FEED_URL}?page=2").mock(
        return_value=ok(feed(item(title="Stale copy"), item(guid="b")))
    )
    respx.get(FEED_URL).mock(return_value=ok(feed(item(title="Fresh copy"), channel=next_link(2))))

    result = sync()

    assert (result.new, result.total) == (2, 2)
    assert "Stale copy" not in {episode.title for episode in catalog()}


@respx.mock
def test_pagination_stops_after_fifty_pages():
    def endless(request: httpx.Request) -> httpx.Response:
        page = int(request.url.params.get("page", "1"))
        return ok(feed(item(guid=f"g{page}"), channel=next_link(page + 1)))

    route = respx.get(FEED_URL).mock(side_effect=endless)

    result = sync()

    assert route.call_count == 50
    assert (result.status, result.total) == ("synced", 50)


@respx.mock
def test_pagination_stops_at_a_page_it_has_already_read():
    respx.get(f"{FEED_URL}?page=2").mock(
        return_value=ok(feed(item(guid="b"), channel=next_link(2)))
    )
    respx.get(FEED_URL).mock(return_value=ok(feed(item(guid="a"), channel=next_link(2))))

    result = sync()

    assert (respx.calls.call_count, result.status, result.total) == (2, "synced", 2)


@respx.mock
def test_ids_stay_unique_across_pages():
    respx.get(f"{FEED_URL}?page=2").mock(return_value=ok(feed(item(guid="b"))))
    respx.get(FEED_URL).mock(return_value=ok(feed(item(guid="a"), channel=next_link(2))))

    sync()

    assert sorted(episode.id for episode in catalog()) == [
        "gridtalk-2026-03-03-an-episode",
        "gridtalk-2026-03-03-an-episode-2",
    ]


@pytest.mark.parametrize(
    "failure",
    [httpx.Response(404), ok(b"<html><body>Sign in</body></html>")],
    ids=["http-error", "not-a-feed"],
)
@respx.mock
def test_bad_later_page_keeps_earlier_pages_and_refetches_next_run(failure):
    page_two = respx.get(f"{FEED_URL}?page=2").mock(return_value=failure)
    first = respx.get(FEED_URL).mock(side_effect=origin(feed(item(guid="a"), channel=next_link(2))))

    result = sync()

    assert result.status == "failed"
    assert "page 2" in result.error
    assert (result.new, result.total) == (1, 1)
    assert [episode.guid for episode in catalog()] == ["a"]

    page_two.mock(return_value=ok(feed(item(guid="b"))))
    result = sync()

    assert first.calls[-1].response.status_code == 200
    assert (result.status, result.new, result.total) == ("synced", 1, 2)


@respx.mock
def test_next_link_that_cannot_be_requested_keeps_earlier_pages():
    bad_link = '<atom:link rel="next" href="https://feeds.example:notaport/feed"/>'
    respx.get(FEED_URL).mock(return_value=ok(feed(item(), channel=bad_link)))

    result = sync()

    assert result.status == "failed"
    assert "page 2" in result.error
    assert [episode.guid for episode in catalog()] == ["g1"]


# sync_show: documents cut short


@pytest.mark.parametrize(("xml", "kept"), CUTS.values(), ids=CUTS.keys())
@respx.mock
def test_truncated_feed_fails_keeps_what_arrived_and_is_read_again(xml, kept):
    route = respx.get(FEED_URL).mock(side_effect=origin(xml))

    result = sync()

    assert result.status == "failed"
    assert "page 1" in result.error
    assert result.new == len(kept)
    assert sorted(episode.guid for episode in catalog()) == kept
    assert "gridtalk" not in json.loads(state_text())

    route.mock(side_effect=origin(THREE_ITEMS))  # The same ETag, which a stored one would match.
    resumed = sync()

    assert route.calls[-1].response.status_code == 200
    assert (resumed.status, resumed.new, resumed.total) == ("synced", 3 - len(kept), 3)
    assert sorted(episode.guid for episode in catalog()) == ["a", "b", "c"]


@respx.mock
def test_truncated_feed_does_not_replace_a_good_validator_or_damage_the_catalog():
    route = respx.get(FEED_URL).mock(side_effect=origin(THREE_ITEMS))
    sync()
    before = state_text()
    route.mock(side_effect=origin(CUTS["inside-an-item"][0], etag='"v2"'))

    result = sync()

    assert result.status == "failed"
    assert result.total == 3
    assert state_text() == before


@respx.mock
def test_truncated_later_page_is_read_again_though_page_one_has_not_changed():
    whole = feed(item(guid="b"), item(guid="c"))
    later = respx.get(f"{FEED_URL}?page=2").mock(
        return_value=ok(whole[: whole.index(b"</channel>")])
    )
    first = respx.get(FEED_URL).mock(side_effect=origin(feed(item(guid="a"), channel=next_link(2))))

    result = sync()

    assert result.status == "failed"
    assert "page 2" in result.error
    assert [episode.guid for episode in catalog()] == ["a", "b"]

    later.mock(return_value=ok(whole))
    result = sync()

    assert first.calls[-1].response.status_code == 200
    assert (result.status, result.new, result.total) == ("synced", 1, 3)


@respx.mock
def test_item_cut_before_its_guid_leaves_no_phantom_episode():
    late_guid = f"<item><title>Second</title>{PUB_DATE}<description>Notes</description>"
    whole = feed(item(guid="a"), f"{late_guid}<guid>b</guid></item>")
    route = respx.get(FEED_URL).mock(return_value=ok(whole[: whole.index(b"<guid>b")]))
    sync()
    route.mock(return_value=ok(whole))

    sync()

    assert sorted(episode.guid for episode in catalog()) == ["a", "b"]


@respx.mock
def test_title_cut_short_cannot_become_a_permanent_id():
    late_title = f"<item><guid>b</guid>{PUB_DATE}<title>Transmission planning</title></item>"
    whole = feed(item(guid="a"), late_title)
    route = respx.get(FEED_URL).mock(return_value=ok(whole[: whole.index(b" planning")]))
    sync()
    route.mock(return_value=ok(whole))

    sync()

    ids = {episode.guid: episode.id for episode in catalog()}
    assert ids["b"] == "gridtalk-2026-03-03-transmission-planning"


# sync_show: failures and interrupted runs


@respx.mock
def test_http_error_fails_the_show_and_leaves_its_catalog_alone():
    route = respx.get(FEED_URL).mock(return_value=ok(feed(item())))
    sync()
    before = catalog_path().read_bytes()
    route.mock(return_value=httpx.Response(404))

    result = sync()

    assert (result.status, result.new, result.total) == ("failed", 0, 1)
    assert "404" in result.error
    assert "\n" not in result.error
    assert catalog_path().read_bytes() == before


@respx.mock
def test_connection_failure_fails_the_show():
    respx.get(FEED_URL).mock(side_effect=httpx.ConnectError("no route to host"))

    result = sync()

    assert result.status == "failed"
    assert "no route to host" in result.error


@respx.mock
def test_html_page_served_as_a_feed_fails_and_stores_no_validators():
    route = respx.get(FEED_URL).mock(side_effect=origin(b"<html><body>Sign in</body></html>"))

    result = sync()

    assert result.status == "failed"
    assert not catalog_path().exists()

    route.mock(side_effect=origin(feed(item())))

    assert sync().status == "synced"


@respx.mock
def test_show_without_a_feed_is_skipped_without_a_request():
    exclusive = Show(id="exclusive", name="Exclusive", access="spotify-exclusive")

    result = sync(exclusive)

    assert (result.status, result.error) == ("skipped", None)
    assert respx.calls.call_count == 0


def test_unreadable_catalog_fails_the_show_without_overwriting_it():
    catalog_path().parent.mkdir(parents=True)
    catalog_path().write_text("{not json\n", encoding="utf-8")

    result = sync()

    assert result.status == "failed"
    assert catalog_path().read_text(encoding="utf-8") == "{not json\n"


@respx.mock
def test_damaged_state_file_costs_only_one_full_fetch():
    respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    sync()
    (get_paths().catalog / "feeds_state.json").write_text("{not json", encoding="utf-8")

    assert sync().status == "synced"
    assert sync().status == "unchanged"


@respx.mock
def test_unexpected_error_fails_only_this_show(monkeypatch):
    def explode(*_args, **_kwargs):
        raise RuntimeError("parser bug")

    respx.get(FEED_URL).mock(return_value=ok(feed(item())))
    monkeypatch.setattr("kb.feeds.parse_feed", explode)

    result = sync()

    assert result.status == "failed"
    assert "parser bug" in result.error


@respx.mock
def test_error_with_no_message_still_names_the_failure():
    respx.get(FEED_URL).mock(side_effect=httpx.ReadTimeout(""))

    assert sync().error == "ReadTimeout"


def slow_feed_client(chunks: int, delay: float = 0.0):
    """Return a client whose feed arrives in pieces, and the list of pieces already pulled."""
    pulled = []

    def body():
        yield feed(item()).removesuffix(b"</channel></rss>")
        for number in range(chunks):
            pulled.append(number)
            time.sleep(delay)
            yield b"<!-- padding -->" * 4000
        yield b"</channel></rss>"

    transport = httpx.MockTransport(lambda _request: httpx.Response(200, content=body()))
    return httpx.Client(transport=transport), pulled


def test_body_past_the_size_limit_stops_the_download(monkeypatch):
    monkeypatch.setattr("kb.feeds.MAX_FEED_BYTES", 1_000_000)
    client, pulled = slow_feed_client(chunks=100)

    with client:
        result = sync_show(client, SHOW, get_paths())

    assert result.status == "failed"
    assert "exceeds" in result.error
    assert len(pulled) < 100
    assert not catalog_path().exists()


def test_body_within_the_size_limit_is_read_in_full(monkeypatch):
    monkeypatch.setattr("kb.feeds.MAX_FEED_BYTES", 10_000_000)
    client, _ = slow_feed_client(chunks=100)

    with client:
        result = sync_show(client, SHOW, get_paths())

    assert (result.status, result.new) == ("synced", 1)


@respx.mock
def test_size_limit_counts_decompressed_bytes(monkeypatch):
    monkeypatch.setattr("kb.feeds.MAX_FEED_BYTES", 1_000_000)
    bomb = gzip.compress(b" " * 10_000_000)
    respx.get(FEED_URL).mock(
        return_value=httpx.Response(200, content=bomb, headers={"Content-Encoding": "gzip"})
    )

    result = sync()

    assert result.status == "failed"
    assert "exceeds" in result.error


@respx.mock
def test_oversized_body_is_not_downloaded_again(monkeypatch):
    monkeypatch.setattr("kb.feeds.MAX_FEED_BYTES", 10)
    route = respx.get(FEED_URL).mock(return_value=ok(feed(item())))

    result = sync()

    assert result.status == "failed"
    assert route.call_count == 1


@respx.mock
def test_oversized_later_page_keeps_earlier_pages(monkeypatch):
    first_page = feed(item(guid="a"), channel=next_link(2))
    monkeypatch.setattr("kb.feeds.MAX_FEED_BYTES", len(first_page))
    respx.get(f"{FEED_URL}?page=2").mock(return_value=ok(first_page + b" "))
    respx.get(FEED_URL).mock(return_value=ok(first_page))

    result = sync()

    assert result.status == "failed"
    assert "page 2" in result.error
    assert [episode.guid for episode in catalog()] == ["a"]


def test_redirect_body_is_never_read(monkeypatch):
    # httpx would read this itself, past both the size limit and the deadline.
    monkeypatch.setattr("kb.feeds.MAX_FEED_BYTES", 1_000_000)
    pulled = []

    def endless():
        for number in range(100):
            pulled.append(number)
            yield b"x" * 65536

    def respond(request: httpx.Request) -> httpx.Response:
        if str(request.url) == FEED_URL:
            return httpx.Response(302, headers={"Location": "final.xml"}, content=endless())
        return ok(feed(item()))

    transport = httpx.MockTransport(respond)
    with httpx.Client(transport=transport, follow_redirects=True) as client:
        result = sync_show(client, SHOW, get_paths())

    assert (result.status, result.new) == ("synced", 1)
    assert pulled == []


@respx.mock
def test_validators_follow_a_redirect():
    final_url = "https://final.example/rss.xml"
    route = respx.get(final_url).mock(side_effect=origin(feed(item())))
    respx.get(FEED_URL).mock(return_value=httpx.Response(301, headers={"Location": final_url}))
    sync()

    result = sync()

    assert route.calls[-1].response.status_code == 304
    assert result.status == "unchanged"


@respx.mock
def test_redirect_loop_fails_the_show():
    looping = httpx.Response(302, headers={"Location": FEED_URL})
    route = respx.get(FEED_URL).mock(return_value=looping)

    result = sync()

    assert result.status == "failed"
    assert "redirects" in result.error.lower()
    assert route.call_count <= 21


@respx.mock
def test_redirect_with_no_location_fails_the_show():
    respx.get(FEED_URL).mock(return_value=httpx.Response(302))

    assert sync().status == "failed"


@respx.mock
def test_gzip_feed_is_read():
    body = gzip.compress(feed(item()))
    respx.get(FEED_URL).mock(
        return_value=httpx.Response(200, content=body, headers={"Content-Encoding": "gzip"})
    )

    assert sync().new == 1


@pytest.mark.parametrize(
    "headers",
    [
        [(b"Content-Encoding", b"gzip, gzip")],
        [(b"Content-Encoding", b"gzip"), (b"Content-Encoding", b"gzip")],
    ],
    ids=["one-header", "two-headers"],
)
def test_stacked_compression_is_refused_before_any_of_it_is_expanded(headers):
    # A few hundred bytes of nested gzip can expand past any limit within a single chunk.
    body = gzip.compress(gzip.compress(feed(item())))

    def respond(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=iter([body]), headers=headers)

    with httpx.Client(transport=httpx.MockTransport(respond)) as client:
        result = sync_show(client, SHOW, get_paths())

    assert result.status == "failed"
    assert "encodings" in result.error


def test_body_that_keeps_arriving_stops_at_the_deadline(monkeypatch):
    monkeypatch.setattr("kb.feeds.MAX_SYNC_SEC", 0.02)
    client, pulled = slow_feed_client(chunks=100, delay=0.01)

    with client:
        result = sync_show(client, SHOW, get_paths())

    assert result.status == "failed"
    assert "deadline" in result.error
    assert len(pulled) < 100


def test_deadline_covers_all_of_a_shows_pages_together(monkeypatch):
    monkeypatch.setattr("kb.feeds.MAX_SYNC_SEC", 1.0)

    def respond(request: httpx.Request) -> httpx.Response:
        def body():
            # Each page alone is under the limit, and the second one takes the show over it.
            page = 2 if request.url.params.get("page") else 1
            time.sleep(0.7 if page == 2 else 0.4)
            yield feed(item(guid=f"g{page}"), channel=next_link(page + 1))

        return httpx.Response(200, content=body())

    with httpx.Client(transport=httpx.MockTransport(respond)) as client:
        result = sync_show(client, SHOW, get_paths())

    assert result.status == "failed"
    assert "page 2" in result.error
    assert [episode.guid for episode in catalog()] == ["g1"]


@respx.mock
def test_failed_catalog_write_leaves_the_feed_to_be_fetched_again(monkeypatch):
    route = respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    with monkeypatch.context() as patch:
        patch.setattr("kb.feeds.write_jsonl", write_failure)
        interrupted = sync()

    resumed = sync()

    assert interrupted.status == "failed"
    assert route.calls[-1].response.status_code == 200
    assert (resumed.status, resumed.new) == ("synced", 1)
    assert [episode.guid for episode in catalog()] == ["g1"]


@respx.mock
def test_run_interrupted_after_the_catalog_write_resumes_with_the_same_ids(monkeypatch):
    respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    with monkeypatch.context() as patch:
        patch.setattr("kb.feeds.atomic_write_json", write_failure)
        sync()
    first_ids = [episode.id for episode in catalog()]

    resumed = sync()

    assert (resumed.status, resumed.new, resumed.total) == ("synced", 0, 1)
    assert [episode.id for episode in catalog()] == first_ids


# search_directory

DIRECTORY_URL = "https://itunes.apple.com/search"
DIRECTORY_HIT = {
    "wrapperType": "track",
    "kind": "podcast",
    "collectionId": 1234,
    "collectionName": "Grid Talk",
    "artistName": "Example Media",
    "feedUrl": FEED_URL,
    "trackCount": 142,
}


def directory_answer(*hits: dict) -> httpx.Response:
    # Apple labels this JSON as text/javascript.
    body = json.dumps({"resultCount": len(hits), "results": list(hits)}).encode()
    return httpx.Response(200, content=body, headers={"Content-Type": "text/javascript"})


@respx.mock
def test_search_directory_asks_for_podcasts_only():
    route = respx.get(DIRECTORY_URL).mock(return_value=directory_answer(DIRECTORY_HIT))

    with make_client() as client:
        hits = search_directory(client, "grid talk")

    assert dict(route.calls[-1].request.url.params) == {
        "term": "grid talk",
        "media": "podcast",
        "entity": "podcast",
    }
    hit = hits[0]
    assert (hit.name, hit.publisher, hit.apple_id) == ("Grid Talk", "Example Media", 1234)
    assert (hit.feed_url, hit.episode_count) == (FEED_URL, 142)


@respx.mock
def test_search_directory_waits_out_apples_rate_limit():
    route = respx.get(DIRECTORY_URL).mock(
        side_effect=[httpx.Response(403), httpx.Response(403), directory_answer(DIRECTORY_HIT)]
    )

    with make_client() as client:
        shows = search_directory(client, "grid")

    assert route.call_count == 3
    assert shows[0].apple_id == 1234


@respx.mock
def test_search_directory_gives_up_on_a_lasting_403():
    route = respx.get(DIRECTORY_URL).mock(return_value=httpx.Response(403))

    with make_client() as client, pytest.raises(httpx.HTTPStatusError):
        search_directory(client, "grid")

    assert route.call_count == 4


@respx.mock
def test_search_directory_does_not_retry_other_client_errors():
    route = respx.get(DIRECTORY_URL).mock(return_value=httpx.Response(404))

    with make_client() as client, pytest.raises(httpx.HTTPStatusError):
        search_directory(client, "grid")

    assert route.call_count == 1


def test_a_403_from_a_feed_is_not_retried():
    with respx.mock:
        route = respx.get(FEED_URL).mock(return_value=httpx.Response(403))

        result = sync()

    assert route.call_count == 1
    assert result.status == "failed"


@respx.mock
def test_search_directory_tolerates_hits_without_a_feed():
    bare = {"collectionId": 1, "collectionName": "Apple only"}
    respx.get(DIRECTORY_URL).mock(return_value=directory_answer(bare))

    with make_client() as client:
        hit = search_directory(client, "grid")[0]

    assert (hit.publisher, hit.feed_url, hit.episode_count) == ("", None, None)


# kb feeds search

runner = CliRunner()


def invoke(*args: str):
    return runner.invoke(app, list(args))


@respx.mock
def test_cli_search_prints_one_tab_separated_line_per_show():
    respx.get(DIRECTORY_URL).mock(return_value=directory_answer(DIRECTORY_HIT))

    result = invoke("search", "grid talk")

    assert result.exit_code == 0
    assert result.stdout.splitlines() == [
        "name\tpublisher\tapple_id\tfeed_url\tepisodes",
        f"Grid Talk\tExample Media\t1234\t{FEED_URL}\t142",
        "1 results",
    ]


@respx.mock
def test_cli_search_marks_missing_fields():
    bare = {"collectionId": 1, "collectionName": "Apple only"}
    respx.get(DIRECTORY_URL).mock(return_value=directory_answer(bare))

    result = invoke("search", "grid")

    assert "Apple only\t-\t1\t-\t-" in result.stdout.splitlines()


@respx.mock
def test_cli_search_keeps_a_multiline_name_on_one_line():
    hit = {**DIRECTORY_HIT, "collectionName": "Grid\n\tTalk"}
    respx.get(DIRECTORY_URL).mock(return_value=directory_answer(hit))

    result = invoke("search", "grid")

    assert result.stdout.splitlines()[1].startswith("Grid Talk\tExample Media\t")


@respx.mock
def test_cli_search_with_no_results_succeeds():
    respx.get(DIRECTORY_URL).mock(return_value=directory_answer())

    result = invoke("search", "nothing")

    assert result.exit_code == 0
    assert result.stdout.splitlines()[-1] == "0 results"


@pytest.mark.parametrize(
    "answer",
    [httpx.Response(403), httpx.Response(200, text="<html>nope</html>")],
    ids=["http-error", "not-json"],
)
@respx.mock
def test_cli_search_failure_is_one_line_and_exits_non_zero(answer):
    respx.get(DIRECTORY_URL).mock(return_value=answer)

    result = invoke("search", "grid")

    assert result.exit_code == 1
    assert isinstance(result.exception, SystemExit)
    assert len(result.output.splitlines()) == 1
    assert result.output.startswith("search failed: ")


@respx.mock
def test_cli_search_says_a_403_is_worth_retrying():
    respx.get(DIRECTORY_URL).mock(return_value=httpx.Response(403))

    result = invoke("search", "grid")

    assert result.exit_code == 1
    assert len(result.output.splitlines()) == 1
    assert "rate limit" in result.output


@respx.mock
def test_cli_search_does_not_blame_the_rate_limit_for_other_failures():
    respx.get(DIRECTORY_URL).mock(return_value=httpx.Response(404))

    result = invoke("search", "grid")

    assert result.exit_code == 1
    assert "rate limit" not in result.output


# kb feeds sync

CORE_SHOW = Show(id="corewatt", name="Core Watt", rss="https://feeds.example/core.xml", tier="core")
NO_FEED_SHOW = Show(id="exclusive", name="Exclusive", access="spotify-exclusive")


def write_registry(*shows: Show) -> None:
    path = get_paths().registry / "podcasts.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    entries = [show.model_dump() for show in shows]
    path.write_text(yaml.safe_dump({"shows": entries}), encoding="utf-8")


def table(result) -> dict[str, list[str]]:
    """Map each row's first cell to all of its cells, checking the table's outer rows."""
    lines = result.stdout.splitlines()
    assert lines[0].split() == ["show", "status", "new", "total", "errors"]
    return {line.split()[0]: line.split() for line in lines[1:]}


def test_group_is_named_for_discovery():
    assert NAME == "feeds"


@respx.mock
def test_cli_sync_prints_a_row_per_show_and_ends_with_totals():
    write_registry(SHOW, CORE_SHOW)
    respx.get(FEED_URL).mock(return_value=ok(feed(item(guid="a"), item(guid="b"))))
    respx.get(CORE_SHOW.rss).mock(return_value=ok(feed(item())))

    result = invoke("sync")

    assert result.exit_code == 0
    rows = table(result)
    assert rows["gridtalk"] == ["gridtalk", "synced", "2", "2"]
    assert rows["corewatt"] == ["corewatt", "synced", "1", "1"]
    assert result.stdout.splitlines()[-1].split() == ["all", "2", "shows", "3", "3", "0"]
    assert len(catalog("gridtalk")) == 2
    assert len(catalog("corewatt")) == 1


@respx.mock
def test_cli_sync_totals_cover_the_whole_catalog_not_just_new_episodes():
    write_registry(SHOW)
    route = respx.get(FEED_URL).mock(side_effect=origin(feed(item(guid="a"), item(guid="b"))))
    invoke("sync")

    result = invoke("sync")

    assert route.calls[-1].response.status_code == 304
    assert table(result)["gridtalk"] == ["gridtalk", "unchanged", "0", "2"]
    assert result.stdout.splitlines()[-1].split() == ["all", "1", "shows", "0", "2", "0"]


@respx.mock
def test_cli_sync_reports_skipped_items_on_the_shows_row():
    write_registry(SHOW)
    respx.get(FEED_URL).mock(return_value=ok(feed(item(pub="", guid="undated"), item())))

    result = invoke("sync")

    assert "skipped items: 1" in result.stdout
    assert result.stdout.splitlines()[-1].split() == ["all", "1", "shows", "1", "1", "0"]


@respx.mock
def test_cli_sync_reports_a_truncated_feed_on_the_shows_row():
    write_registry(SHOW, CORE_SHOW)
    respx.get(FEED_URL).mock(return_value=ok(CUTS["inside-an-item"][0]))
    respx.get(CORE_SHOW.rss).mock(return_value=ok(feed(item())))

    result = invoke("sync")

    assert result.exit_code == 0
    assert table(result)["gridtalk"][:4] == ["gridtalk", "failed", "2", "2"]
    assert "page 1: document ends early" in result.stdout
    assert result.stdout.splitlines()[-1].split() == ["all", "2", "shows", "3", "3", "1"]


@respx.mock
def test_cli_sync_show_option_can_be_repeated_and_limits_the_run():
    third = Show(id="third", name="Third", rss="https://feeds.example/third.xml")
    write_registry(SHOW, CORE_SHOW, third)
    respx.get(FEED_URL).mock(return_value=ok(feed(item())))
    respx.get(third.rss).mock(return_value=ok(feed(item())))
    skipped = respx.get(CORE_SHOW.rss).mock(return_value=ok(feed(item())))

    result = invoke("sync", "--show", "gridtalk", "--show", "third")

    assert result.exit_code == 0
    assert set(table(result)) == {"gridtalk", "third", "all"}
    assert skipped.call_count == 0


@respx.mock
def test_cli_sync_tier_option_limits_the_run():
    write_registry(SHOW, CORE_SHOW)
    respx.get(CORE_SHOW.rss).mock(return_value=ok(feed(item())))
    other = respx.get(FEED_URL).mock(return_value=ok(feed(item())))

    result = invoke("sync", "--tier", "core")

    assert set(table(result)) == {"corewatt", "all"}
    assert other.call_count == 0


def test_cli_sync_rejects_an_unknown_tier():
    write_registry(SHOW)

    assert invoke("sync", "--tier", "platinum").exit_code == 2


@respx.mock
def test_cli_sync_rejects_an_unknown_show_without_fetching_anything():
    write_registry(SHOW)

    result = invoke("sync", "--show", "gridtalk", "--show", "typo")

    assert result.exit_code == 2
    assert "typo" in result.output
    assert respx.calls.call_count == 0


def test_cli_sync_rejects_zero_workers():
    write_registry(SHOW)

    assert invoke("sync", "--workers", "0").exit_code == 2


@respx.mock
def test_cli_sync_workers_option_is_accepted():
    write_registry(SHOW, CORE_SHOW)
    respx.get(FEED_URL).mock(return_value=ok(feed(item())))
    respx.get(CORE_SHOW.rss).mock(return_value=ok(feed(item())))

    assert invoke("sync", "--workers", "2").exit_code == 0


@respx.mock
def test_cli_sync_force_refetches_an_unchanged_feed():
    write_registry(SHOW)
    route = respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    invoke("sync")

    result = invoke("sync", "--force")

    assert route.calls[-1].response.status_code == 200
    assert table(result)["gridtalk"][1] == "synced"


@respx.mock
def test_cli_sync_failing_show_does_not_stop_the_others():
    write_registry(SHOW, CORE_SHOW)
    respx.get(FEED_URL).mock(return_value=httpx.Response(404))
    respx.get(CORE_SHOW.rss).mock(return_value=ok(feed(item())))

    result = invoke("sync")

    assert result.exit_code == 0
    rows = table(result)
    assert rows["gridtalk"][1] == "failed"
    assert "404" in " ".join(rows["gridtalk"])
    assert rows["corewatt"][1] == "synced"
    assert result.stdout.splitlines()[-1].split() == ["all", "2", "shows", "1", "1", "1"]


@respx.mock
def test_cli_sync_exits_non_zero_when_every_show_failed():
    write_registry(SHOW, CORE_SHOW)
    respx.get(FEED_URL).mock(return_value=httpx.Response(404))
    respx.get(CORE_SHOW.rss).mock(return_value=httpx.Response(500))

    result = invoke("sync")

    assert result.exit_code == 1
    assert result.stdout.splitlines()[-1].split() == ["all", "2", "shows", "0", "0", "2"]


@respx.mock
def test_cli_sync_show_without_a_feed_is_skipped_with_a_message():
    write_registry(SHOW, NO_FEED_SHOW)
    respx.get(FEED_URL).mock(return_value=ok(feed(item())))

    result = invoke("sync")

    assert result.exit_code == 0
    assert table(result)["exclusive"] == ["exclusive", "skipped", "0", "0", "no", "rss", "feed"]


@respx.mock
def test_cli_sync_skipped_shows_cannot_mask_a_total_failure():
    write_registry(SHOW, NO_FEED_SHOW)
    respx.get(FEED_URL).mock(return_value=httpx.Response(404))

    assert invoke("sync").exit_code == 1


def test_cli_sync_only_skipped_shows_is_not_a_failure():
    write_registry(NO_FEED_SHOW)

    assert invoke("sync").exit_code == 0


def test_cli_sync_with_nothing_selected_says_so():
    write_registry(SHOW)

    result = invoke("sync", "--tier", "watch")

    assert result.exit_code == 0
    assert result.stdout.strip() == "no shows selected"


def test_cli_sync_interrupted_by_ctrl_c_abandons_the_queue(monkeypatch):
    shows = [Show(id=f"show-{number}", name=f"Show {number}") for number in range(10)]
    started = []

    def interrupted(_client, show, _paths, _force):
        started.append(show.id)
        if len(started) == 1:
            raise KeyboardInterrupt
        time.sleep(0.05)  # Leaves the main thread time to cancel what is still queued.
        return SyncResult(show.id, "synced")

    monkeypatch.setattr(kb.commands.feeds, "sync_show", interrupted)
    write_registry(*shows)

    invoke("sync", "--workers", "1")

    assert len(started) < len(shows)


@respx.mock
def test_cli_sync_resumes_after_a_run_killed_between_shows(monkeypatch):
    write_registry(SHOW, CORE_SHOW)
    first = respx.get(FEED_URL).mock(side_effect=origin(feed(item())))
    second = respx.get(CORE_SHOW.rss).mock(side_effect=origin(feed(item())))
    real_sync_show = kb.feeds.sync_show

    def killed_after_first_show(client, show, paths, force):
        if show.id == "corewatt":
            raise KeyboardInterrupt
        return real_sync_show(client, show, paths, force)

    with monkeypatch.context() as patch:
        patch.setattr(kb.commands.feeds, "sync_show", killed_after_first_show)
        invoke("sync", "--workers", "1")

    assert second.call_count == 0

    result = invoke("sync", "--workers", "1")

    rows = table(result)
    assert first.calls[-1].response.status_code == 304
    assert rows["gridtalk"][1] == "unchanged"
    assert rows["corewatt"][1:3] == ["synced", "1"]
