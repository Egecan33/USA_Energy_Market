"""The teaching dashboard: collect the repo, render Markdown and assemble one HTML file.

docs/dashboard.md is the contract, and `_collect` follows its Data Contract key for key. Nothing
here trusts what it reads. The page gets strings it shows as text, links that were checked, and
HTML from markdown-it with raw HTML off. No clock is read and every list has a stated order, so
the same repo gives the same bytes.
"""

from __future__ import annotations

import base64
import json
import math
import re
import zlib
from collections import Counter
from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml
from frontmatter.default_handlers import YAMLHandler
from markdown_it import MarkdownIt
from markdown_it.common.utils import escapeHtml
from markdown_it.rules_block import StateBlock
from markdown_it.rules_core import StateCore
from markdown_it.rules_inline import StateInline
from markdown_it.token import Token
from mdit_py_plugins.container import container_plugin
from mdit_py_plugins.dollarmath import dollarmath_plugin
from mdit_py_plugins.dollarmath.index import math_inline_dollar

from kb.citations import UNTIMED, short_timestamp
from kb.config import Paths, get_paths
from kb.evidence import _item_text, _items
from kb.io import atomic_write_text, read_jsonl_dicts
from kb.mined import DOCUMENT, EPISODE, Extraction, Library, iter_extractions
from kb.models import Episode, Show
from kb.notes import WIKILINK, Note, read_note
from kb.selection import estimated_seconds
from kb.textutil import block_id, normalize_for_match, parse_ts, printable_line, safe_title, slugify
from kb.transcripts.store import transcript_path

PAGE_TITLE = "US Energy Knowledge Base"
MAX_PAGE_BYTES = 16_000_000

_LESSON_STATUSES = ("taslak", "dogrulandi")
_PLANNED = "plan"
_HUES = 9
_IMPORTANCE = {"seminal": 4, "core": 3, "recent": 2, "supporting": 1}
_CONTAINERS = ("kopru", "formul", "ornek", "veri", "dikkat")
_LISTED_HEADING_LEVELS = (1, 2, 3)
_SLUG_WORDS = 24
_TAXONOMY_SHARDS = "taxonomy"
_LIBRARY_SHARDS = "library"
_YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
_READ_ERRORS = (OSError, ValueError, yaml.YAMLError)
_ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")

_WEB_URL = re.compile(r'https?://[^\s<>"\x00-\x1f\x7f]+', re.IGNORECASE)
_SCRIPT_ESCAPES = (
    ("<", "\\u003c"),
    (">", "\\u003e"),
    ("&", "\\u0026"),
    (chr(0x2028), "\\u2028"),
    (chr(0x2029), "\\u2029"),
)

_LAB_LINE = re.compile(r"\{\{lab:([A-Za-z0-9][A-Za-z0-9-]*)\}\}[ \t]*$")
_COMMENT_LINE = re.compile(r"<!--.*-->[ \t]*$")
_BLOCK_ANCHOR = re.compile(r"\^(?:t\d{6}|p\d{4})[ \t]*(?=\n|$)")
_TRANSCRIPT_SOURCE = re.compile(rb'"source"\s*:\s*"([a-z-]+)"')
_PARAGRAPH_ID = re.compile(r"p\d{4}")

_EVIDENCE_FIELDS = {
    EPISODE: (("claim", "claims"), ("number", "numbers"), ("prediction", "predictions")),
    DOCUMENT: (("finding", "findings"),),
}
# The contract has no findings: a document's finding is the claim it makes.
_CONTRACT_KIND = {"finding": "claim"}
_EVIDENCE_COUNTS = {"claim": "claims", "number": "numbers", "prediction": "predictions"}

_FONT_FAMILIES = {
    "barlow": "Barlow",
    "barlow-semi-condensed": "Barlow Semi Condensed",
    "source-serif-4": "Source Serif 4",
}
_FONT_FILE = re.compile(r".+?-(latin-ext|latin)-(\d{3})-(normal|italic)\.woff2")
# As the @fontsource stylesheets give them. Turkish needs both: ı is in latin, ş ğ İ in latin-ext.
_UNICODE_RANGES = {
    "latin": (
        "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,"
        "U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
    ),
    "latin-ext": (
        "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,"
        "U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,"
        "U+A720-A7FF"
    ),
}
_KATEX_FONT_SOURCE = re.compile(
    r'src:url\(fonts/([\w-]+\.woff2)\) format\("woff2"\)(?:,url\([^)]*\) format\("\w+"\))*'
)
_SIDES_META = '<meta name="claude:viewport-fit-sides" content="cover">'
_STYLE_END = re.compile(r"</(style)", re.IGNORECASE)
_SCRIPT_END = re.compile(r"</(script)", re.IGNORECASE)


# Safe values


def safe_url(value: object) -> str:
    """Return an http or https URL, or nothing. A browser would act on anything else."""
    url = value.strip() if isinstance(value, str) else ""
    return url if _WEB_URL.fullmatch(url) else ""


def embed_json(value: object) -> str:
    """Serialize for a script block, where `</script>` would end the block in any string."""
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    # A lone surrogate from a mined file could not be written as UTF-8.
    text = text.encode("utf-8", "replace").decode("utf-8")
    # str.translate would visit every character, and it took half the time of a capped build.
    for character, escape in _SCRIPT_ESCAPES:
        text = text.replace(character, escape)
    return text


def _text(value: object) -> str:
    """Return a scalar as text. YAML reads 5.1 as a number and 2026-11-01 as a date."""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, int | float) and not isinstance(value, bool):
        return str(value)
    return ""


def _texts(value: object) -> list[str]:
    return [text for text in map(_text, value) if text] if isinstance(value, list) else []


def _number(value: object) -> int:
    """Return a whole number. Anything else, a bool or NaN included, counts as zero."""
    if isinstance(value, bool) or not isinstance(value, int | float):
        return 0
    return int(value) if math.isfinite(value) else 0


def _slug(text: str) -> str:
    """Make an ASCII ID for a hash route. NFKD leaves no ASCII form of the dotless ı."""
    return slugify(text.replace("ı", "i"), max_words=_SLUG_WORDS)


