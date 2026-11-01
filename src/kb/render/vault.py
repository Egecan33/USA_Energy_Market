"""Run the renderers over the whole library."""

from __future__ import annotations

from collections.abc import Callable, Collection
from dataclasses import dataclass, field
from datetime import date
from functools import partial

from kb.config import Paths
from kb.render.documents import book_note, dataset_note, document_note
from kb.render.library import Library
from kb.render.markup import inline
from kb.render.podcasts import episode_note, show_note, transcript_note
from kb.render.writer import GeneratedNote, write_generated

# Transcripts and episodes come before shows, which list the episode notes that exist.
PODCAST_KINDS = ("transcripts", "episodes", "shows")
KINDS = (*PODCAST_KINDS, "papers", "reports", "books", "datasets")

Job = tuple[str, Callable[[], GeneratedNote]]


class UnknownShow(ValueError):
    """A show was asked for that the registry does not list. The message names it."""


@dataclass
class RenderResult:
    written: int = 0
    unchanged: int = 0
    errors: list[str] = field(default_factory=list)


def _jobs(library: Library, kind: str, show_ids: Collection[str] | None) -> list[Job]:
    """List one kind's notes as (label, builder) pairs, so a bad item fails on its own."""
    episodes = [item for item in library.episodes if not show_ids or item.show_id in show_ids]
    if kind == "transcripts":
        with_text = filter(library.has_transcript, episodes)
        return [(item.id, partial(transcript_note, library, item)) for item in with_text]
    if kind == "episodes":
        return [(item.id, partial(episode_note, library, item)) for item in episodes]
    if kind == "shows":
        shows = sorted(library.shows.values(), key=lambda item: item.id)
        chosen = [item for item in shows if not show_ids or item.id in show_ids]
        return [(item.id, partial(show_note, library, item)) for item in chosen]
    if kind == "books":
        return [(item.id, partial(book_note, library, item)) for item in library.books]
    if kind == "datasets":
        return [(item.id, partial(dataset_note, library, item)) for item in library.datasets]
    documents = [item for item in library.documents if f"{item.kind}s" == kind]
    return [(item.id, partial(document_note, library, item)) for item in documents]


def render_vault(
    paths: Paths,
    kinds: Collection[str] = KINDS,
    show_ids: Collection[str] | None = None,
    today: date | None = None,
) -> RenderResult:
    """Render notes. Rerunning resumes, because unchanged notes are skipped.

    Raises UnknownShow, before any note is written, if the registry does not list `show_ids`.
    """
    stamp = (today or date.today()).isoformat()
    library = Library(paths)
    unknown = library.unknown_shows(show_ids or ())
    if unknown:
        raise UnknownShow(", ".join(unknown))
    result = RenderResult(errors=list(library.errors))
    for kind in KINDS:
        if kind not in kinds:
            continue
        for label, build in _jobs(library, kind, show_ids):
            try:
                changed = write_generated(build(), stamp, library.alias_index)
            except Exception as error:  # Extractions are hand-made JSON and can fail in any way.
                result.errors.append(f"{label}: {inline(repr(error))}")
                continue
            if changed:
                result.written += 1
            else:
                result.unchanged += 1
    return result
