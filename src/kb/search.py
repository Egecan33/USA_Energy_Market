"""Full-text search over the vault, using SQLite FTS5 with porter stemming."""

from __future__ import annotations

import contextlib
import fcntl
import os
import re
import sqlite3
import tempfile
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

from kb.citations import cite
from kb.config import Paths, get_paths
from kb.graph import Vault, load_vault, string_list
from kb.notes import Note, find_wikilinks

# bm25 divides by row length, so a long note needs a large weight for its title to still win.
_WEIGHTS = "100.0, 80.0, 1.0"  # title, aliases, body
_CREATE_TABLE = """
CREATE VIRTUAL TABLE docs USING fts5(
    title, aliases, body,
    type UNINDEXED, pillars UNINDEXED, path UNINDEXED, block UNINDEXED, timing UNINDEXED,
    tokenize = 'porter unicode61'
)
"""
_INSERT = "INSERT INTO docs VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
_HITS = f"""
SELECT -bm25(docs, {_WEIGHTS}) AS score, type, path, block, timing,
       snippet(docs, 2, '**', '**', '...', 32)
FROM docs
"""
_COUNT_UNFILED = "SELECT count(*) FROM docs{} AND pillars = '' AND type != 'system'"
_PILLAR_FILTER = " AND instr(' ' || pillars || ' ', ' ' || ? || ' ') > 0"

_PARAGRAPH_END = re.compile(r"(?:^|\s)\^(t\d{6}|p\d{4,})\s*$")
_TIMESTAMP = re.compile(r"^\*\*\[[\d:]+\]\*\*\s*")
_WORD = re.compile(r"\w+")


class IndexMissing(Exception):
    """The search index has not been built."""


@dataclass
class IndexReport:
    notes: int = 0
    rows: int = 0
    skipped: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Hit:
    score: float
    type: str
    title: str
    path: str
    block: str | None
    snippet: str
    timed: bool = True

    @property
    def link(self) -> str:
        if not self.block:
            return f"[[{self.title}]]"
        return cite(self.title, self.block, timed=self.timed)


def _split_paragraphs(body: str) -> tuple[list[tuple[str, str]], str]:
    """Separate a transcript's block-tagged paragraphs from the rest of its text."""
    paragraphs: list[tuple[str, str]] = []
    loose: list[str] = []
    run: list[str] = []
    for line in body.splitlines():
        end = _PARAGRAPH_END.search(line)
        if end:
            text = " ".join([*run, line[: end.start()]])
            paragraphs.append((end[1], _TIMESTAMP.sub("", text).replace("**", "")))
            run = []
        elif line.strip():
            run.append(line)
        else:
            loose += run
            run = []
    return paragraphs, "\n".join(loose + run)


def _rows(note: Note, path: str, pillars: list[str]) -> Iterator[tuple]:
    """One row per note, but per paragraph for transcripts, so a hit lands on the moment.

    Paragraph rows leave the title empty. Otherwise a word in a transcript's title would
    match every one of its paragraphs.
    """
    note_type = str(note.meta.get("type", ""))
    aliases = " | ".join(string_list(note.meta.get("aliases")))
    filed_under = " ".join(pillars)
    if note_type != "transcript":
        yield note.title, aliases, note.body, note_type, filed_under, path, None, ""
        return
    # Placeholder publisher times are not audio positions, so their links say untimed.
    timing = str(note.meta.get("timing") or "")
    paragraphs, rest = _split_paragraphs(note.body)
    yield note.title, aliases, rest, note_type, filed_under, path, None, timing
    for block, text in paragraphs:
        yield "", "", text, note_type, filed_under, path, block, timing


def _pillars(note: Note, vault: Vault, notes: dict[Path, Note]) -> list[str]:
    """A note's pillars. Rendered transcripts have none, so they take their episode's."""
    pillars = string_list(note.meta.get("pillars"))
    if pillars or note.meta.get("type") != "transcript":
        return pillars
    for link in find_wikilinks(str(note.meta.get("episode"))):
        episode = notes.get(vault.resolve(link.target))
        if episode:
            return string_list(episode.meta.get("pillars"))
    return []