def _fields(entry: dict, keys: Iterable[str]) -> dict[str, str]:
    return {key: _text(entry.get(key)) for key in keys}


def _listed(raw: object, *keys: str) -> list[dict]:
    """Return the entries of a file that holds them under a key or as a bare list."""
    if isinstance(raw, list):
        return [entry for entry in raw if isinstance(entry, dict)]
    if isinstance(raw, dict):
        return [entry for key in keys for entry in _items(raw, key)]
    return []


# Markdown


@dataclass(frozen=True)
class Rendered:
    html: str
    headings: list[dict]


_inline_dollars = math_inline_dollar(allow_space=False, allow_digits=True)


def _pandoc_math(state: StateInline, silent: bool) -> bool:
    """Read inline math by the Pandoc rule, which also keeps `20$/MWh ve 30$/MWh` as text.

    The plugin's own digit check looks at src[-1] when the math opens the text, the wrong end, so
    it would miss "$x$ is 5". The rule therefore runs with that check off and it is made here.
    """
    start = state.pos
    if start and state.src[start - 1].isdigit():
        return False
    if not _inline_dollars(state, True):
        return False
    end, state.pos = state.pos, start
    return not state.src[end : end + 1].isdigit() and _inline_dollars(state, silent)


def _wikilink(state: StateInline, silent: bool) -> bool:
    """Read an Obsidian link as an in-app link if its target is known, else as its plain text."""
    if state.src[state.pos] not in "![":
        return False
    match = WIKILINK.match(state.src, state.pos)
    if match is None:
        return False
    if not silent:
        # Inside a table the pipe is written \| and the table rule removes the backslash.
        target = match[1].strip()
        href = state.env["targets"].get(normalize_for_match(target))
        if href:
            state.push("link_open", "a", 1).attrSet("href", href)
        state.push("text", "", 0).content = (match[3] or "").strip() or target
        if href:
            state.push("link_close", "a", -1)
    state.pos = match.end()
    return True


def _block_anchor(state: StateInline, silent: bool) -> bool:
    """Drop a transcript block ID such as ^t001234, which only Obsidian can use."""
    if state.src[state.pos] != "^":
        return False
    match = _BLOCK_ANCHOR.match(state.src, state.pos)
    if match is None or state.src[state.pos - 1] not in " \t":
        return False
    if not silent:
        state.pending = state.pending.rstrip(" \t")
    state.pos = match.end()
    return True


def _lab_block(state: StateBlock, start_line: int, end_line: int, silent: bool) -> bool:
    """Turn a line holding only {{lab:<id>}} into a block the page fills with a calculator."""
    if state.is_code_block(start_line):
        return False
    start = state.bMarks[start_line] + state.tShift[start_line]
    match = _LAB_LINE.match(state.src, start, state.eMarks[start_line])
    if match is None:
        return False
    if not silent:
        token = state.push("lab_embed", "div", 0)
        token.block = True
        token.meta["lab"] = match[1]
        token.map = [start_line, start_line + 1]
        state.line = start_line + 1
    return True


def _comment_block(state: StateBlock, start_line: int, end_line: int, silent: bool) -> bool:
    """Drop a line holding only an HTML comment, which would otherwise show as text."""
    if state.is_code_block(start_line):
        return False
    start = state.bMarks[start_line] + state.tShift[start_line]
    if _COMMENT_LINE.match(state.src, start, state.eMarks[start_line]) is None:
        return False
    if not silent:
        state.line = start_line + 1
    return True


def _keep_web_links(state: StateCore) -> None:
    """Keep web and in-app links. Any other keeps its text and loses its target.

    Images go the same way: the page must not touch the network, and a remote image would.
    """
    for block in state.tokens:
        if block.type != "inline" or block.children is None:
            continue
        kept: list[Token] = []
        dropping = False
        for token in block.children:
            if token.type == "image":
                alt = Token("text", "", 0)
                alt.content = token.content
                kept.append(alt)
                continue
            if token.type == "link_open":
                href = str(token.attrGet("href") or "")
                web = bool(safe_url(href))
                dropping = not (web or href.startswith("#"))
                if dropping:
                    continue
                if web:
                    token.attrSet("target", "_blank")
                    token.attrSet("rel", "noopener noreferrer")
            elif token.type == "link_close" and dropping:
                dropping = False
                continue
            kept.append(token)
        block.children = kept


def _render_math_inline(self, tokens: Sequence[Token], index: int, options, env) -> str:
    return f'<span class="math">{escapeHtml(tokens[index].content.strip())}</span>'


def _render_math_block(self, tokens: Sequence[Token], index: int, options, env) -> str:
    return f'<div class="math block">{escapeHtml(tokens[index].content.strip())}</div>\n'


def _render_lab(self, tokens: Sequence[Token], index: int, options, env) -> str:
    return f'<div class="lab-embed" data-lab="{tokens[index].meta["lab"]}"></div>\n'


def _render_table_open(self, tokens: Sequence[Token], index: int, options, env) -> str:
    """Give a table the page's style. The page wraps it, in a box a keyboard can scroll."""
    tokens[index].attrSet("class", "data-table")
    return self.renderToken(tokens, index, options, env)


def _parser() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": False, "xhtmlOut": False})
    md.enable(["table", "strikethrough"])
    md.add_render_rule("table_open", _render_table_open)
    dollarmath_plugin(md, allow_labels=False, allow_space=False, allow_blank_lines=False)
    md.inline.ruler.at("math_inline", _pandoc_math)
    md.add_render_rule("math_inline", _render_math_inline)
    md.add_render_rule("math_block", _render_math_block)
    for name in _CONTAINERS:
        container_plugin(md, name)

    md.inline.ruler.before("link", "wikilink", _wikilink)
    md.inline.ruler.before("wikilink", "block_anchor", _block_anchor)
    interrupts = {"alt": ["paragraph", "reference", "blockquote", "list"]}
    md.block.ruler.before("paragraph", "lab_embed", _lab_block, interrupts)
    md.block.ruler.before("paragraph", "comment_line", _comment_block, interrupts)
    md.add_render_rule("lab_embed", _render_lab)

    # Every link reaches _keep_web_links, so a bad one can lose its target and keep its text.
    md.validateLink = lambda url: True
    md.core.ruler.after("inline", "keep_web_links", _keep_web_links)
    return md


