"""What one render run reads: registries, catalogs, extractions and stable note titles."""

from __future__ import annotations

import json
import unicodedata
from collections import Counter
from collections.abc import Collection
from dataclasses import dataclass
from pathlib import Path

import yaml
from pydantic import BaseModel, ValidationError

from kb.autolink import build_alias_index, canonical_titles
from kb.config import Paths
from kb.io import read_model
from kb.models import Episode, Show, Transcript
from kb.notes import iter_notes
from kb.papers import ResolvedDoc
from kb.registry import PaperEntry, ReportEntry, load_taxonomy
from kb.render.markup import bullets, inline, plain
from kb.textutil import MAX_TITLE_LENGTH, normalize_for_match, safe_title, slugify
from kb.titles import TitleRegistry, episode_title, transcript_title

TITLES_FILE = "titles.json"
SHOWS_FILE = "podcasts.yaml"
_TITLE_LIMIT = MAX_TITLE_LENGTH - 3  # room for the counter a collision adds


@dataclass(frozen=True)
class Document:
    """A paper, report, book or dataset.

    `name` is the spelling its note title comes from. For a paper that is the registry's, not
    OpenAlex's in `fields`, because `kb evidence` links to the note by the registry's title.
    """

    id: str
    kind: str
    fields: dict
    name: str

    @property
    def title_key(self) -> str:
        return self.id if self.kind in ("paper", "report") else f"{self.kind}:{self.id}"


class _Selected(BaseModel):
    """The one field of a selection row that render needs."""

    episode_id: str


def _name_of(entry: object) -> str | None:
    """Return the title or name a registry entry goes by, if it has a usable one."""
    name = (entry.get("title") or entry.get("name")) if isinstance(entry, dict) else None
    return name if isinstance(name, str) and name.strip() else None


def _fault(error: ValidationError) -> str:
    """Name the first problem. The full text of a validation error runs to several lines."""
    first = error.errors(include_url=False, include_input=False)[0]
    field = ".".join(map(str, first["loc"]))
    return f"{field}: {first['msg']}" if field else first["msg"]


