"""Link taxonomy terms in vault notes.

Protected text is blanked out first, so matching only ever sees prose, and offsets into the
blanked copy still hold for the original. The first mention of a term in each H2 section gets
the link, and a link already there counts as that mention, so a second pass adds nothing.
"""

from __future__ import annotations

import re
from bisect import bisect_right
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from kb.config import Paths
from kb.io import atomic_write_text
from kb.notes import WIKILINK, iter_notes
from kb.registry import Concept, Entity, Taxonomy
from kb.textutil import normalize_for_match, safe_title

SHORT_ALIAS_LENGTH = 5

_WORD = re.compile(r"\w+")
_NOT_NEWLINE = re.compile(r"[^\n]")
_BLANK = "\0"
_UNLINKABLE = re.compile(r"[\[\]|\n]")

_FRONTMATTER = re.compile(r"\A---[ \t]*\n.*?^---[ \t]*$", re.DOTALL | re.MULTILINE)
_QUOTE = r"(?:>[ \t]*)*"
_LIST_MARKER = r"(?:(?:[-*+]|\d+[.)])[ \t]+)?"
_WRAP = rf"\n(?![ \t]*{_QUOTE}$)"  # a line break inside a paragraph
_LABEL_CHAR = rf"(?:[^\[\]\n]|{_WRAP})"
_LINK_LABEL = rf"\[(?:{_LABEL_CHAR}|\[{_LABEL_CHAR}*\])*\]"
# CommonMark lets a destination hold balanced parentheses. Keeping brackets out of the inner
# levels stops a run of unclosed links from rescanning the rest of the paragraph each time.
_DESTINATION_CHAR = rf"(?:\\[^\n]|[^()\\\n]|{_WRAP})"
_INNER_CHAR = rf"(?:\\[^\n]|[^()\[\]\\\n]|{_WRAP})"
_DESTINATION = rf"\((?:{_DESTINATION_CHAR}|\((?:{_INNER_CHAR}|\({_INNER_CHAR}*\))*\))*\)"
_PROTECTED = re.compile(
    "|".join(
        (
            # A fence opens at a line start, and an unclosed one runs to the end of the note.
            rf"^[ \t]*{_QUOTE}{_LIST_MARKER}(?P<fence>`{{3,}}(?=[^`\n]*$)|~{{3,}}).*?"
            rf"(?:^[ \t]*{_QUOTE}(?P=fence)[`~]*[ \t]*$|\Z)",
            r"<!--.*?(?:-->|\Z)",
            # Inline code may wrap lines, but never crosses a paragraph break.
            r"(?<!`)(?P<ticks>`+)(?!`)(?:(?!\n[ \t]*\n).)+?(?<!`)(?P=ticks)(?!`)",
            rf"(?P<wikilink>{WIKILINK.pattern})",
            r"!?\[\[[^\[\]\n]*\]\]",  # a link with no target, such as [[#Heading]]
            rf"!?{_LINK_LABEL}(?:{_DESTINATION}|\[[^\[\]\n]*\])",  # Markdown link
            r"^ {0,3}\[(?!\^)[^\]\n]+\]:[^\n]*$",  # link reference definition
            r"\[\^[^\[\]\n]+\]",  # footnote marker
            r"<(?P<element>(?i:a|code|pre))\b[^>]*>.*?</(?P=element)>",  # HTML link or code
            r"<[/a-zA-Z][^<>\n]*>",  # HTML tag or <autolink>
            # These two start only where a run of their characters starts. Trying every position
            # would take quadratic time on a long dotted line, and feed text can hold one.
            r"(?<![a-zA-Z0-9+.-])[a-zA-Z0-9+.-]+://\S+|\bwww\.\S+",  # URL
            # A bare domain.
            r"(?<![\w-])(?<![\w-]\.)[\w-]+(?:\.[\w-]+)*\.(?i:com|org|net|gov|edu|io)\b\S*",
            # Not after `]`, which a link added here would put in front of the `#`.
            r"(?<![\w#&/\]])#[\w/-]+",  # tag
            r"(?<!\S)\^[\w-]+(?=[ \t]*$)",  # block ID
        )
    ),
    re.DOTALL | re.MULTILINE,
)
_ATX_HEADING = re.compile(rf"[ \t]*{_QUOTE}{_LIST_MARKER}#{{1,6}}(?:[ \t]|$)")
_ATX_H2 = re.compile(r" {0,3}##(?:[ \t]|$)")
_SETEXT_RULE = re.compile(r" {0,3}(?:=+|(?P<h2>-+))[ \t]*$")
_TABLE_RULE = re.compile(
    rf"[ \t]*{_QUOTE}\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$"
)
_BLANK_LINE = re.compile(rf"[ \t]*{_QUOTE}$")


