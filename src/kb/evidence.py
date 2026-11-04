"""Gather mined evidence across all sources, with citations ready to paste.

Synthesis agents query this constantly, so it reads extractions as they are and skips what
it cannot use. `kb mined validate` is the gate that reports bad extractions.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date

from kb.citations import cite
from kb.config import Paths, get_paths
from kb.mined import DOCUMENT, EPISODE, Extraction, Library, TranscriptView, iter_extractions
from kb.models import Episode, Show
from kb.registry import PaperEntry, ReportEntry, Taxonomy
from kb.render.library import TITLES_FILE
from kb.selection import RelevanceTerm
from kb.textutil import normalize_for_match, safe_title
from kb.titles import TitleRegistry, episode_title, transcript_title

DEFAULT_LIMIT = 50

Record = Episode | PaperEntry | ReportEntry

ITEM_FIELDS = {
    EPISODE: (
        ("claim", "claims"),
        ("number", "numbers"),
        ("prediction", "predictions"),
        ("model", "mental_models"),
    ),
    DOCUMENT: (("finding", "findings"), ("model", "mental_models")),
}
SEARCHED_KEYS = {
    "claim": ("text", "quote", "concepts"),
    "number": ("metric", "value", "region"),
    "prediction": ("text", "quote"),
    "model": ("name", "explanation"),
    "finding": ("text", "quote", "concepts"),
}


@dataclass(frozen=True)
class EvidenceItem:
    kind: str
    source_id: str
    source_title: str
    date: str | None
    speaker: str | None
    text: str
    quote: str | None
    concepts: list[str]
    at: str | None
    page: int | None
    citation: str | None


@dataclass(frozen=True)
class _Hit:
    kind: str
    item: dict
    source_id: str
    record: Record | None


def _string(value: object) -> str | None:
    return value if isinstance(value, str) else None


def _strings(item: dict, keys: tuple[str, ...]) -> Iterator[str]:
    for key in keys:
        value = item.get(key)
        for entry in value if isinstance(value, list) else [value]:
            if isinstance(entry, str):
                yield entry


def _items(data: dict, field_name: str) -> list[dict]:
    value = data.get(field_name)
    return [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []


def _lookup_key(name: str) -> str:
    return normalize_for_match(name).removesuffix("s")


def _matcher(term: str, taxonomy: Taxonomy) -> RelevanceTerm:
    """Cover the term and the taxonomy's other names for it, except any too ambiguous to link."""
    wanted = _lookup_key(term)
    forms: list[str] = []
    for entry in [*taxonomy.concepts, *taxonomy.entities]:
        names = [entry.name, *entry.aliases]
        if wanted in {_lookup_key(name) for name in names}:
            ambiguous = {_lookup_key(name) for name in entry.no_autolink}
            forms += [name for name in names if _lookup_key(name) not in ambiguous]
    # An acronym matches verbatim, so PPA needs a form of its own to find PPAs.
    plurals = [f"{form}s" for form in (term, *forms) if form.isupper()]
    return RelevanceTerm(term=term, weight=0.0, aliases=[*forms, *plurals])


def _record(extraction: Extraction, library: Library) -> Record | None:
    sources = library.episodes if extraction.kind == EPISODE else library.documents
    return sources.get(extraction.id)


def _latest_date(record: Record | None) -> date | None:
    """Return the last day a source could date from. Only the year of a document is known."""
    if isinstance(record, Episode):
        return record.date
    return date(record.year, 12, 31) if record and record.year else None


def _date_label(record: Record | None) -> str | None:
    if isinstance(record, Episode):
        return record.date.isoformat()
    return str(record.year) if record and record.year else None


def _in_pillar(data: dict, pillar: str) -> bool:
    pillars = data.get("pillars")
    return isinstance(pillars, list) and pillar in pillars


def _find_hits(
    matcher: RelevanceTerm,
    kind: str | None,
    pillar: str | None,
    since: date | None,
    library: Library,
) -> list[_Hit]:
    hits: list[_Hit] = []
    for extraction in iter_extractions(library.paths):
        record = _record(extraction, library)
        latest = _latest_date(record)
        if since and (latest is None or latest < since):
            continue
        if pillar and not _in_pillar(extraction.data, pillar):
            continue
        for item_kind, field_name in ITEM_FIELDS[extraction.kind]:
            if kind and item_kind != kind:
                continue
            keys = SEARCHED_KEYS[item_kind]
            hits += [
                _Hit(item_kind, item, extraction.id, record)
                for item in _items(extraction.data, field_name)
                if any(matcher.found_in(text, text.casefold()) for text in _strings(item, keys))
            ]
    return hits