class Library:
    """Loads everything up front, then fixes every title before any note is written.

    A bad line or registry entry costs that item alone. Only a broken taxonomy stops the run,
    before anything is written, because every title and link depends on it.
    """

    def __init__(self, paths: Paths) -> None:
        self.paths = paths
        self.errors: list[str] = []
        self._damaged: set[str] = set()  # files that hold a line or entry render could not use
        self.partial: set[str] = set()  # shows and documents that may have lost a row
        self.shows: dict[str, Show] = self._entries(SHOWS_FILE, ("shows",), Show)
        self.taxonomy = load_taxonomy(paths)
        self.alias_index = build_alias_index(self.taxonomy)
        self.names = canonical_titles(self.taxonomy)
        self.catalog = self._load_catalog()
        self.episodes = self._episodes_with_notes()
        self.documents = self._load_documents()
        self.books = self._load_shelf("books.yaml", ("books",), "book")
        # The shards list these under `datasets`, whatever the merged file ends up using.
        self.datasets = self._load_shelf(
            "data_sources.yaml", ("datasets", "data_sources"), "dataset"
        )
        self.titles = self._assign_titles()
        self._source_titles = {
            normalize_for_match(spelling): self.titles.get(document.title_key)
            for document in (*self.documents, *self.books, *self.datasets)
            for spelling in (document.name, document.fields["title"])
        }

    def unknown_shows(self, show_ids: Collection[str]) -> list[str]:
        """Name the IDs the registry does not list.

        A damaged registry may have lost the show, so it names none, and its error is reported.
        """
        return [] if SHOWS_FILE in self._damaged else sorted(set(show_ids) - self.shows.keys())

    def _report(self, label: str, error: Exception | str) -> None:
        self.errors.append(f"{label}: {inline(str(error))}")

    def _flag(self, file_name: str, label: str, error: Exception | str) -> None:
        """Report an unusable line or entry, and note that its file has lost something."""
        self._damaged.add(file_name)
        self._report(label, error)

    def _rows[ModelT: BaseModel](self, path: Path, model: type[ModelT]) -> list[ModelT]:
        """Read a JSONL file. As in kb.selection, a bad line costs that line and not the file."""
        try:
            lines = path.read_bytes().split(b"\n")  # bytes, so a bad encoding is one bad line
        except FileNotFoundError:
            return []
        except OSError as error:
            self._flag(path.name, path.name, error)
            return []
        rows = []
        for number, line in enumerate(lines, start=1):
            if line.strip():
                try:
                    rows.append(model.model_validate_json(line))
                except ValidationError as error:
                    self._flag(path.name, f"{path.name} line {number}", _fault(error))
        return rows

    def _listed(self, file_name: str, keys: tuple[str, ...]) -> list:
        """Read the entries under a registry file's keys. A missing or empty file has none."""
        try:
            raw = yaml.safe_load((self.paths.registry / file_name).read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        except (OSError, ValueError, yaml.YAMLError) as error:
            self._flag(file_name, file_name, error)
            return []
        if raw is None:
            return []
        found = [raw[key] or [] for key in keys if key in raw] if isinstance(raw, dict) else []
        if not found or not all(isinstance(entries, list) for entries in found):
            self._flag(file_name, file_name, f"no {keys[0]} list")
            return []
        return [entry for entries in found for entry in entries]

    def _entries(
        self, file_name: str, keys: tuple[str, ...], model: type[BaseModel] | None = None
    ) -> dict:
        """Read a registry file's entries by ID, as `model` or as raw mappings.

        A bad entry costs that entry. A repeated ID is reported and the first entry stands,
        since one ID can only have one note, and the same one on every run.
        """
        entries: dict = {}
        for entry in self._listed(file_name, keys):
            name = _name_of(entry)
            if name is None:
                label = entry.get("id", file_name) if isinstance(entry, dict) else file_name
                self._flag(file_name, label, "no title")
                continue
            entry_id = str(entry.get("id") or slugify(name, 12))
            if entry_id in entries:
                self._report(entry_id, f"repeated in {file_name}, keeping the first entry")
                continue
            try:
                entries[entry_id] = model.model_validate(entry) if model else entry
            except ValidationError as error:
                self._flag(file_name, entry_id, _fault(error))
        return entries

    def _load_catalog(self) -> list[Episode]:
        episodes: dict[str, Episode] = {}
        for path in sorted(self.paths.catalog_episodes.glob("*.jsonl")):
            episodes |= {episode.id: episode for episode in self._rows(path, Episode)}
            if path.name in self._damaged:
                self.partial.add(path.stem)
        return sorted(episodes.values(), key=lambda episode: (episode.date, episode.id))

    def _episodes_with_notes(self) -> list[Episode]:
        """Selected episodes plus any with a transcript or extraction.

        Feeds run to thousands of episodes, most irrelevant, so selection keeps the stubs in
        check. Until `kb select` has run there is nothing to narrow by, so all get a note.
        """
        selected = None
        if self.paths.selection.exists():
            selected = {row.episode_id for row in self._rows(self.paths.selection, _Selected)}
        wanted = [
            episode
            for episode in self.catalog
            if selected is None
            or episode.id in selected
            or self.has_transcript(episode)
            or self.has_extraction(episode)
        ]
        per_show = Counter(episode.show_id for episode in wanted)
        for show_id in sorted(per_show.keys() - self.shows.keys()):
            skipped = per_show[show_id]
            self._report(show_id, f"show is not in the registry, episodes skipped: {skipped}")
        return [episode for episode in wanted if episode.show_id in self.shows]

    def _load_documents(self) -> list[Document]:
        """Overlay each catalog record on its registry entry.

        The catalog lacks `importance`, `pillars`, `url` and a report's `publisher`, and a
        mined document may have no record at all. While the catalog or a registry is damaged, a
        document with nothing in it may just have lost its line there, so it counts as partial.
        """
        papers = self._entries("papers.yaml", ("papers",), PaperEntry)
        reports = self._entries("reports.yaml", ("reports",), ReportEntry)
        entries = {doc_id: ("paper", entry.model_dump()) for doc_id, entry in papers.items()}
        entries |= {doc_id: ("report", entry.model_dump()) for doc_id, entry in reports.items()}
        rows = self._rows(self.paths.catalog_papers, ResolvedDoc)
        catalog = {row.id: row.model_dump() for row in rows}
        mined = {path.stem for path in self.paths.mined_papers.glob("*.json")}
        row_lost = self.paths.catalog_papers.name in self._damaged
        entry_lost = not self._damaged.isdisjoint({"papers.yaml", "reports.yaml"})

        documents = []
        for doc_id in sorted({*catalog, *mined}):
            kind, fields = entries.get(doc_id, ("paper", {}))
            record = catalog.get(doc_id, {})
            known = {key: value for key, value in record.items() if value not in (None, "", [])}
            merged = fields | known
            name = fields.get("title") or merged.get("title")
            if name:
                documents.append(Document(doc_id, merged.get("kind", kind), merged, name))
            else:
                self._report(doc_id, "no catalog or registry entry")
            if (row_lost and doc_id not in catalog) or (entry_lost and doc_id not in entries):
                self.partial.add(doc_id)
        return documents

    def _load_shelf(self, file_name: str, keys: tuple[str, ...], kind: str) -> list[Document]:
        return [
            Document(doc_id, kind, entry | {"title": _name_of(entry)}, _name_of(entry))
            for doc_id, entry in self._entries(file_name, keys).items()
        ]

    def _assign_titles(self) -> TitleRegistry:
        titles = TitleRegistry(self.paths.catalog / TITLES_FILE)
        for path in iter_notes(self.paths.vault):
            titles.reserve(path.stem)
        for entry in (*self.taxonomy.concepts, *self.taxonomy.entities):
            titles.reserve(safe_title(entry.name))

        for show in sorted(self.shows.values(), key=lambda item: item.id):
            titles.assign(f"show:{show.id}", safe_title(show.name, _TITLE_LIMIT))
        for episode in self.episodes:
            show_name = self.shows[episode.show_id].name
            title = titles.assign(
                episode.id, episode_title(show_name, episode.date, episode.title)
            )
            if self.has_transcript(episode):
                titles.assign(f"transcript:{episode.id}", transcript_title(title))
        for document in (*self.documents, *self.books, *self.datasets):
            titles.assign(document.title_key, safe_title(document.name, _TITLE_LIMIT))

        # Saved before any note exists. Otherwise a killed run would find its own notes,
        # reserve their titles as taken, and give those sources second notes on the rerun.
        titles.save()
        return titles

    def transcript_path(self, episode: Episode) -> Path:
        return self.paths.transcripts / episode.show_id / f"{episode.id}.json"

    def has_transcript(self, episode: Episode) -> bool:
        return self.transcript_path(episode).exists()

    def has_extraction(self, episode: Episode) -> bool:
        return (self.paths.mined_episodes / f"{episode.id}.json").exists()

    def read_transcript(self, episode: Episode) -> Transcript:
        return read_model(self.transcript_path(episode), Transcript)

    def read_extraction(self, folder: Path, source_id: str) -> dict | None:
        """Return a mined extraction, or None if there is none. Raises if it is unusable.

        Raising matters: treated as unmined, a broken file would turn a finished note back
        into a stub.
        """
        path = folder / f"{source_id}.json"
        if not path.exists():
            return None
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("extraction is not a JSON object")
        return data

    def show_title(self, show_id: str) -> str:
        """The show's note title. It also names its folders, so a rename moves no notes."""
        return self.titles.get(f"show:{show_id}")

    def transcript_title(self, episode: Episode) -> str | None:
        """The note title for an episode's transcript, while the raw transcript exists."""
        return self.titles.get(f"transcript:{episode.id}") if self.has_transcript(episode) else None

    def episode_path(self, episode: Episode) -> Path | None:
        """Where an episode's note belongs, or None if it never got a title."""
        title = self.titles.get(episode.id)
        if title is None:
            return None
        return self.paths.lib_episodes / self.show_title(episode.show_id) / f"{title}.md"

    def source_title(self, title: str) -> str | None:
        """Find the library note for a title that a mined reference names."""
        return self._source_titles.get(normalize_for_match(title))

    def canonical(self, name: str) -> str | None:
        return self.names.get(normalize_for_match(name))

    def person_link(self, name: str) -> str:
        """Link a host or guest. `kb stubs` creates the note, with --from-mined for a guest."""
        title = self.canonical(name) or safe_title(unicodedata.normalize("NFC", name))
        return f"[[{title}]]"

    def linked_name(self, name: str) -> str:
        """Link a name the taxonomy knows. Others stay plain, so that no link can break."""
        title = self.canonical(name)
        return f"[[{title}]]" if title else plain(name)

    def concept_bullets(self, names: list[str]) -> str:
        return bullets(dict.fromkeys(map(self.linked_name, names)))
