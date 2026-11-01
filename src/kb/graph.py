"""Load the vault, resolve links as Obsidian does, and analyse the link graph."""

from __future__ import annotations

import os
import re
from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import yaml

from kb.config import Paths, get_paths
from kb.io import atomic_write_json
from kb.notes import Note, WikiLink, find_wikilinks, iter_notes, read_note

HOME_NOTE = "Home.md"
TOP_RANKED = 10

_CODE_HINTS = ("`", "~~~", "\t", "    ")
_QUOTE_MARKER = re.compile(r" {0,3}> ?")
_ITEM_MARKER = re.compile(r" {0,3}(?:[-*+]|(\d{1,9})[.)])(?: +|$)")
_FENCE_OPENING = re.compile(r" {0,3}(`{3,}(?=[^`]*$)|~{3,})")
# Blocks of one line: ATX headings, table rows and thematic breaks.
_LINE_BLOCK = re.compile(r" {0,3}(?:#{1,6}(?: |$)|\||(?:(?:- *){3,}|(?:\* *){3,}|(?:_ *){3,})$)")
_SETEXT_UNDERLINE = re.compile(r" {0,3}(?:-+|=+) *$")
_ATX_HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
# A wikilink stays whole, because its anchor can quote the inline code of a heading. Escapes go
# next: a backslash stops a backtick from opening a span, though not from closing one.
_CODE_SPAN = re.compile(r"\[\[[^\]\[]*\]\]|\\.|(`+)(?!`).+?(?<!`)\1(?!`)|`+", re.S)


def _open_containers(line: str, containers: list[int | None]) -> tuple[int, int]:
    """Count the open containers a line continues, and find the column its content starts at."""
    offset = 0
    content_end = len(line.rstrip(" "))
    for depth, width in enumerate(containers):
        if width is None:
            marker = _QUOTE_MARKER.match(line, offset)
            if marker is None:
                return depth, offset
            offset = marker.end()
        elif offset < content_end:  # A blank line never closes a list item.
            if not line.startswith(" " * width, offset):
                return depth, offset
            offset += width
    return len(containers), offset


def _starts_block(rest: str) -> bool:
    markers = (_QUOTE_MARKER, _ITEM_MARKER, _FENCE_OPENING, _LINE_BLOCK)
    return not rest.strip(" ") or any(marker.match(rest) for marker in markers)


def _may_interrupt(item: re.Match, rest: str) -> bool:
    """Only an item with content, and numbered 1 if ordered, can interrupt a paragraph."""
    return bool(rest[item.end() :].strip(" ")) and int(item[1] or 1) == 1


def _item_width(item: re.Match, rest: str) -> int:
    """The column a list item's content starts at. Past four spaces, it is indented code."""
    marker = len(item[0].rstrip(" "))
    empty = not rest[item.end() :].strip(" ")
    return marker + 1 if empty or item.end() - marker > 4 else item.end()


def _closes_fence(rest: str, opening: str) -> bool:
    run = rest.strip(" ")
    return not rest.startswith("    ") and len(run) >= len(opening) and not run.strip(opening[0])