_MARKDOWN = _parser()


def _inline_text(inline: Token) -> str:
    """Return what a heading reads as, without its markup."""
    parts = []
    for child in inline.children or []:
        if child.type in ("text", "code_inline", "math_inline"):
            parts.append(child.content)
        elif child.type == "softbreak":
            parts.append(" ")
    return "".join(parts).strip()


def _number_headings(tokens: Sequence[Token]) -> list[dict]:
    """Give every heading an ID and list the ones a contents rail would show.

    The `h-` prefix keeps a heading from taking an ID the page itself uses, such as `kb-data`.
    """
    headings = []
    used: set[str] = set()
    for token, inline in zip(tokens, tokens[1:], strict=False):
        if token.type != "heading_open":
            continue
        text = _inline_text(inline)
        base = f"h-{_slug(text)}"
        heading_id, copy = base, 1
        while heading_id in used:
            copy += 1
            heading_id = f"{base}-{copy}"
        used.add(heading_id)
        token.attrSet("id", heading_id)
        level = int(token.tag[1:])
        if level in _LISTED_HEADING_LEVELS:
            headings.append({"id": heading_id, "text": text, "level": level})
    return headings


def render_markdown(text: str, targets: Mapping[str, str]) -> Rendered:
    """Render Markdown. `targets` maps normalized titles to routes, as `link_targets` builds."""
    env = {"targets": targets}
    tokens = _MARKDOWN.parse(text, env)
    headings = _number_headings(tokens)
    return Rendered(_MARKDOWN.renderer.render(tokens, _MARKDOWN.options, env), headings)


def link_targets(guides: Iterable[dict], terms: Iterable[dict]) -> dict[str, str]:
    """Map the names a wikilink may use to routes. Guides win, then term names, then aliases."""
    terms = list(terms)
    targets = {normalize_for_match(guide["title"]): f"#rehber-{guide['id']}" for guide in guides}
    for term in terms:
        targets.setdefault(normalize_for_match(term["name"]), f"#terim-{term['id']}")
    for term in terms:
        for alias in term["aliases"]:
            targets.setdefault(normalize_for_match(alias), f"#terim-{term['id']}")
    return targets


# Reading


@dataclass
class _Run:
    """What one build shares: the repo, its warnings and each YAML file, parsed once."""

    paths: Paths
    warnings: list[str] = field(default_factory=list)
    _parsed: dict[Path, object] = field(default_factory=dict)

    def warn(self, message: str) -> None:
        self.warnings.append(printable_line(message))

    def relative(self, path: Path) -> str:
        return path.relative_to(self.paths.root).as_posix()

    def read_yaml(self, path: Path) -> object:
        """Read a YAML file. A missing file is empty, and an unreadable one costs only itself."""
        if path not in self._parsed:
            self._parsed[path] = self._parse(path)
        return self._parsed[path]

    def _parse(self, path: Path) -> object:
        try:
            return yaml.load(path.read_text(encoding="utf-8"), Loader=_YAML_LOADER)
        except FileNotFoundError:
            return None
        except _READ_ERRORS as error:
            self.warn(f"{self.relative(path)}: {error}")
            return None

    def read_note(self, path: Path) -> Note | None:
        try:
            return read_note(path)
        except _READ_ERRORS as error:
            self.warn(f"{self.relative(path)}: {error}")
            return None

    def content(self, name: str) -> object:
        return self.read_yaml(self.paths.dashboard_content / name)

    def shards(self, folder: str) -> list[Path]:
        return sorted((self.paths.registry / "shards" / folder).glob("*.yaml"))


def _registry_files(run: _Run, file_name: str, shards: str) -> list[Path]:
    """Name the merged registry file, or until it exists the shards it will be merged from."""
    merged = run.paths.registry / file_name
    return [merged] if merged.exists() else run.shards(shards)


# The taxonomy


def _pillars(run: _Run) -> list[dict]:
    """List the pillars. Before the taxonomy is merged only the schema names them all."""
    raw = run.read_yaml(run.paths.registry / "taxonomy.yaml")
    listed = [_fields(entry, ("id", "name")) for entry in _listed(raw, "pillars")]
    if listed:
        return listed
    try:
        schema = json.loads(
            (run.paths.schemas / "episode_mining.schema.json").read_text(encoding="utf-8")
        )
        pillars = schema["$defs"]["pillar"]["enum"]
    except (OSError, ValueError, KeyError, TypeError):
        return []
    return [{"id": pillar, "name": pillar.replace("-", " ").title()} for pillar in pillars]


def _taxonomy_entries(raw: object) -> Iterable[tuple[dict, str]]:
    for entry in _listed(raw, "concepts"):
        yield entry, "definition"
    for entry in _listed(raw, "entities"):
        yield entry, "note"


def _terms(run: _Run) -> list[dict]:
    """Merge concepts and entities by ID, with the first entry winning.

    A name repeated in a second pillar's shard does belong to that pillar too, so it keeps both.
    """
    terms: dict[str, dict] = {}
    for path in _registry_files(run, "taxonomy.yaml", _TAXONOMY_SHARDS):
        shard_pillar = [path.stem] if path.parent != run.paths.registry else []
        for entry, definition in _taxonomy_entries(run.read_yaml(path)):
            name = _text(entry.get("name"))
            if not name:
                continue
            pillars = _texts(entry.get("pillars")) or shard_pillar
            term = terms.get(_slug(name))
            if term:
                term["pillars"] += [pillar for pillar in pillars if pillar not in term["pillars"]]
                continue
            terms[_slug(name)] = {
                "id": _slug(name),
                "name": name,
                "aliases": _texts(entry.get("aliases")),
                "definition": _text(entry.get(definition)),
                "tr": _text(entry.get("tr")),
                "pillars": list(pillars),
                # Not in the contract, but the page must not gloss an everyday word.
                "no_autolink": _texts(entry.get("no_autolink")),
            }
    return sorted(terms.values(), key=lambda term: (term["name"].casefold(), term["id"]))