def _search(
    term: str, kind: str | None, pillar: str | None, since: date | None, library: Library
) -> list[_Hit]:
    """Find a term. Capitals cannot tell RESIDUAL from MISO, so try acronym first, then word."""
    for spelling in (term, term.lower()) if term.isupper() else (term,):
        matcher = _matcher(spelling, library.taxonomy)
        if hits := _find_hits(matcher, kind, pillar, since, library):
            return hits
    return []


def _number_text(item: dict) -> str:
    amount = " ".join(_strings(item, ("value", "unit")))
    context = list(_strings(item, ("region",)))
    if as_of := _string(item.get("as_of")):
        context.append(f"as of {as_of}")
    detail = f" ({', '.join(context)})" if context else ""
    return f"{_string(item.get('metric')) or ''}: {amount}{detail}"


def _item_text(kind: str, item: dict) -> str:
    if kind == "number":
        return _number_text(item)
    if kind == "model":
        return ": ".join(_strings(item, ("name", "explanation")))
    return _string(item.get("text")) or ""


class _Citations:
    """Links to the notes `kb render` writes, reading each transcript at most once."""

    def __init__(self, library: Library) -> None:
        self._library = library
        self._titles = TitleRegistry(library.paths.catalog / TITLES_FILE)
        self._views: dict[str, TranscriptView | None] = {}

    def episode(self, episode: Episode, at: object) -> str | None:
        show = self._library.shows.get(episode.show_id)
        # Render writes no note for a show outside the registry, so a link would be broken.
        if show is None:
            return None
        if episode.id not in self._views:
            self._views[episode.id] = self._library.load_view(episode)
        view = self._views[episode.id]
        block = view.citable_block(at) if view else None
        if block is None:
            return None
        note = self._transcript_note(episode, show)
        return cite(note, block, safe_title(show.name), timed=not view.placeholder_timing)

    def _transcript_note(self, episode: Episode, show: Show) -> str:
        """Prefer render's title, which allows for collisions, over deriving it again."""
        if registered := self._titles.get(f"transcript:{episode.id}"):
            return registered
        note = self._titles.get(episode.id)
        return transcript_title(note or episode_title(show.name, episode.date, episode.title))

    def document(self, entry: PaperEntry | ReportEntry, page: int | None) -> str:
        """Link the note. Documents have no block IDs, so the label carries the page."""
        if isinstance(entry, ReportEntry):
            author = entry.publisher
        else:
            author = entry.authors[0].split()[-1] if entry.authors else None
        parts = (author, entry.year, f"p. {page}" if page is not None else None)
        label = " ".join(str(part) for part in parts if part)
        note = self._titles.get(entry.id) or safe_title(entry.title)
        return f"[[{note}|{safe_title(label)}]]" if label else f"[[{note}]]"


def _to_evidence(hit: _Hit, citations: _Citations) -> EvidenceItem:
    item, record = hit.item, hit.record
    page = item.get("page") if isinstance(item.get("page"), int) else None
    if isinstance(record, Episode):
        citation = citations.episode(record, item.get("at"))
    else:
        citation = citations.document(record, page) if record else None
    return EvidenceItem(
        kind=hit.kind,
        source_id=hit.source_id,
        source_title=record.title if record else hit.source_id,
        date=_date_label(record),
        speaker=_string(item.get("speaker")),
        text=_item_text(hit.kind, item),
        quote=_string(item.get("quote")),
        concepts=list(_strings(item, ("concepts",))),
        at=_string(item.get("at")),
        page=page,
        citation=citation,
    )


def query_evidence(
    term: str,
    kind: str | None = None,
    pillar: str | None = None,
    since: date | None = None,
    limit: int = DEFAULT_LIMIT,
    paths: Paths | None = None,
) -> tuple[list[EvidenceItem], int]:
    """Return matching items, newest first, up to `limit`, and how many matched in all."""
    if not normalize_for_match(term):
        raise ValueError("the search term has no words")
    library = Library(paths or get_paths())
    hits = _search(term.strip(), kind, pillar, since, library)
    hits.sort(key=lambda hit: _latest_date(hit.record) or date.min, reverse=True)
    # Citations read transcripts, so build them only for the items that will be shown.
    citations = _Citations(library)
    return [_to_evidence(hit, citations) for hit in hits[:limit]], len(hits)