def _inline_blocks(text: str) -> tuple[list[list[str]], list[list[str]]]:
    """Split text into blocks of inline content, leaving out code blocks.

    Returns those blocks, and which of them are setext headings, since a heading of that kind
    shows only in the line after it.

    A line scanner for the CommonMark rules that decide what is code. What a line means depends
    on the blockquotes and list items around it: a fence ends with its container, indentation
    counts from the container's content, and only a block of its own can be indented code.
    """
    blocks: list[list[str]] = []
    setext: list[list[str]] = []
    containers: list[int | None] = []  # open blockquotes (None) and list items (their width)
    fence: tuple[str, int] | None = None  # the opening run, and how many containers hold it
    paragraph: list[str] | None = None
    empty_item = False  # the previous line opened a list item and put nothing in it
    for raw in text.split("\n"):
        line = raw.expandtabs(4)
        continued, offset = _open_containers(line, containers)
        rest = line[offset:]
        if empty_item and continued == len(containers) and not rest.strip(" "):
            containers.pop()  # A list item can start with at most one blank line.
        empty_item = False
        if fence:
            if continued == fence[1]:
                fence = None if _closes_fence(rest, fence[0]) else fence
                continue
            fence = None
        if continued < len(containers):
            if paragraph is not None and not _starts_block(rest):
                paragraph.append(raw)  # A lazy continuation needs no container markers.
                continue
            del containers[continued:]
            paragraph = None
        underlined = paragraph is not None and _SETEXT_UNDERLINE.match(rest)
        while not underlined and not _LINE_BLOCK.match(rest):
            quote = _QUOTE_MARKER.match(rest)
            item = _ITEM_MARKER.match(rest)
            if quote:
                containers.append(None)
                rest = rest[quote.end() :]
            elif item and (paragraph is None or _may_interrupt(item, rest)):
                width = _item_width(item, rest)
                containers.append(width)
                rest = rest[width:]
                empty_item = not rest.strip(" ")
            else:
                break
            paragraph = None
        opening = _FENCE_OPENING.match(rest)
        if opening:
            fence = (opening[1], len(containers))
            paragraph = None
        elif underlined:
            setext.append(paragraph)
            paragraph = None
        elif not rest.strip(" "):
            paragraph = None
        elif _LINE_BLOCK.match(rest):
            blocks.append([raw])
            paragraph = None
        elif paragraph is not None:
            paragraph.append(raw)
        elif not rest.startswith("    "):
            paragraph = [raw]
            blocks.append(paragraph)
    return blocks, setext


def _without_span(match: re.Match) -> str:
    return " " if match[1] else match[0]


def strip_code(text: str) -> str:
    """Drop code, where Obsidian sees no links, headings or block IDs."""
    if not any(hint in text for hint in _CODE_HINTS):  # Most notes, and every plain transcript.
        return text
    blocks, _ = _inline_blocks(text)
    return "\n\n".join(_CODE_SPAN.sub(_without_span, "\n".join(block)) for block in blocks)


def headings(text: str) -> list[str]:
    """Return every heading's text. Inline code stays, because it is part of the title."""
    blocks, setext = _inline_blocks(text)
    atx = _ATX_HEADING.findall("\n\n".join("\n".join(block) for block in blocks))
    return [*atx, *map(" ".join, setext)]


def string_list(value: object) -> list[str]:
    """The strings of a frontmatter list. Lint reports a malformed value; callers just cope."""
    return [item for item in value if isinstance(item, str)] if isinstance(value, list) else []