@dataclass(frozen=True)
class _Term:
    """One linkable spelling. Short forms match exactly, long ones ignore case."""

    form: str  # as written when exact, casefolded otherwise
    title: str
    lead: int  # characters before the form's first word, which keys the index
    exact: bool


AliasIndex = dict[str, list[_Term]]


def _entries(taxonomy: Taxonomy) -> list[Concept | Entity]:
    return [*taxonomy.concepts, *taxonomy.entities]


def _autolinkable(term: str) -> bool:
    """A term must be findable by its words and able to sit inside a link label."""
    return bool(_WORD.search(term)) and not _UNLINKABLE.search(term)


def build_alias_index(taxonomy: Taxonomy) -> AliasIndex:
    """Index every autolinkable name and alias by its first word."""
    forms: dict[tuple[bool, str], str] = {}

    def add(term: str, title: str) -> None:
        exact = len(term) <= SHORT_ALIAS_LENGTH
        forms.setdefault((exact, term if exact else term.casefold()), title)

    def allowed(entry: Concept | Entity, terms: list[str]) -> list[str]:
        blocked = {
            form.casefold() for term in entry.no_autolink for form in (term, safe_title(term))
        }
        return [t for t in terms if t.casefold() not in blocked and _autolinkable(t)]

    # Names go first, so that a name always outranks another entry's alias.
    for entry in _entries(taxonomy):
        title = safe_title(entry.name)
        for term in allowed(entry, [entry.name, title]):
            add(term, title)
    for entry in _entries(taxonomy):
        for term in allowed(entry, entry.aliases):
            add(term, safe_title(entry.name))

    index: AliasIndex = defaultdict(list)
    for (exact, form), title in forms.items():
        first_word = _WORD.search(form)
        index[first_word[0].casefold()].append(_Term(form, title, first_word.start(), exact))
    return dict(index)


def canonical_titles(taxonomy: Taxonomy) -> dict[str, str]:
    """Map each name, title and alias to its note title, keyed by normalize_for_match.

    `kb mined validate` compares names that way, so any name it accepts resolves here. Unlike
    the alias index this keeps no_autolink terms: they stay out of prose, but a mined name
    that uses one still means that note.
    """
    titles: dict[str, str] = {}
    for entry in _entries(taxonomy):
        title = safe_title(entry.name)
        titles.setdefault(normalize_for_match(entry.name), title)
        titles.setdefault(normalize_for_match(title), title)
    for entry in _entries(taxonomy):
        for alias in entry.aliases:
            titles.setdefault(normalize_for_match(alias), safe_title(entry.name))
    titles.pop("", None)  # a term of pure punctuation normalizes to nothing
    return titles


def _blank(text: str) -> str:
    return _NOT_NEWLINE.sub(_BLANK, text)


def _mask_inline(text: str) -> tuple[str, list[tuple[int, str]]]:
    """Blank frontmatter and protected spans. Also return each existing wikilink's target."""
    frontmatter = _FRONTMATTER.match(text)
    last = frontmatter.end() if frontmatter else 0
    pieces = [_blank(text[:last])]
    links: list[tuple[int, str]] = []
    for match in _PROTECTED.finditer(text, last):
        pieces += [text[last : match.start()], _blank(match[0])]
        last = match.end()
        if match["wikilink"]:
            # A link in a table escapes its pipe, which leaves a backslash on the target.
            target = WIKILINK.match(match["wikilink"])[1].rstrip("\\").strip()
            links.append((match.start(), target.casefold()))
    pieces.append(text[last:])
    return "".join(pieces), links


@dataclass
class _Layout:
    masked: str
    sections: list[int]  # offsets where H2 sections start
    tables: list[tuple[int, int]]  # offsets of each table
    links: list[tuple[int, str]]

    def section_of(self, offset: int) -> int:
        return bisect_right(self.sections, offset)

    def in_table(self, offset: int) -> bool:
        return any(start <= offset < end for start, end in self.tables)


