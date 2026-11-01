"""Vault lint: frontmatter, wikilinks, anchors, titles, aliases and provenance."""

from __future__ import annotations

import json
import os
import re
from collections import defaultdict
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from datetime import date, datetime
from fnmatch import fnmatch
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from kb.config import Paths, get_paths
from kb.graph import (
    Vault,
    body_links,
    build_graph,
    headings,
    load_vault,
    note_links,
    string_list,
    strip_code,
)
from kb.notes import WIKILINK, Note, WikiLink
from kb.textutil import normalize_for_match, safe_title

STALE_AFTER_DAYS = 180
SEED_LINK_LIMIT = 5
PROVEN_STATUSES = ("solid", "verified")
NO_PROVENANCE_TYPES = ("moc", "system", "transcript")
SOURCE_TYPES = ("paper", "report", "book", "dataset", "episode", "transcript")

_BLOCK_ID = re.compile(r"(?:^|\s)\^([A-Za-z0-9-]+)[ \t]*$", re.M)
_SELF_ANCHOR = re.compile(r"\[\[#([^\]\[|]+)")
_EXTERNAL_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(https?://")


@dataclass(frozen=True, order=True)
class Issue:
    level: str
    path: str
    rule: str
    message: str


@dataclass
class LintResult:
    notes: int
    issues: list[Issue]

    @property
    def errors(self) -> list[Issue]:
        return [issue for issue in self.issues if issue.level == "error"]

    @property
    def warnings(self) -> list[Issue]:
        return [issue for issue in self.issues if issue.level == "warning"]


def frontmatter_validator(paths: Paths) -> Draft202012Validator:
    """Build the validator. The schema's `$ref`s are relative, so register all of schemas/."""
    schemas = {
        path.name: json.loads(path.read_text(encoding="utf-8"))
        for path in paths.schemas.glob("*.schema.json")
    }
    registry = Registry().with_resources(
        (name, Resource.from_contents(schema)) for name, schema in schemas.items()
    )
    return Draft202012Validator(schemas["frontmatter.schema.json"], registry=registry)


def _with_iso_dates(value: object) -> object:
    """YAML parses dates into objects, but the schema validates them as ISO strings."""
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: _with_iso_dates(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_with_iso_dates(item) for item in value]
    return value


def _as_date(value: object) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


class _Checker:
    """The per-note error rules, sharing lookups across the whole vault."""

    def __init__(self, vault: Vault, validator: Draft202012Validator) -> None:
        self.vault = vault
        self.validator = validator
        self.notes = {note.path: note for note in vault.notes}
        self.by_stem: dict[str, list[Path]] = defaultdict(list)
        for note in vault.notes:
            self.by_stem[note.path.stem.casefold()].append(note.path)
        # Apart, because most anchors are blocks in transcripts, where headings cost the most.
        self._block_ids: dict[Path, set[str]] = {}
        self._headings: dict[Path, set[str]] = {}

    def errors(self, note: Note) -> Iterator[tuple[str, str]]:
        yield from self._duplicate_title(note)
        parse_error = self.vault.errors.get(note.path)
        if parse_error:
            yield "frontmatter", f"unparseable: {parse_error}"
            return
        yield from self._frontmatter(note)
        yield from self._links(note)
        yield from self._aliases(note)
        yield from self._title(note)
        yield from self._provenance(note)

    def _duplicate_title(self, note: Note) -> Iterator[tuple[str, str]]:
        for other in self.by_stem[note.path.stem.casefold()]:
            if other != note.path:
                yield "duplicate-title", f"same title as {self.vault.relative(other)}"

    def _frontmatter(self, note: Note) -> Iterator[tuple[str, str]]:
        data = _with_iso_dates(note.meta)
        for error in sorted(self.validator.iter_errors(data), key=lambda e: str(e.path)):
            # The schema's per-type rules also fire when `type` is absent, which is just noise.
            if "type" not in data and error.schema_path[0] == "allOf":
                continue
            field = "/".join(str(part) for part in error.path)
            yield "frontmatter", f"{field}: {error.message}" if field else error.message

    def _links(self, note: Note) -> Iterator[tuple[str, str]]:
        for link in note_links(note):
            target = self.vault.resolve(link.target)
            if target is None:
                yield "broken-link", f"[[{link.target}]]"
            elif link.anchor and not self._has_anchor(target, link.anchor):
                yield "broken-anchor", f"[[{link.target}#{link.anchor}]]"
        for anchor in _SELF_ANCHOR.findall(strip_code(note.body)):
            anchor = anchor.rstrip("\\")
            if not self._has_anchor(note.path, anchor):
                yield "broken-anchor", f"[[#{anchor}]]"

    def _has_anchor(self, path: Path, anchor: str) -> bool:
        note = self.notes.get(path)
        if note is None:  # An attachment, such as [[report.pdf#page=3]], or an unreadable note.
            return True
        if anchor.startswith("^"):
            if path not in self._block_ids:
                found = _BLOCK_ID.findall(strip_code(note.body))
                self._block_ids[path] = {block.casefold() for block in found}
            return anchor[1:].casefold() in self._block_ids[path]
        if path not in self._headings:
            self._headings[path] = {normalize_for_match(text) for text in headings(note.body)}
        return all(
            normalize_for_match(part) in self._headings[path] for part in anchor.split("#") if part
        )

    def _aliases(self, note: Note) -> Iterator[tuple[str, str]]:
        for alias in string_list(note.meta.get("aliases")):
            for other in self.by_stem.get(alias.casefold(), []):
                if other != note.path:
                    yield "alias-collision", f"alias {alias!r} is the title of {other.stem}"

    def _title(self, note: Note) -> Iterator[tuple[str, str]]:
        title = note.meta.get("title")
        if isinstance(title, str) and safe_title(title) != safe_title(note.path.stem):
            yield "title-mismatch", f"title {title!r} does not match the file name"

    def _provenance(self, note: Note) -> Iterator[tuple[str, str]]:
        status = note.meta.get("status")
        if status not in PROVEN_STATUSES or note.meta.get("type") in NO_PROVENANCE_TYPES:
            return
        if not note.meta.get("sources") and not self._has_citation(note):
            yield "provenance", f"{status} note has no sources and no citation"

    def _has_citation(self, note: Note) -> bool:
        """A citation links a source note or, for external facts, the primary document."""
        if _EXTERNAL_LINK.search(strip_code(note.body)):
            return True
        return any(map(self._cites, body_links(note)))

    def _cites(self, link: WikiLink) -> bool:
        target = self.notes.get(self.vault.resolve(link.target))
        return target is not None and target.meta.get("type") in SOURCE_TYPES


def _warnings(vault: Vault, stale: bool, today: date) -> Iterator[tuple[str, Path, str]]:
    graph = build_graph(vault)
    for path in graph.orphans():
        yield "orphan", path, "no inbound links"
    for path, note in graph.notes.items():
        linkers = len(graph.inbound[path])
        if note.meta.get("status") == "seed" and linkers >= SEED_LINK_LIMIT:
            yield "seed-hub", path, f"seed linked from {linkers} notes"
    if stale:
        for note in vault.notes:
            as_of = _as_date(note.meta.get("as_of"))
            if as_of and (today - as_of).days > STALE_AFTER_DAYS:
                yield "stale", note.path, f"as_of {as_of.isoformat()}"


def _vault_relative_readings(value: str, paths: Paths) -> Iterator[str]:
    """Read a `--path` value as vault-relative, then as a path from the repo and working folder."""
    yield os.path.normpath(value)
    for base in (paths.root, Path.cwd()):
        path = Path(os.path.realpath(base / value))
        if path.is_relative_to(paths.vault):
            yield path.relative_to(paths.vault).as_posix()


def _select(vault: Vault, value: str, known: set[str]) -> set[str]:
    """Find the notes a `--path` value names.

    Agents pass whichever form they have: a glob, a file or folder path in any of its
    spellings, a file name, a title or a wikilink.
    """
    link = WIKILINK.fullmatch(value)
    selected: set[str] = set()
    for name in _vault_relative_readings(link[1].strip() if link else value, vault.paths):
        target = vault.resolve(name)
        if target:
            selected.add(vault.relative(target))
        folder = "" if name == "." else f"{name.casefold()}/"
        selected.update(
            relative
            for relative in known
            if fnmatch(relative, name) or relative.casefold().startswith(folder)
        )
    return selected & known


def run_lint(
    paths: Paths | None = None,
    *,
    stale: bool = False,
    globs: Sequence[str] = (),
    today: date | None = None,
) -> LintResult:
    """Lint the vault, reporting on the notes that `globs` select, or all of them.

    Every rule still sees the whole vault, so links out of the scope resolve normally. A value
    that selects nothing is an error: a silent pass would read as a clean note.
    """
    paths = paths or get_paths()
    vault = load_vault(paths)
    checker = _Checker(vault, frontmatter_validator(paths))

    issues: set[Issue] = set()
    for note in vault.notes:
        for rule, message in checker.errors(note):
            issues.add(Issue("error", vault.relative(note.path), rule, message))
    for path, reason in vault.unreadable.items():
        issues.add(Issue("error", vault.relative(path), "unreadable", reason))
    for rule, path, message in _warnings(vault, stale, today or date.today()):
        issues.add(Issue("warning", vault.relative(path), rule, message))

    known = {vault.relative(path) for path in (*checker.notes, *vault.unreadable)}
    selections = {value: _select(vault, value, known) for value in globs}
    scope = set().union(*selections.values()) if globs else known
    misses = {
        Issue("error", value, "no-match", "matches no note")
        for value, selected in selections.items()
        if not selected
    }
    return LintResult(
        notes=len(scope),
        issues=sorted(misses | {issue for issue in issues if issue.path in scope}),
    )