# The library


def _unique_entries(entries: Iterable[dict], seen: set[str]) -> list[tuple[str, dict]]:
    """Pair entries with their IDs, keeping the first entry for each ID."""
    unique = []
    for entry in entries:
        name = _text(entry.get("title") or entry.get("name"))
        entry_id = _text(entry.get("id")) or _slug(name)
        if name and entry_id not in seen:
            seen.add(entry_id)
            unique.append((entry_id, entry))
    return unique


def _shelf(run: _Run, file_name: str, *keys: str) -> Iterable[dict]:
    for path in _registry_files(run, file_name, _LIBRARY_SHARDS):
        yield from _listed(run.read_yaml(path), *keys)


def _document_row(kind: str, doc_id: str, entry: dict, has_text: bool, mined: dict | None) -> dict:
    data = mined or {}
    return {
        "id": doc_id,
        "kind": kind,
        "title": _text(entry.get("title")),
        "authors": _texts(entry.get("authors")),
        "year": _number(entry.get("year")),
        "venue": _text(entry.get("venue") or entry.get("publisher")),
        "url": safe_url(entry.get("url")) or safe_url(entry.get("pdf_url")),
        "pillars": _texts(entry.get("pillars")),
        "why": _text(entry.get("why")),
        "importance": _IMPORTANCE.get(_text(entry.get("importance")), 0),
        "has_text": has_text,
        "mined": mined is not None,
        "signal": _number(data.get("signal")),
        "summary": _text(data.get("summary")),
    }


def _load_documents(run: _Run) -> list[tuple[str, str, dict]]:
    """Read papers, reports and books as (kind, ID, entry). An ID names one source of any kind."""
    seen: set[str] = set()
    documents = []
    for kind, file_name, key in (
        ("paper", "papers.yaml", "papers"),
        ("report", "reports.yaml", "reports"),
        ("book", "books.yaml", "books"),
    ):
        unique = _unique_entries(_shelf(run, file_name, key), seen)
        documents += [(kind, doc_id, entry) for doc_id, entry in unique]
    return documents


def _documents(
    run: _Run, documents: list[tuple[str, str, dict]], mined: dict[str, dict]
) -> list[dict]:
    with_text = {path.stem for path in run.paths.text_papers.glob("*.md")}
    rows = [
        _document_row(kind, doc_id, entry, doc_id in with_text, mined.get(doc_id))
        for kind, doc_id, entry in documents
    ]
    return sorted(rows, key=lambda row: (-row["importance"], row["title"].casefold(), row["id"]))


def _datasets(run: _Run) -> list[dict]:
    # The shards list these under `datasets`, whatever the merged file ends up using.
    entries = _shelf(run, "data_sources.yaml", "datasets", "data_sources")
    rows = [
        {
            "id": dataset_id,
            "name": _text(entry.get("name") or entry.get("title")),
            "publisher": _text(entry.get("publisher")),
            "what": _text(entry.get("what")),
            "access": _text(entry.get("access")),
            "url": safe_url(entry.get("url")),
            "pillars": _texts(entry.get("pillars")),
        }
        for dataset_id, entry in _unique_entries(entries, set())
    ]
    return sorted(rows, key=lambda row: (row["name"].casefold(), row["id"]))


# Podcasts


def _load_shows(run: _Run, library: Library) -> dict[str, Show]:
    try:
        return library.shows
    except _READ_ERRORS as error:
        run.warn(f"registry/podcasts.yaml: {error}")
        return {}


def _load_selection(run: _Run) -> list[dict]:
    try:
        rows = read_jsonl_dicts(run.paths.selection)
    except (OSError, ValueError) as error:
        run.warn(f"{run.relative(run.paths.selection)}: {error}")
        return []
    return [row for row in rows if isinstance(row, dict) and isinstance(row.get("episode_id"), str)]


def _selected_hours(selection: list[dict]) -> float:
    seconds = sum(estimated_seconds(_number(row.get("duration_sec"))) for row in selection)
    return round(seconds / 3600, 1)


def _transcript_source(path: Path) -> str:
    """Say where a transcript came from, reading only the head of its file.

    The selection runs to thousands of episodes, and parsing every transcript for this one field
    would take longer than all the rest of the build.
    """
    try:
        with path.open("rb") as stream:
            match = _TRANSCRIPT_SOURCE.search(stream.read(1024))
    except OSError:
        return ""
    return match[1].decode("ascii") if match else "unknown"


def _show_rows(shows: dict[str, Show], catalog: Iterable[Episode]) -> list[dict]:
    counts: Counter[str] = Counter()
    latest: dict[str, date] = {}
    for episode in catalog:
        counts[episode.show_id] += 1
        latest[episode.show_id] = max(episode.date, latest.get(episode.show_id, episode.date))
    rows = []
    for show in shows.values():
        links = (show.website, show.youtube, show.spotify_url, show.rss)
        newest = latest.get(show.id)
        rows.append(
            {
                "id": show.id,
                "name": show.name,
                "hosts": show.hosts,
                "tier": show.tier,
                "access": show.access,
                "pillars": show.pillars,
                "focus": show.focus,
                "perspective": show.perspective,
                "episodes": counts[show.id],
                "last_episode": newest.isoformat() if newest else "",
                "url": next(filter(None, map(safe_url, links)), ""),
            }
        )
    return rows


def _episode_row(run: _Run, episode: Episode, mined: dict | None) -> dict:
    data = mined or {}
    return {
        "id": episode.id,
        "show": episode.show_id,
        "title": episode.title,
        "date": episode.date.isoformat(),
        "minutes": round((episode.duration_sec or 0) / 60),
        "transcript": _transcript_source(transcript_path(run.paths, episode)),
        "mined": mined is not None,
        "signal": _number(data.get("signal")),
        "one_liner": _text(data.get("one_liner")),
        "summary": _text(data.get("summary")),
        "url": safe_url(episode.link),
    }