def _strings_in(value: object) -> Iterator[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings_in(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings_in(item)


def _unescaped(link: WikiLink) -> WikiLink:
    """Inside a Markdown table the pipe is written `\\|`, which leaves a stray backslash."""
    anchor = link.anchor.rstrip("\\") if link.anchor else None
    return WikiLink(link.target.rstrip("\\").rstrip(), anchor, link.alias)


def body_links(note: Note) -> list[WikiLink]:
    return [_unescaped(link) for link in find_wikilinks(strip_code(note.body))]


def note_links(note: Note) -> list[WikiLink]:
    """Every wikilink in a note: the body outside code, then frontmatter values."""
    frontmatter_text = "\n".join(_strings_in(note.meta))
    return body_links(note) + [_unescaped(link) for link in find_wikilinks(frontmatter_text)]


def _read(path: Path) -> tuple[Note | None, str | None]:
    """Read one note, returning what went wrong instead of raising.

    A note that cannot be parsed keeps its raw text as body, so its links still count. One
    that cannot be read at all has no note: it may be a dangling link, or gone since listing.
    """
    try:
        try:
            return read_note(path), None
        # python-frontmatter passes keys as keywords, so `content:` or `1:` is a TypeError.
        except (yaml.YAMLError, ValueError, TypeError) as parse_error:
            raw = path.read_text(encoding="utf-8", errors="replace")
            return Note(path=path, meta={}, body=raw), " ".join(str(parse_error).split())
    except OSError as read_error:
        return None, read_error.strerror or str(read_error)


def _link_targets(vault: Path) -> dict[str, Path]:
    """Map every name a link may use, casefolded, to its file."""
    targets: dict[str, Path] = {}
    for path in sorted(vault.rglob("*")):
        relative = path.relative_to(vault)
        # os.path.isdir, because Path.is_dir raises inside a folder with no search permission.
        if os.path.isdir(path) or any(part.startswith(".") for part in relative.parts):
            continue
        names = [path.name, relative.as_posix()]
        if path.suffix == ".md":
            names += [path.stem, relative.with_suffix("").as_posix()]
        for name in names:
            targets.setdefault(name.casefold(), path)
    return targets


@dataclass
class Vault:
    paths: Paths
    notes: list[Note]
    errors: dict[Path, str]  # notes that failed to parse, still in `notes` with their raw text
    unreadable: dict[Path, str]  # files with no readable content, so not in `notes`
    targets: dict[str, Path]

    def resolve(self, target: str) -> Path | None:
        """Find a link's file by stem or vault-relative path, ignoring case as Obsidian does."""
        return self.targets.get(target.strip("/").casefold())

    def relative(self, path: Path) -> str:
        return path.relative_to(self.paths.vault).as_posix()


def load_vault(paths: Paths | None = None) -> Vault:
    paths = paths or get_paths()
    templates = paths.system / "Templates"
    notes: list[Note] = []
    errors: dict[Path, str] = {}
    unreadable: dict[Path, str] = {}
    for path in iter_notes(paths.vault):
        if path.is_relative_to(templates) or os.path.isdir(path):
            continue
        note, error = _read(path)
        if note is None:
            unreadable[path] = error
            continue
        notes.append(note)
        if error:
            errors[path] = error
    return Vault(paths, notes, errors, unreadable, _link_targets(paths.vault))


def _pieces_after_removal(neighbours: dict[Path, set[Path]]) -> dict[Path, list[int]]:
    """Sizes of the parts each note's component falls into without it.

    Hopcroft-Tarjan articulation points. Iterative, because a long chain of notes would
    exceed Python's recursion limit.
    """
    order: dict[Path, int] = {}
    low: dict[Path, int] = {}
    size: dict[Path, int] = {}
    pieces: dict[Path, list[int]] = defaultdict(list)
    for root in sorted(neighbours):
        if root in order:
            continue
        order[root] = low[root] = len(order)
        size[root] = 1
        component = [root]
        stack: list[tuple[Path, Path | None, Iterator[Path]]] = [
            (root, None, iter(neighbours[root]))
        ]
        while stack:
            node, parent, pending = stack[-1]
            for other in pending:
                if other in order:
                    low[node] = min(low[node], order[other])
                    continue
                order[other] = low[other] = len(order)
                size[other] = 1
                component.append(other)
                stack.append((other, node, iter(neighbours[other])))
                break
            else:
                stack.pop()
                if parent is not None:
                    low[parent] = min(low[parent], low[node])
                    size[parent] += size[node]
                    if low[node] >= order[parent]:
                        pieces[parent].append(size[node])
        for node in component:
            rest = size[root] - 1 - sum(pieces[node])
            if rest:
                pieces[node].append(rest)
    return pieces


@dataclass
class LinkGraph:
    notes: dict[Path, Note]
    home: Path
    outbound: dict[Path, set[Path]]
    inbound: dict[Path, set[Path]]

    def _neighbours(self) -> dict[Path, set[Path]]:
        return {path: self.outbound[path] | self.inbound[path] for path in self.notes}

    def orphans(self) -> list[Path]:
        """Notes nothing links to, so a reader can never walk to them. Home is the way in."""
        return [path for path in sorted(self.notes) if not self.inbound[path] and path != self.home]

    def components(self) -> list[list[Path]]:
        """Weakly connected components, largest first."""
        neighbours = self._neighbours()
        seen: set[Path] = set()
        components: list[list[Path]] = []
        for start in sorted(self.notes):
            if start in seen:
                continue
            seen.add(start)
            stack = [start]
            component = []
            while stack:
                node = stack.pop()
                component.append(node)
                unseen = neighbours[node] - seen
                seen |= unseen
                stack.extend(unseen)
            components.append(sorted(component))
        return sorted(components, key=len, reverse=True)

    def hubs(self, limit: int = TOP_RANKED) -> list[tuple[str, int]]:
        """Best-connected notes by distinct neighbours. Transcripts never rank."""
        neighbours = self._neighbours()
        ranked = [
            (note.title, len(neighbours[path]))
            for path, note in self.notes.items()
            if neighbours[path] and note.meta.get("type") != "transcript"
        ]
        return sorted(ranked, key=lambda item: (-item[1], item[0]))[:limit]

    def bridges(self, limit: int = TOP_RANKED) -> list[tuple[str, int]]:
        """Notes whose removal splits a component, by notes cut off from the largest remainder."""
        pieces = _pieces_after_removal(self._neighbours())
        ranked = [
            (self.notes[path].title, sum(parts) - max(parts))
            for path, parts in pieces.items()
            if len(parts) > 1
        ]
        return sorted(ranked, key=lambda item: (-item[1], item[0]))[:limit]


def build_graph(vault: Vault) -> LinkGraph:
    """Build the graph of knowledge notes.

    `90 System` stays out: the generated Index links nearly every note, so counting it would
    hide every orphan and merge every component. Nodes are keyed by path, so a duplicate title
    (a lint error) cannot merge two notes.
    """
    notes = {
        note.path: note for note in vault.notes if not note.path.is_relative_to(vault.paths.system)
    }
    outbound: dict[Path, set[Path]] = {path: set() for path in notes}
    inbound: dict[Path, set[Path]] = {path: set() for path in notes}
    for path, note in notes.items():
        for link in note_links(note):
            target = vault.resolve(link.target)
            if target in notes and target != path:
                outbound[path].add(target)
                inbound[target].add(path)
    return LinkGraph(notes, vault.paths.vault / HOME_NOTE, outbound, inbound)


def summarize(graph: LinkGraph) -> dict:
    return {
        "nodes": len(graph.notes),
        "edges": sum(len(targets) for targets in graph.outbound.values()),
        "orphans": [path.stem for path in graph.orphans()],
        "components": [len(component) for component in graph.components()],
        "hubs": [{"title": title, "links": links} for title, links in graph.hubs()],
        "bridges": [{"title": title, "cuts_off": cut} for title, cut in graph.bridges()],
    }


def write_report(paths: Paths | None = None) -> dict:
    """Write data/manifests/graph.json and return the summary."""
    paths = paths or get_paths()
    vault = load_vault(paths)
    graph = build_graph(vault)
    unreadable = [vault.relative(path) for path in vault.unreadable]
    summary = {**summarize(graph), "unreadable": unreadable}
    manifest = {
        "summary": summary,
        "nodes": [
            {
                "path": vault.relative(path),
                "title": graph.notes[path].title,
                "type": graph.notes[path].meta.get("type"),
            }
            for path in sorted(graph.notes)
        ],
        "edges": [
            {"source": vault.relative(source), "target": vault.relative(target)}
            for source in sorted(graph.notes)
            for target in sorted(graph.outbound[source])
        ],
        "components": [
            [vault.relative(path) for path in component] for component in graph.components()
        ],
    }
    atomic_write_json(paths.manifests / "graph.json", manifest)
    return summary