def _fill(connection: sqlite3.Connection, vault: Vault) -> IndexReport:
    connection.execute("PRAGMA journal_mode = OFF")  # The file is discarded on failure.
    connection.execute(_CREATE_TABLE)
    notes = {note.path: note for note in vault.notes}
    report = IndexReport()
    report.skipped = [vault.relative(path) for path in sorted(vault.errors | vault.unreadable)]
    for note in vault.notes:
        if note.path in vault.errors:
            continue
        rows = list(_rows(note, vault.relative(note.path), _pillars(note, vault, notes)))
        connection.executemany(_INSERT, rows)
        report.notes += 1
        report.rows += len(rows)
    connection.commit()
    return report


@contextlib.contextmanager
def _rebuild_lock(paths: Paths) -> Iterator[None]:
    """Run one rebuild at a time, so any temp file a rebuild finds is a dead run's leftover.

    The kernel drops the lock when its holder exits, so a killed run cannot leave it stuck.
    """
    with (paths.cache / f".{paths.search_db.name}.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def build_index(paths: Paths | None = None) -> IndexReport:
    """Rebuild the index in a temp database, so a failed run leaves the old index intact.

    A rebuild waits for one already running, then reads the vault as it stands by then.
    """
    paths = paths or get_paths()
    paths.cache.mkdir(parents=True, exist_ok=True)
    with _rebuild_lock(paths):
        for leftover in paths.cache.glob(f".{paths.search_db.name}.*.tmp"):
            leftover.unlink(missing_ok=True)
        handle, temp_name = tempfile.mkstemp(
            dir=paths.cache, prefix=f".{paths.search_db.name}.", suffix=".tmp"
        )
        os.close(handle)
        try:
            with contextlib.closing(sqlite3.connect(temp_name)) as connection:
                report = _fill(connection, load_vault(paths))
            os.replace(temp_name, paths.search_db)
        except BaseException:
            Path(temp_name).unlink(missing_ok=True)
            raise
    return report


def sanitize_query(text: str) -> str:
    """Quote each term as a phrase of plain words, so no FTS5 syntax survives.

    Punctuation inside a term keeps its words adjacent: `day-ahead` searches "day ahead".
    """
    terms = (_WORD.findall(chunk) for chunk in text.split())
    return " ".join(f'"{" ".join(words)}"' for words in terms if words)


def _matching(match: str, type_: str | None) -> tuple[str, list[str | int]]:
    """The WHERE clause and parameters shared by a search and its count."""
    if type_:
        return " WHERE docs MATCH ? AND type = ?", [match, type_]
    return " WHERE docs MATCH ?", [match]


def search(
    text: str,
    *,
    type_: str | None = None,
    pillar: str | None = None,
    limit: int = 10,
    paths: Paths | None = None,
) -> list[Hit]:
    paths = paths or get_paths()
    if not paths.search_db.exists():
        raise IndexMissing
    match = sanitize_query(text)
    if not match:
        return []
    where, parameters = _matching(match, type_)
    sql = _HITS + where
    if pillar:
        sql += _PILLAR_FILTER
        parameters.append(pillar)
    sql += " ORDER BY score DESC LIMIT ?"
    parameters.append(limit)
    with contextlib.closing(sqlite3.connect(paths.search_db)) as connection:
        rows = connection.execute(sql, parameters).fetchall()
    return [
        Hit(
            score=round(score, 3),
            type=note_type,
            title=PurePosixPath(path).stem,
            path=path,
            block=block,
            snippet=" ".join(snippet.split()),
            timed=timing != "placeholder",
        )
        for score, note_type, path, block, timing, snippet in rows
    ]


def count_unfiled(text: str, *, type_: str | None = None, paths: Paths | None = None) -> int:
    """Count the matches a pillar filter has to leave out for having no pillars.

    System notes do not count. They never have pillars, and the Index names nearly every note.
    """
    paths = paths or get_paths()
    if not paths.search_db.exists():
        raise IndexMissing
    match = sanitize_query(text)
    if not match:
        return 0
    where, parameters = _matching(match, type_)
    with contextlib.closing(sqlite3.connect(paths.search_db)) as connection:
        return connection.execute(_COUNT_UNFILED.format(where), parameters).fetchone()[0]