def _episode_rows(
    run: _Run,
    catalog: Mapping[str, Episode],
    selection: list[dict],
    mined: dict[str, dict],
) -> list[dict]:
    """Join the selected or mined episodes, newest first. The rest of the catalog stays out."""
    wanted = dict.fromkeys([*(row["episode_id"] for row in selection), *mined])
    lost = [episode_id for episode_id in wanted if episode_id not in catalog]
    if lost:
        run.warn(f"{len(lost)} selected or mined episodes are not in the catalog, as {lost[0]}")
    rows = [
        _episode_row(run, catalog[episode_id], mined.get(episode_id))
        for episode_id in wanted
        if episode_id in catalog
    ]
    rows.sort(key=lambda row: row["id"])
    rows.sort(key=lambda row: row["date"], reverse=True)
    return rows


# Lessons and content


def _quiz(run: _Run, lesson_id: str, meta: dict) -> list[dict]:
    questions = []
    for number, item in enumerate(_items(meta, "quiz"), start=1):
        choices = _texts(item.get("choices"))
        answer = item.get("answer")
        if not isinstance(answer, int) or isinstance(answer, bool):
            answer = -1
        if not 0 <= answer < len(choices):
            run.warn(f"lesson {lesson_id}: question {number} has no valid answer, so it is out")
            continue
        questions.append(
            {
                "q": _text(item.get("q")),
                "choices": choices,
                "answer": answer,
                "why": _text(item.get("why")),
            }
        )
    return questions


def _quiz_shape(meta: dict) -> list:
    """Track source positions and strict answer types before normalization drops entries."""
    raw = meta.get("quiz")
    if not isinstance(raw, list):
        return []
    shape = []
    for item in raw:
        if not isinstance(item, dict):
            shape.append(None)
            continue
        choices = item.get("choices")
        choice_mask = (
            tuple(bool(_text(choice)) for choice in choices) if isinstance(choices, list) else ()
        )
        answer = item.get("answer")
        shape.append((bool(_text(item.get("q"))), choice_mask, type(answer).__name__, answer))
    return shape


def _lesson_row(run: _Run, lesson_id: str, note: Note, targets: Mapping[str, str]) -> dict:
    meta = note.meta
    status = _text(meta.get("status"))
    rendered = render_markdown(note.body, targets)
    row = {
        "id": lesson_id,
        "track": _text(meta.get("track")),
        "title": _text(meta.get("title")) or lesson_id,
        "minutes": _number(meta.get("minutes")),
        # Anything else reads as taslak, since only a check earns dogrulandi.
        "status": status if status in _LESSON_STATUSES else _LESSON_STATUSES[0],
        "as_of": _text(meta.get("as_of")),
        "updated": _text(meta.get("updated")),
        "html": rendered.html,
        "headings": rendered.headings,
        "labs": _texts(meta.get("labs")),
        "sources": [
            {
                "title": _text(source.get("title")),
                "url": safe_url(source.get("url")),
                "section": _text(source.get("section")),
                # Not in the contract, but the lesson shape wants every source dated.
                "date": _text(source.get("date")),
            }
            for source in _items(meta, "sources")
        ],
        "quiz": _quiz(run, lesson_id, meta),
    }

    metadata_language = meta.get("source_metadata_lang")
    if isinstance(metadata_language, str) and metadata_language in {"en", "tr"}:
        row["source_metadata_lang"] = metadata_language
    return row


def _read_lesson(run: _Run, path: Path) -> Note | None:
    """Reject malformed YAML document types before python-frontmatter discards them."""
    try:
        text = path.read_text(encoding="utf-8").strip()
        handler = YAMLHandler()
        if not handler.detect(text):
            # Retain existing headerless/legacy format behavior.
            return run.read_note(path)
        header, body = handler.split(text)
        meta = yaml.load(header, Loader=_YAML_LOADER)
        if not isinstance(meta, dict):
            raise ValueError("lesson frontmatter must be a mapping")
        return Note(path=path, meta=meta, body=body.strip())
    except _READ_ERRORS as error:
        run.warn(f"{run.relative(path)}: {error}")
        return None


def _lessons(run: _Run, targets: Mapping[str, str]) -> dict[str, dict]:
    """Keep only actual usable variants; projection chooses a fallback at read time."""
    root = run.paths.dashboard_content / "lessons"
    # Flat lessons are a legacy Turkish input. A tr/ file always takes precedence.
    files = {"tr": {path.stem: path for path in sorted(root.glob("*.md"))}}
    for language in ("en", "tr"):
        files.setdefault(language, {}).update(
            (path.stem, path) for path in sorted((root / language).glob("*.md"))
        )
    lessons = {}
    for lesson_id in sorted(files["en"].keys() | files["tr"].keys()):
        variants: dict = {"id": lesson_id, "en": None, "tr": None}
        quizzes = {}
        for language in ("en", "tr"):
            path = files[language].get(lesson_id)
            if path is None:
                continue
            note = _read_lesson(run, path)
            if note is None:
                continue
            if not note.body.strip():
                run.warn(f"{run.relative(path)}: empty lesson, so this language is absent")
                continue
            row = _lesson_row(run, lesson_id, note, targets)
            if not row["html"].strip():
                run.warn(f"{run.relative(path)}: empty rendered lesson, so this language is absent")
                continue
            variants[language] = row
            quizzes[language] = (
                _quiz_shape(note.meta),
                [(len(item["choices"]), item["answer"]) for item in row["quiz"]],
            )
        if (
            variants["en"] is not None
            and variants["tr"] is not None
            and quizzes["en"] != quizzes["tr"]
        ):
            raise ValueError(f"lesson {lesson_id}: quiz question/choice counts or answers differ")
        if variants["en"] is not None or variants["tr"] is not None:
            lessons[lesson_id] = variants
    return lessons