def _scan(text: str) -> _Layout:
    """Find headings, H2 sections and tables, line by line, in the masked text."""
    masked, links = _mask_inline(text)
    sections: list[int] = []
    tables: list[tuple[int, int]] = []
    headings: list[tuple[int, int]] = []
    paragraph: int | None = None  # where the run of text above the current line starts
    previous = 0  # the previous line's offset
    table: int | None = None
    offset = 0

    def close_table() -> None:
        nonlocal table
        if table is not None:
            tables.append((table, offset))
            table = None

    for line in masked.split("\n"):
        end = offset + len(line)
        setext = _SETEXT_RULE.match(line) if paragraph is not None else None
        if _BLANK_LINE.match(line):
            close_table()
            paragraph = None
        elif _ATX_HEADING.match(line):
            close_table()
            paragraph = None
            headings.append((offset, end))
            if _ATX_H2.match(line):
                sections.append(offset)
        elif table is not None:
            pass  # GFM keeps a row going until a blank line or a new block
        elif paragraph is not None and "|" in line and _TABLE_RULE.match(line):
            table = previous
        elif setext:
            headings.append((paragraph, end))
            if setext["h2"]:
                sections.append(paragraph)
            paragraph = None
        elif paragraph is None:
            paragraph = offset
        previous = offset
        offset = end + 1
    close_table()

    pieces = []
    last = 0
    for start, end in headings:
        pieces += [masked[last:start], _blank(masked[start:end])]
        last = end
    pieces.append(masked[last:])
    return _Layout("".join(pieces), sections, tables, links)


def _is_word_char(char: str) -> bool:
    return char.isalnum() or char == "_"


def _find_matches(masked: str, index: AliasIndex) -> list[tuple[int, int, str]]:
    """Find non-overlapping term occurrences, in text order. The longest wins an overlap.

    Every candidate competes, not only the longest at each position. Otherwise a shorter
    term beaten by a loser of the overlap would only surface on a second pass.
    """
    candidates: list[tuple[int, int, str]] = []
    for word in _WORD.finditer(masked):
        for term in index.get(word[0].casefold(), ()):
            start = word.start() - term.lead
            end = start + len(term.form)
            window = masked[max(start, 0) : end]
            if (window if term.exact else window.casefold()) != term.form:
                continue
            if start > 0 and _is_word_char(masked[start - 1]):
                continue
            if end < len(masked) and _is_word_char(masked[end]):
                continue
            candidates.append((start, end, term.title))

    claimed = bytearray(len(masked))
    matches = []
    for start, end, title in sorted(candidates, key=lambda c: (c[0] - c[1], c[0], c[2])):
        if not any(claimed[start:end]):
            claimed[start:end] = b"\1" * (end - start)
            matches.append((start, end, title))
    return sorted(matches)


def _wikilink(title: str, matched: str, in_table: bool) -> str:
    if matched == title:
        return f"[[{title}]]"
    pipe = "\\|" if in_table else "|"
    return f"[[{title}{pipe}{matched}]]"


def autolink_text(text: str, index: AliasIndex, self_title: str) -> tuple[str, int]:
    """Link the first mention of each term per H2 section. Return the text and links added."""
    if not index:
        return text, 0
    layout = _scan(text)
    own_title = self_title.casefold()
    linked = {(layout.section_of(offset), target) for offset, target in layout.links}

    pieces: list[str] = []
    last = 0
    added = 0
    for start, end, title in _find_matches(layout.masked, index):
        key = (layout.section_of(start), title.casefold())
        if key[1] == own_title or key in linked:
            continue
        linked.add(key)
        pieces += [text[last:start], _wikilink(title, text[start:end], layout.in_table(start))]
        last = end
        added += 1
    pieces.append(text[last:])
    return "".join(pieces), added


def notes_to_link(paths: Paths, globs: list[str] | None = None) -> list[Path]:
    """List the notes to autolink. A glob can narrow them, but never reach a skipped folder."""
    skipped = (paths.lib_transcripts, paths.system)
    notes = [
        note
        for note in iter_notes(paths.vault)
        if not any(note.is_relative_to(folder) for folder in skipped)
    ]
    if not globs:
        return notes
    chosen = {match for glob in globs for match in paths.vault.glob(glob)}
    return [note for note in notes if note in chosen]


def link_note(path: Path, index: AliasIndex, dry_run: bool = False) -> int:
    """Autolink one note in place and return the links added. Unchanged notes are not written."""
    linked, added = autolink_text(path.read_text(encoding="utf-8"), index, path.stem)
    if added and not dry_run:
        atomic_write_text(path, linked)
    return added