def _track_lesson(plan: dict, variants: dict | None) -> dict:
    """Keep both catalogue labels, and describe each written lesson only once."""
    lesson_id = _text(plan.get("id"))
    variants = variants or {}
    english = variants.get("en") or {}
    turkish = variants.get("tr") or {}
    written = english or turkish
    return {
        "id": lesson_id,
        "title": english.get("title") or _text(plan.get("title")) or lesson_id,
        "title_tr": turkish.get("title") or _text(plan.get("title_tr")),
        "minutes": written.get("minutes") or _number(plan.get("minutes")),
        "status": written.get("status", _PLANNED),
        "labs": written.get("labs") or _texts(plan.get("labs")),
        "bridge": _text(plan.get("bridge")),
        "bridge_tr": _text(plan.get("bridge_tr")),
    }


def _tracks(run: _Run, lessons: dict[str, dict]) -> list[dict]:
    tracks = []
    placed: set[str] = set()
    for position, track in enumerate(_listed(run.content("tracks.yaml"), "tracks")):
        plans = [plan for plan in _items(track, "lessons") if _text(plan.get("id"))]
        placed |= {_text(plan.get("id")) for plan in plans}
        tracks.append(
            {
                **_fields(track, ("id", "title", "title_tr", "summary", "summary_tr")),
                "hue": _number(track.get("hue")) or position % _HUES + 1,
                "lessons": [
                    _track_lesson(plan, lessons.get(_text(plan.get("id")))) for plan in plans
                ],
            }
        )
    for lesson_id in sorted(lessons.keys() - placed):
        run.warn(f"lesson {lesson_id} is not in tracks.yaml, so no track shows it")
    return tracks


def _labs(run: _Run) -> list[dict]:
    keys = ("id", "title", "title_tr", "summary", "summary_tr", "track", "lesson")
    return [_fields(entry, keys) for entry in _listed(run.content("labs.yaml"), "labs")]


def _markets(run: _Run, guides: list[dict]) -> list[dict]:
    known = {normalize_for_match(guide["title"]): guide["id"] for guide in guides}
    known |= {normalize_for_match(guide["id"]): guide["id"] for guide in guides}
    rows = []
    for entry in _listed(run.content("markets.yaml"), "markets"):
        rows.append(
            {
                **_fields(entry, ("id", "name")),
                "states": _texts(entry.get("states")),
                "summary": _text(entry.get("summary")),
                "facts": [_fields(fact, ("label", "value")) for fact in _items(entry, "facts")],
                "guide": known.get(normalize_for_match(_text(entry.get("guide"))), ""),
            }
        )
    return rows


def _crosswalk_entry(entry: dict) -> dict:
    row = _fields(entry, ("system", "name", "note"))
    language = _text(entry.get("name_lang"))
    if language in ("en", "tr"):
        row["name_lang"] = language
    return row


def _atlas(run: _Run, targets: Mapping[str, str]) -> dict:
    raw = run.content("atlas.yaml")
    keys = ("id", "name", "owner", "kind", "access", "auth", "summary")
    systems = [
        {
            **_fields(entry, keys),
            "url": safe_url(entry.get("url")),
            "html": render_markdown(_text(entry.get("body")), targets).html,
        }
        for entry in _listed(raw, "systems")
    ]
    crosswalk = [
        {
            **_fields(entry, ("topic", "eptr")),
            "us": [_crosswalk_entry(row) for row in _items(entry, "us")],
        }
        for entry in _listed(raw, "crosswalk")
    ]
    return {"systems": systems, "crosswalk": crosswalk}


def _howto(run: _Run, targets: Mapping[str, str]) -> dict:
    """Render the how-to text. The contract names this file but gives it no key, so it gets one."""
    path = run.paths.dashboard_content / "howto.md"
    note = run.read_note(path) if path.exists() else None
    rendered = render_markdown(note.body if note else "", targets)
    return {"html": rendered.html, "headings": rendered.headings}


def _guides(run: _Run) -> list[tuple[dict, Note]]:
    """Read the guides and name them. Rendering waits, since a guide can link to any other."""
    guides = []
    for path in sorted(run.paths.field_guides.glob("*.md")):
        note = run.read_note(path)
        if note is not None:
            title = _text(note.meta.get("title")) or note.title
            guides.append(({"id": _slug(title), "title": title}, note))
    return guides


def _guide_row(name: dict, note: Note, targets: Mapping[str, str]) -> dict:
    rendered = render_markdown(note.body, targets)
    return {
        **name,
        "pillars": _texts(note.meta.get("pillars")),
        "status": _text(note.meta.get("status")),
        "as_of": _text(note.meta.get("as_of")),
        "html": rendered.html,
        "headings": rendered.headings,
    }


# Evidence


@dataclass(frozen=True)
class _Source:
    title: str
    date: str
    label: str = ""
    is_episode: bool = False
    untimed: bool = False


def _timestamp_label(at: object, untimed: bool = False) -> str:
    """Render an `at` as a reader reads it: 12:34, 1:02:03 or ¶12.

    A time from a placeholder publisher timeline reads `untimed`, as its vault citation does.
    """
    if not isinstance(at, str):
        return ""
    if _PARAGRAPH_ID.fullmatch(at):
        return short_timestamp(at)
    if untimed:
        return UNTIMED
    try:
        return short_timestamp(block_id(parse_ts(at)))
    except ValueError:
        return ""


def _citation(source: _Source, item: dict) -> str:
    """Name where an item sits. Transcript notes are not in the page, so this is a plain label."""
    if source.is_episode:
        where = _timestamp_label(item.get("at"), source.untimed)
    else:
        page = _number(item.get("page"))
        where = f"p. {page}" if page else ""
    return f"{source.label} {where}".strip()


def _document_source(entry: dict | None, doc_id: str) -> _Source:
    if entry is None:
        return _Source(title=doc_id, date="")
    authors = _texts(entry.get("authors"))
    author = authors[0].split()[-1] if authors else _text(entry.get("publisher"))
    year = _text(entry.get("year"))
    return _Source(
        title=_text(entry.get("title")),
        date=year,
        label=safe_title(f"{author} {year}".strip()) if author or year else "",
    )


def _episode_source(
    episode: Episode | None, episode_id: str, shows: Mapping[str, Show], untimed: bool = False
) -> _Source:
    if episode is None:
        return _Source(title=episode_id, date="", is_episode=True)
    show = shows.get(episode.show_id)
    return _Source(
        title=episode.title,
        date=episode.date.isoformat(),
        label=safe_title(show.name if show else episode.show_id),
        is_episode=True,
        untimed=untimed,
    )


def _evidence_counts(items: Iterable[dict]) -> dict[str, int]:
    counts = Counter(item["kind"] for item in items)
    return {plural: counts[kind] for kind, plural in _EVIDENCE_COUNTS.items()}


def _evidence_items(extraction: Extraction, source: _Source) -> Iterable[dict]:
    data = extraction.data
    pillars = _texts(data.get("pillars"))
    for kind, field_name in _EVIDENCE_FIELDS[extraction.kind]:
        for item in _items(data, field_name):
            text = _item_text(kind, item).strip()
            if text:
                yield {
                    "kind": _CONTRACT_KIND.get(kind, kind),
                    "text": text,
                    "pillars": pillars,
                    "source": extraction.id,
                    "source_title": source.title,
                    "citation": _citation(source, item),
                    "as_of": _text(item.get("as_of")) or source.date,
                    "confidence": _text(item.get("confidence")),
                }


def _evidence(
    extractions: list[Extraction],
    catalog: Mapping[str, Episode],
    shows: Mapping[str, Show],
    documents: list[tuple[str, str, dict]],
    untimed: Collection[str] = (),
) -> dict:
    """List the evidence strongest first, then newest, so a cap has only to cut the end.

    `untimed` names episodes whose transcript times are publisher placeholders.
    """
    entries = {doc_id: entry for _, doc_id, entry in documents}
    ranked: list[tuple[int, str, dict]] = []
    for extraction in extractions:
        if extraction.kind == EPISODE:
            episode = catalog.get(extraction.id)
            source = _episode_source(episode, extraction.id, shows, extraction.id in untimed)
        else:
            source = _document_source(entries.get(extraction.id), extraction.id)
        signal = _number(extraction.data.get("signal"))
        ranked += [(signal, source.date, row) for row in _evidence_items(extraction, source)]
    ranked.sort(key=lambda entry: entry[1], reverse=True)
    ranked.sort(key=lambda entry: entry[0], reverse=True)
    items = [row for _, _, row in ranked]
    counts = _evidence_counts(items)
    return {"totals": counts, "shown": dict(counts), "items": items}


def _trim_evidence(evidence: dict, count: int) -> dict:
    """Keep a prefix of the strongest evidence, with the original totals visible."""
    items = evidence["items"][:count]
    return {"totals": evidence["totals"], "shown": _evidence_counts(items), "items": items}


# The data contract


def _as_of(*dates: Iterable[str]) -> str:
    """Date the build by the newest thing in it. Today's date would change the bytes daily."""
    return max((day for group in dates for day in group if _ISO_DATE.fullmatch(day)), default="")


def _untimed_episodes(library: Library, mined_episodes: Mapping[str, dict]) -> set[str]:
    """Mined episodes whose transcript times are publisher placeholders."""
    untimed = set()
    for episode_id in mined_episodes:
        episode = library.episodes.get(episode_id)
        view = library.load_view(episode) if episode else None
        if view is not None and view.placeholder_timing:
            untimed.add(episode_id)
    return untimed


def _collect(run: _Run) -> dict:
    """Gather the whole Data Contract, keeping its key order."""
    paths = run.paths
    library = Library(paths)
    catalog = library.episodes
    shows = _load_shows(run, library)
    selection = _load_selection(run)
    extractions = list(iter_extractions(paths))
    mined_episodes = {item.id: item.data for item in extractions if item.kind == EPISODE}
    mined_documents = {item.id: item.data for item in extractions if item.kind == DOCUMENT}

    terms = _terms(run)
    named_guides = _guides(run)
    targets = link_targets([name for name, _ in named_guides], terms)
    guides = [_guide_row(name, note, targets) for name, note in named_guides]
    lessons = _lessons(run, targets)
    tracks = _tracks(run, lessons)
    labs = _labs(run)
    library_entries = _load_documents(run)
    documents = _documents(run, library_entries, mined_documents)
    datasets = _datasets(run)
    kinds = Counter(document["kind"] for document in documents)
    planned = [
        lesson for track in tracks for lesson in track["lessons"] if lesson["status"] == _PLANNED
    ]

    return {
        "as_of": _as_of(
            (episode.date.isoformat() for episode in catalog.values()),
            (guide["as_of"] for guide in guides),
            (
                row["as_of"]
                for variants in lessons.values()
                for language in ("en", "tr")
                if (row := variants[language]) is not None
            ),
        ),
        "stats": {
            "shows": len(shows),
            "shows_with_feed": sum(1 for show in shows.values() if show.rss),
            "episodes": len(catalog),
            "selected": len(selection),
            "selected_hours": _selected_hours(selection),
            "transcripts": sum(1 for _ in paths.transcripts.glob("*/*.json")),
            "mined_episodes": len(mined_episodes),
            "papers": kinds["paper"],
            "reports": kinds["report"],
            "books": kinds["book"],
            "datasets": len(datasets),
            "documents_with_text": sum(1 for _ in paths.text_papers.glob("*.md")),
            "mined_documents": len(mined_documents),
            "terms": len(terms),
            "guides": len(guides),
            "lessons_written": len(lessons),
            "lessons_planned": len(planned),
            "labs": len(labs),
        },
        "pillars": _pillars(run),
        "tracks": tracks,
        "lessons": lessons,
        "labs": labs,
        "markets": _markets(run, guides),
        "atlas": _atlas(run, targets),
        "guides": guides,
        "terms": terms,
        "shows": _show_rows(shows, catalog.values()),
        "episodes": _episode_rows(run, catalog, selection, mined_episodes),
        "documents": documents,
        "datasets": datasets,
        "evidence": _evidence(
            extractions, catalog, shows, library_entries, _untimed_episodes(library, mined_episodes)
        ),
        "howto": _howto(run, targets),
    }


# The page


def _font_data(path: Path) -> str:
    return f"data:font/woff2;base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def _font_faces(run: _Run) -> str:
    rules = []
    for path in sorted(run.paths.dashboard_vendor.glob("fonts/*/*.woff2")):
        family = _FONT_FAMILIES.get(path.parent.name)
        match = _FONT_FILE.fullmatch(path.name)
        if family is None or match is None:
            run.warn(f"{run.relative(path)}: not a font this page uses, so it is left out")
            continue
        subset, weight, style = match.groups()
        rules.append(
            f'@font-face{{font-family:"{family}";font-style:{style};font-weight:{weight};'
            f'font-display:swap;src:url({_font_data(path)}) format("woff2");'
            f"unicode-range:{_UNICODE_RANGES[subset]}}}"
        )
    if not rules:
        run.warn("dashboard/vendor/fonts holds no fonts, so the page falls back to system faces")
    return "\n".join(rules)


def _katex(run: _Run) -> tuple[str, str]:
    """Return KaTeX's stylesheet, with its fonts inlined as WOFF2, and its script."""
    folder = run.paths.dashboard_vendor / "katex"
    try:
        css = (folder / "katex.min.css").read_text(encoding="utf-8")
        script = (folder / "katex.min.js").read_text(encoding="utf-8")
    except OSError:
        run.warn("KaTeX is missing from dashboard/vendor/katex, so math shows as raw TeX")
        return "", ""

    def inline_font(match: re.Match[str]) -> str:
        return f'src:url({_font_data(folder / "fonts" / match[1])}) format("woff2")'

    return _KATEX_FONT_SOURCE.sub(inline_font, css), script


def _read_all(paths: Iterable[Path]) -> list[str]:
    return [path.read_text(encoding="utf-8") for path in sorted(paths)]


def _inline_style(css: str) -> str:
    return f"<style>{_STYLE_END.sub(r'<\\/\1', css)}</style>"


def _inline_script(script: str) -> str:
    """Inline a script. Either marker would end or derail the block from inside a string."""
    return f"<script>{_SCRIPT_END.sub(r'<\\/\1', script).replace('<!--', '<\\!--')}</script>"


def _has_side_gutters(css: str) -> bool:
    """Whether the page keeps the promise the sides meta makes, on both sides."""
    return all(
        re.search(rf"padding-{side}\s*:\s*max\([^;]*env\(\s*safe-area-inset-{side}\b", css)
        for side in ("left", "right")
    )


def _page_shell(run: _Run) -> tuple[str, str]:
    """Build the page around the JSON, returning what comes before it and after it."""
    paths = run.paths
    app_css = _read_all(paths.dashboard_app.glob("*.css"))
    app_js = _read_all(paths.dashboard_app.glob("*.js"))
    labs_js = _read_all(paths.dashboard_labs.glob("*.js"))
    katex_css, katex_js = _katex(run)
    inflater_path = paths.dashboard_vendor / "fflate" / "fflate-0.8.2.min.js"
    inflater_js = inflater_path.read_text(encoding="utf-8") if inflater_path.is_file() else ""
    if inflater_js:
        license_text = (inflater_path.parent / "LICENSE").read_text(encoding="utf-8")
        inflater_js = "/* fflate 0.8.2\n" + license_text.replace("*/", "* /") + "*/\n" + inflater_js
    else:
        run.warn("vendored fflate decoder is absent; packed data requires DecompressionStream")
    if not app_js:
        run.warn("dashboard/app has no scripts, so the page stays blank")

    head = [
        "<!doctype html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
    ]
    if _has_side_gutters("\n".join(app_css)):
        head.append(_SIDES_META)
    head.append(f"<title>{PAGE_TITLE}</title>")
    head += [_inline_style(css) for css in (_font_faces(run), katex_css, *app_css) if css]
    head += ["</head>", "<body>", '<div id="app"></div>']
    head += [
        _inline_script(script) for script in (katex_js, inflater_js, *app_js, *labs_js) if script
    ]
    head.append('<script type="application/json" id="kb-data">')
    return "\n".join(head), "</script>\n</body>\n</html>\n"


@dataclass(frozen=True)
class BuildReport:
    output: Path
    total: int
    sections: dict[str, int]
    warnings: list[str]
    over_budget: bool


def _byte_size(text: str) -> int:
    return len(text.encode("utf-8"))


def build_dashboard(paths: Paths | None = None, *, max_bytes: int = MAX_PAGE_BYTES) -> BuildReport:
    """Write the page. Past `max_bytes` the evidence is cut, weakest first, and that is recorded."""
    run = _Run(paths or get_paths())
    data = _collect(run)
    before, after = _page_shell(run)

    def packed_page() -> str:
        # zlib has no clock/header filename, so identical input gives identical bytes.
        raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        payload = zlib.compress(raw.encode("utf-8", "replace"), level=9)
        envelope = {"encoding": "deflate-base64", "data": base64.b64encode(payload).decode("ascii")}
        return before + embed_json(envelope) + after

    page = packed_page()
    if _byte_size(page) > max_bytes:
        evidence = data["evidence"]
        data["evidence"] = _trim_evidence(evidence, 0)
        page = packed_page()
        mandatory_size = _byte_size(page)
        if mandatory_size > max_bytes:
            raise ValueError(
                f"mandatory dashboard content is {mandatory_size} bytes, "
                f"over the budget of {max_bytes}; no output written"
            )
        # Measure actual compressed, assembled bytes. Always retain a known fitting prefix;
        # compression need not save the same number of bytes for each evidence item.
        lower, upper = 0, len(evidence["items"])
        while lower + 1 < upper:
            count = (lower + upper) // 2
            data["evidence"] = _trim_evidence(evidence, count)
            candidate = packed_page()
            if _byte_size(candidate) <= max_bytes:
                lower, page = count, candidate
            else:
                upper = count
        data["evidence"] = _trim_evidence(evidence, lower)
        run.warn(f"evidence capped to fit the page: {lower} of {len(evidence['items'])} shown")
    total = _byte_size(page)
    atomic_write_text(run.paths.dashboard_output, page)
    sections = {key: _byte_size(embed_json(value)) for key, value in data.items()}
    return BuildReport(run.paths.dashboard_output, total, sections, run.warnings, False)
