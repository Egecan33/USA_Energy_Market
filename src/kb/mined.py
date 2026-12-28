"""Validation and retrieval of mined extractions: the anti-hallucination gate.

Agents write extractions by hand, so nothing in them is trusted. Every quote must really be
in the source, near where the extraction cites it, and each error says what to change.
"""

from __future__ import annotations

import json
import re
from bisect import bisect_right
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from functools import cached_property
from itertools import accumulate
from math import inf
from pathlib import Path

from jsonschema import Draft202012Validator
from rapidfuzz import fuzz
from rapidfuzz.distance import Levenshtein, Opcode
from referencing import Registry, Resource

from kb.citations import is_placeholder_timeline
from kb.config import Paths, get_paths
from kb.io import read_jsonl_dicts, read_model
from kb.models import Episode, Segment, Show, Transcript
from kb.paragraphs import Paragraph, find_block, paragraph_runs, to_paragraphs
from kb.registry import (
    PaperEntry,
    ReportEntry,
    Taxonomy,
    load_papers,
    load_reports,
    load_shows,
    load_taxonomy,
)
from kb.selection import load_catalog, redundant_video_editions
from kb.textutil import block_id, format_ts, normalize_for_match, parse_ts, printable_line
from kb.transcripts.store import has_transcript, transcript_path

FUZZY_THRESHOLD = 92
MAX_SECONDS_AWAY = 120
MAX_PARAGRAPHS_AWAY = 3
MAX_PAGES_AWAY = 1
MIN_QUOTE_WORDS = 3
PREVIEW_COVERAGE = (
    "free preview of a paid episode: the public audio and this transcript stop early; "
    "do not treat absent topics as absent from the episode"
)
MIN_SUMMARY_WORDS = 120
MAX_SUMMARY_WORDS = 420
QUOTE_PREVIEW_CHARS = 60

EPISODE = "episode"
DOCUMENT = "doc"
AT_FIELDS = (
    "sections",
    "claims",
    "numbers",
    "mental_models",
    "predictions",
    "disagreements",
    "references",
)

_AT = re.compile(r"\d{2}:\d{2}:\d{2}|p\d{4}")
_PAGE_MARKER = re.compile(r"<!--\s*page\s+(\d+)\s*-->", re.IGNORECASE)
# Normalizing would split 2,600 into "2 600" and 2.5 into "2 5", and the end of a number would
# pass for a number of its own. So a thousands separator goes, and any other mark inside a number
# becomes "_", which normalizing keeps.
_THOUSANDS_SEPARATOR = re.compile(r"(?<=\d),(?=\d{3}(?!\d))")
_MARK_INSIDE_NUMBER = re.compile(r"(?<=\d)[.,/:–-](?=\d)")
# One letter makes a different claim of each of these: not, now; never, ever; million, billion.
_EXACT_WORDS = {"neither", "never", "no", "none", "nor", "not", "million", "billion", "trillion"}

Span = tuple[int, int]


def _comparable(text: str) -> str:
    """Normalize text for quote checks, keeping every number whole."""
    return normalize_for_match(_MARK_INSIDE_NUMBER.sub("_", _THOUSANDS_SEPARATOR.sub("", text)))


def _is_exact(word: str) -> bool:
    """Whether a word must match to the letter: 45Y is not 45Q, and now is not not."""
    return word in _EXACT_WORDS or any(char.isdigit() for char in word)


def _respelled(word: str, other: str) -> bool:
    """Whether two words are one word spelled two ways, as a typo or a fixed mishearing is."""
    if _is_exact(word) or _is_exact(other):
        return False
    return Levenshtein.distance(word, other) <= 1


def _word_survives(change: Opcode, words: list[str], source: list[str]) -> bool:
    if change.tag == "equal":
        return True
    if change.tag == "delete":
        return False
    if change.tag == "insert":
        # The match can run a word past either end of the quote, which takes nothing from it.
        return change.src_start in (0, len(words))
    quoted = words[change.src_start : change.src_end]
    spoken = source[change.dest_start : change.dest_end]
    return all(map(_respelled, quoted, spoken))


def _keeps_meaning(quote: str, matched: str) -> bool:
    """Check a close match word by word, for what its score cannot see.

    A score over characters forgives a whole word in a long quote, and one word can reverse what
    was said: "less" for "more", "possible" for "impossible", or an added "not". Swapping two
    numbers keeps nearly every character. So a close match may differ in spelling and nothing
    else, with every word of the source there and in its place.
    """
    words, source = quote.split(), matched.split()
    changes = Levenshtein.opcodes(words, source)
    return all(_word_survives(change, words, source) for change in changes)


@dataclass(frozen=True)
class Part:
    """A piece of a source, with the range it covers on the axis its citations use.

    That axis is seconds for a timed transcript, paragraph numbers for an untimed one, and
    page numbers for a document.
    """

    text: str
    low: float
    high: float


@dataclass(frozen=True)
class Located:
    part: int
    near: bool


class SourceText:
    """A source as one searchable string, with offsets mapped back to its parts."""

    def __init__(self, parts: list[Part], tolerance: float) -> None:
        self.parts = parts
        self.tolerance = tolerance
        normalized = [_comparable(part.text) for part in parts]
        self._text = "".join(f"{text} " for text in normalized if text)
        # A part with no words adds no text, so a quote can run straight across it.
        lengths = (len(text) + 1 if text else 0 for text in normalized)
        self._offsets = list(accumulate(lengths, initial=0))

    def quote_problem(
        self,
        quote: str,
        cited: float | None,
        source: str,
        misplaced: Callable[[int], str],
    ) -> str | None:
        """Say what is wrong with a quote cited at `cited`, or return None if it checks out."""
        preview = printable_line(quote)[:QUOTE_PREVIEW_CHARS]
        # An empty string is a substring of anything, so a wordless quote proves nothing.
        if len(_comparable(quote).split()) < MIN_QUOTE_WORDS:
            return f'quote has too few words to verify: "{preview}"'
        found = self.locate(quote, cited)
        if found is None:
            return f'quote not in {source}: "{preview}"'
        return None if found.near else misplaced(found.part)

    def locate(self, quote: str, cited: float | None) -> Located | None:
        """Find a quote, preferring an occurrence near `cited`. None means it is nowhere."""
        quote = _comparable(quote)
        exact = min(self._exact(quote), key=lambda span: self._distance(span, cited), default=None)
        span = exact
        if exact is None or self._distance(exact, cited) > self.tolerance:
            span = self._fuzzy_near(quote, cited) or exact or self._fuzzy(quote)
        if span is None:
            return None
        return Located(part=span[0], near=self._distance(span, cited) <= self.tolerance)

    def _distance(self, span: Span, cited: float | None) -> float:
        if cited is None:
            return inf
        return max(self.parts[span[0]].low - cited, cited - self.parts[span[1]].high, 0)

    def _span(self, start: int, end: int) -> Span:
        first = bisect_right(self._offsets, start) - 1
        return first, bisect_right(self._offsets, end - 1) - 1

    def _exact(self, quote: str) -> Iterator[Span]:
        # The spaces keep a match to whole words, so "possible" is not found in "impossible".
        text, target = f" {self._text}", f" {quote} "
        start = text.find(target)
        while start != -1:
            yield self._span(start, start + len(quote))
            start = text.find(target, start + 1)

    def _fuzzy_near(self, quote: str, cited: float | None) -> Span | None:
        near = [
            index
            for index in range(len(self.parts))
            if self._distance((index, index), cited) <= self.tolerance
        ]
        return self._fuzzy(quote, near[0], near[-1]) if near else None

    def _fuzzy(self, quote: str, first: int = 0, last: int | None = None) -> Span | None:
        """Find a close match, which tolerates small ASR variance."""
        low = self._offsets[first]
        window = self._text[low : self._offsets[-1 if last is None else last + 1]]
        match = fuzz.partial_ratio_alignment(quote, window, score_cutoff=FUZZY_THRESHOLD)
        if match is None:
            return None
        # partial_ratio scores the shorter string against the longer one, so a text shorter
        # than the quote would otherwise match any invented quote that merely contains it.
        if fuzz.ratio(quote, window[match.dest_start : match.dest_end]) < FUZZY_THRESHOLD:
            return None
        start, end = self._whole_words(low + match.dest_start, low + match.dest_end)
        return self._span(start, end) if _keeps_meaning(quote, self._text[start:end]) else None

    def _whole_words(self, start: int, end: int) -> Span:
        """Grow an alignment to word edges, so a word cut at its edge is compared whole."""
        aligned = self._text[start:end]
        # An edge that sits on a space has no word to finish, and must not take in the next one.
        start += len(aligned) - len(aligned.lstrip())
        end -= len(aligned) - len(aligned.rstrip())
        next_space = self._text.find(" ", end)
        return self._text.rfind(" ", 0, start) + 1, next_space if next_space != -1 else end


def _segment_end(segment: Segment) -> float:
    """Return where a segment ends. Broken captions can put that at zero or before its start."""
    return segment.start if segment.end is None else max(segment.start, segment.end)


class TranscriptView:
    """A transcript as validation and citation read it: paragraphs over searchable segments."""

    def __init__(self, transcript: Transcript, duration_sec: int | None = None) -> None:
        self.paragraphs = to_paragraphs(transcript)
        self.timed = bool(self.paragraphs) and self.paragraphs[0].start is not None
        self._blocks = {paragraph.block for paragraph in self.paragraphs}

        parts: list[Part] = []
        self._part_blocks: list[str] = []
        self._part_starts: list[float | None] = []
        for paragraph, run in zip(self.paragraphs, paragraph_runs(transcript), strict=True):
            for segment in run:
                self._part_blocks.append(paragraph.block)
                self._part_starts.append(segment.start)
                if self.timed:
                    parts.append(Part(segment.text, segment.start, _segment_end(segment)))
                else:
                    number = int(paragraph.block[1:])
                    parts.append(Part(segment.text, number, number))
        self._text = SourceText(parts, MAX_SECONDS_AWAY if self.timed else MAX_PARAGRAPHS_AWAY)
        self.end = max((part.high for part in parts), default=0.0)
        self.placeholder_timing = self.timed and is_placeholder_timeline(
            transcript.source, self.end, duration_sec
        )

    def block_for(self, at: str) -> str | None:
        """Resolve `at` to a block, or None if it is unusable.

        A block's own label wins, because find_block alone misses a paragraph that starts a
        fraction into that second or whose ID stepped forward to stay unique.
        """
        if not _AT.fullmatch(at):
            return None
        if self.timed and ":" in at and block_id(parse_ts(at)) in self._blocks:
            return block_id(parse_ts(at))
        return find_block(self.paragraphs, at)

    def at_problem(self, at: str) -> str | None:
        """Say why `at` cannot be cited, or return None if it lands inside the transcript."""
        if not self.paragraphs:
            return "the transcript has no text"
        if self.block_for(at) is None:
            if self.timed:
                return f"{at} is not usable here: this transcript is timed, so use HH:MM:SS"
            if ":" in at:
                return f"{at} is not usable here: this transcript is untimed, so use a paragraph ID"
            return f"no paragraph {at}: the last one is {self.paragraphs[-1].block}"
        if self.timed and parse_ts(at) > self.end:
            return f"{at} is past the transcript end {format_ts(self.end)}"
        return None

    def quote_problem(self, quote: str, at: str) -> str | None:
        """Say what is wrong with a quote cited at `at`, or return None if it checks out."""

        def misplaced(part: int) -> str:
            block, fixed = self._citation_of(part)
            return f"quote is in block {block}, not near {at}: set at to {fixed}"

        cited = None if self.at_problem(at) else self._position(at)
        return self._text.quote_problem(quote, cited, "transcript", misplaced)

    def citable_block(self, at: object) -> str | None:
        """Return the block an item cites, or None if its `at` is not a usable citation."""
        if not isinstance(at, str) or self.at_problem(at):
            return None
        return self.block_for(at)

    def paragraphs_between(self, start: float | None, end: float | None) -> list[Paragraph]:
        """Return the paragraphs overlapping a range, in whole seconds as block IDs are."""
        starts = [int(paragraph.start) for paragraph in self.paragraphs]
        stops = [*starts[1:], self.end + 1]
        return [
            paragraph
            for paragraph, begins, stops_at in zip(self.paragraphs, starts, stops, strict=True)
            if (start is None or stops_at > start) and (end is None or begins <= end)
        ]

    def _position(self, at: str) -> float:
        return parse_ts(at) if self.timed else int(at[1:])

    def _citation_of(self, part: int) -> tuple[str, str]:
        """Return the block holding a part, and an `at` that resolves back to that block."""
        block = self._part_blocks[part]
        if not self.timed:
            return block, block
        at = format_ts(self._part_starts[part])
        if self.block_for(at) != block:
            at = f"{block[1:3]}:{block[3:5]}:{block[5:7]}"
        return block, at


class DocumentView:
    """A document's extracted text, split at its page markers."""

    def __init__(self, text: str) -> None:
        pieces = _PAGE_MARKER.split(text)
        # Text before the first marker counts as page one.
        pages = [(1, pieces[0]), *zip(map(int, pieces[1::2]), pieces[2::2], strict=True)]
        self.page_count = len({page for page, _ in pages})
        self.has_words = any(_comparable(body) for _, body in pages)
        self._text = SourceText([Part(body, page, page) for page, body in pages], MAX_PAGES_AWAY)

    def quote_problem(self, quote: str, page: int | None) -> str | None:
        """Say what is wrong with a quote cited at `page`, or return None if it checks out."""

        def misplaced(part: int) -> str:
            actual = int(self._text.parts[part].low)
            return f"quote is on page {actual}, not page {page}: set page to {actual}"

        return self._text.quote_problem(quote, page, "text", misplaced)


class Library:
    """What one run reads at most once: the catalog, registries, taxonomy and schemas."""

    def __init__(self, paths: Paths | None = None) -> None:
        self.paths = paths or get_paths()

    @cached_property
    def episodes(self) -> dict[str, Episode]:
        # Name the shows from the catalog files, so a show dropped from the registry still counts.
        catalogs = self.paths.catalog_episodes.glob("*.jsonl")
        shows = [Show(id=path.stem, name=path.stem) for path in catalogs]
        return {episode.id: episode for episode in load_catalog(shows, self.paths)[0]}

    @cached_property
    def shows(self) -> dict[str, Show]:
        return {show.id: show for show in load_shows(self.paths)}

    @cached_property
    def documents(self) -> dict[str, PaperEntry | ReportEntry]:
        entries = [*load_papers(self.paths), *load_reports(self.paths)]
        return {entry.id: entry for entry in entries}

    @cached_property
    def catalogued_documents(self) -> set[object]:
        """IDs in the paper catalog. As in render, a corrupt catalog counts as an empty one."""
        try:
            rows = read_jsonl_dicts(self.paths.catalog_papers)
        except (OSError, ValueError):
            return set()
        return {row.get("id") for row in rows if isinstance(row, dict) and row.get("title")}

    def has_document(self, doc_id: str) -> bool:
        """Whether render can make a note for this document."""
        return doc_id in self.documents or doc_id in self.catalogued_documents

    @cached_property
    def taxonomy(self) -> Taxonomy:
        return load_taxonomy(self.paths)

    @cached_property
    def concept_names(self) -> set[str]:
        return {
            normalize_for_match(name)
            for entry in [*self.taxonomy.concepts, *self.taxonomy.entities]
            for name in [entry.name, *entry.aliases]
        }

    @cached_property
    def schema_validators(self) -> dict[str, Draft202012Validator]:
        schemas = {
            kind: json.loads((self.paths.schemas / name).read_text(encoding="utf-8"))
            for kind, name in (
                (EPISODE, "episode_mining.schema.json"),
                (DOCUMENT, "document_mining.schema.json"),
            )
        }
        # document_mining refers to episode_mining by a relative $ref.
        registry = Registry().with_resources(
            (schema["$id"], Resource.from_contents(schema)) for schema in schemas.values()
        )
        return {
            kind: Draft202012Validator(schema, registry=registry)
            for kind, schema in schemas.items()
        }

    def text_path(self, doc_id: str) -> Path:
        return self.paths.text_papers / f"{doc_id}.md"

    def extraction_path(self, kind: str, source_id: str) -> Path:
        directory = self.paths.mined_episodes if kind == EPISODE else self.paths.mined_papers
        return directory / f"{source_id}.json"

    def load_view(self, episode: Episode) -> TranscriptView | None:
        """Load an episode's transcript. None means it is missing or corrupt."""
        try:
            return TranscriptView(
                read_model(transcript_path(self.paths, episode), Transcript), episode.duration_sec
            )
        except (OSError, ValueError):
            return None

    def load_document(self, doc_id: str) -> DocumentView | None:
        """Load a document's text. None means it is missing, unreadable or has no words."""
        try:
            view = DocumentView(self.text_path(doc_id).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return view if view.has_words else None


@dataclass(frozen=True)
class Extraction:
    kind: str
    id: str
    data: dict


def _read_extraction(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def extraction_files(paths: Paths) -> Iterator[tuple[str, Path]]:
    yield from ((EPISODE, path) for path in sorted(paths.mined_episodes.glob("*.json")))
    yield from ((DOCUMENT, path) for path in sorted(paths.mined_papers.glob("*.json")))


def iter_extractions(paths: Paths) -> Iterator[Extraction]:
    """Yield every extraction that parses to an object. `kb mined validate` reports the rest."""
    for kind, path in extraction_files(paths):
        try:
            data = _read_extraction(path)
        except (OSError, ValueError):
            continue
        if isinstance(data, dict):
            yield Extraction(kind, path.stem, data)


def _field_path(parts: Iterable[str | int]) -> str:
    rendered = "".join(f"[{part}]" if isinstance(part, int) else f".{part}" for part in parts)
    return rendered.removeprefix(".") or "(root)"


def _load_checked(path: Path, validator: Draft202012Validator) -> tuple[object, list[str]]:
    """Read an extraction and check its schema. Later checks may assume there were no errors."""
    try:
        data = _read_extraction(path)
    except OSError as error:
        return None, [f"unreadable file: {error}"]
    except ValueError as error:
        return None, [f"invalid JSON: {error}"]
    errors = [
        printable_line(f"{_field_path(error.absolute_path)}: {error.message}")
        for error in validator.iter_errors(data)
    ]
    return data, errors


def _concept_errors(data: dict, items_field: str, library: Library) -> list[str]:
    if not library.concept_names:
        return []
    known = library.concept_names | {
        normalize_for_match(name)
        for proposal in data["new_concepts"]
        for name in [proposal["name"], *proposal["aliases"]]
    }
    located = [("concepts", data["concepts"])]
    located += [
        (f"{items_field}[{index}].concepts", item["concepts"])
        for index, item in enumerate(data[items_field])
    ]
    return [
        f"{where}: unknown concept '{concept}': use the canonical name from "
        "registry/taxonomy.yaml or add it to new_concepts"
        for where, concepts in located
        for concept in concepts
        if normalize_for_match(concept) not in known
    ]


def _summary_errors(data: dict) -> list[str]:
    count = len(data["summary"].split())
    if MIN_SUMMARY_WORDS <= count <= MAX_SUMMARY_WORDS:
        return []
    return [f"summary: {count} words, need {MIN_SUMMARY_WORDS} to {MAX_SUMMARY_WORDS}"]


def validate_episode(path: Path, paths: Paths, library: Library | None = None) -> list[str]:
    """Return every problem with one episode extraction, one actionable line each."""
    library = library or Library(paths)
    data, errors = _load_checked(path, library.schema_validators[EPISODE])
    if errors:
        return errors
    episode_id = data["episode_id"]
    if episode_id != path.stem:
        return [f"episode_id {episode_id} does not match the file name {path.stem}"]
    episode = library.episodes.get(episode_id)
    if episode is None:
        return [f"episode_id {episode_id} is not in the catalog"]
    if not has_transcript(paths, episode):
        return [f"episode {episode_id} has no transcript yet"]
    view = library.load_view(episode)
    if view is None:
        return [f"transcript of {episode_id} is corrupt: fetch it again"]
    if not view.paragraphs:
        return [f"transcript of {episode_id} has no text"]

    errors = []
    for field_name in AT_FIELDS:
        for index, item in enumerate(data[field_name]):
            problems = [view.at_problem(item["at"])]
            if "quote" in item:
                problems.append(view.quote_problem(item["quote"], item["at"]))
            errors += [f"{field_name}[{index}]: {problem}" for problem in problems if problem]
    return errors + _concept_errors(data, "claims", library) + _summary_errors(data)


def _finding_errors(data: dict, doc_id: str, library: Library) -> list[str]:
    findings = data["findings"]
    view = library.load_document(doc_id)
    if not data["fulltext"]:
        # Otherwise one boolean would turn off every quote check for a document we hold.
        if view is not None:
            return [f"fulltext is false but {doc_id} has text: read it, set fulltext to true"]
        return [
            f"findings[{index}]: fulltext is false, so quote and page must be null"
            for index, finding in enumerate(findings)
            if finding["quote"] is not None or finding["page"] is not None
        ]
    if view is None:
        return [f"fulltext is true but {doc_id} has no readable text: set fulltext to false"]
    errors = []
    for index, finding in enumerate(findings):
        quote, page = finding["quote"], finding["page"]
        if quote is None or page is None:
            problem = "fulltext is true, so quote and page are required"
        else:
            problem = view.quote_problem(quote, page)
        if problem:
            errors.append(f"findings[{index}]: {problem}")
    return errors


def validate_document(path: Path, paths: Paths, library: Library | None = None) -> list[str]:
    """Return every problem with one document extraction, one actionable line each."""
    library = library or Library(paths)
    data, errors = _load_checked(path, library.schema_validators[DOCUMENT])
    if errors:
        return errors
    doc_id = data["doc_id"]
    if doc_id != path.stem:
        return [f"doc_id {doc_id} does not match the file name {path.stem}"]
    if not library.has_document(doc_id):
        return [f"doc_id {doc_id} is not in the registries or the catalog: register it first"]
    errors = _finding_errors(data, doc_id, library)
    return errors + _concept_errors(data, "findings", library) + _summary_errors(data)


_VALIDATE = {EPISODE: validate_episode, DOCUMENT: validate_document}


def validate_ids(source_ids: Iterable[str], paths: Paths) -> dict[str, list[str]]:
    """Validate named extractions of either kind. An ID with none is itself an error."""
    library = Library(paths)
    results: dict[str, list[str]] = {}
    for source_id in source_ids:
        for kind, validate in _VALIDATE.items():
            path = library.extraction_path(kind, source_id)
            if path.exists():
                results[source_id] = validate(path, paths, library)
                break
        else:
            results[source_id] = [f"no extraction under {paths.data / 'mined'}"]
    return results


def validate_all(paths: Paths) -> dict[str, list[str]]:
    library = Library(paths)
    return {
        path.stem: _VALIDATE[kind](path, paths, library) for kind, path in extraction_files(paths)
    }


def pending_sources(paths: Paths, kind: str | None = None) -> list[tuple[str, str]]:
    """List (kind, ID) of what still needs mining.

    Episodes come by rank with free previews last, then documents by ID.
    """
    library = Library(paths)
    pending: list[tuple[str, str]] = []
    if kind in (None, EPISODE):
        ranks = _selection_ranks(paths)
        # A video file whose audio edition exists is the same episode; mine the audio one.
        redundant = redundant_video_editions(library.episodes.values()) - ranks.keys()
        episodes = [
            episode
            for episode in library.episodes.values()
            if episode.id not in redundant
            and has_transcript(paths, episode)
            and not library.extraction_path(EPISODE, episode.id).exists()
        ]
        # A free preview stops early, so a full episode is always the better use of mining time.
        episodes.sort(
            key=lambda item: (
                item.is_free_preview,
                ranks.get(item.id, inf),
                -item.date.toordinal(),
                item.id,
            )
        )
        pending += [(EPISODE, episode.id) for episode in episodes]
    if kind in (None, DOCUMENT):
        pending += [
            (DOCUMENT, path.stem)
            for path in sorted(paths.text_papers.glob("*.md"))
            if not library.extraction_path(DOCUMENT, path.stem).exists()
        ]
    return pending


def _selection_ranks(paths: Paths) -> dict[str | None, float]:
    records = read_jsonl_dicts(paths.selection)
    return {
        record.get("episode_id"): record.get("rank", position)
        for position, record in enumerate(records)
    }


def packet(source_id: str, paths: Paths) -> dict[str, object]:
    """Gather what an agent needs to mine one source. Raises LookupError if it cannot."""
    library = Library(paths)
    if source_id in library.episodes:
        fields = _episode_packet(library.episodes[source_id], library)
    elif source_id in library.documents:
        fields = _document_packet(library.documents[source_id], library)
    else:
        raise LookupError(f"{source_id} is not in the catalog or the registries")
    # These lines reach a terminal, and agents find their source in them, so a feed's title can
    # neither forge another line nor act on the terminal.
    return {
        key: printable_line(value) if isinstance(value, str) else value
        for key, value in fields.items()
    }


def load_episode_view(source_id: str, library: Library) -> TranscriptView:
    """Load a catalogued episode's transcript. Raises LookupError if there is none to read."""
    episode = library.episodes.get(source_id)
    if episode is None:
        raise LookupError(f"{source_id} is not in the catalog")
    if not has_transcript(library.paths, episode):
        raise LookupError(f"{source_id} has no transcript yet")
    view = library.load_view(episode)
    if view is None:
        raise LookupError(f"transcript of {source_id} is corrupt: fetch it again")
    return view


def _episode_packet(episode: Episode, library: Library) -> dict[str, object]:
    view = load_episode_view(episode.id, library)
    show = library.shows.get(episode.show_id)
    coverage = {"coverage": PREVIEW_COVERAGE} if episode.is_free_preview else {}
    return {
        **coverage,
        "id": episode.id,
        "transcript": transcript_path(library.paths, episode),
        "mined": library.extraction_path(EPISODE, episode.id),
        "show": show.name if show else episode.show_id,
        "date": episode.date,
        "title": episode.title,
        "hosts": ", ".join(show.hosts) if show else "",
        **({"past_hosts": ", ".join(show.past_hosts)} if show and show.past_hosts else {}),
        "description": episode.description,
        "paragraphs": len(view.paragraphs),
        "taxonomy": library.paths.registry / "taxonomy.yaml",
    }


def _document_packet(entry: PaperEntry | ReportEntry, library: Library) -> dict[str, object]:
    view = library.load_document(entry.id)
    is_paper = isinstance(entry, PaperEntry)
    return {
        "id": entry.id,
        "text": library.text_path(entry.id) if view else "none",
        "mined": library.extraction_path(DOCUMENT, entry.id),
        "kind": "paper" if is_paper else "report",
        "title": entry.title,
        "authors": ", ".join(entry.authors) if is_paper else entry.publisher,
        "year": entry.year,
        "pages": view.page_count if view else 0,
        "taxonomy": library.paths.registry / "taxonomy.yaml",
    }


def _valid_extractions(library: Library) -> tuple[list[Extraction], int]:
    """Split off extractions that fail their schema, which later steps cannot read safely."""
    valid: list[Extraction] = []
    invalid = 0
    for kind, path in extraction_files(library.paths):
        try:
            data = _read_extraction(path)
        except (OSError, ValueError):
            invalid += 1
            continue
        if library.schema_validators[kind].is_valid(data):
            valid.append(Extraction(kind, path.stem, data))
        else:
            invalid += 1
    return valid, invalid


@dataclass(frozen=True)
class Proposal:
    name: str
    count: int
    aliases: list[str]
    definition: str


def aggregate_proposals(paths: Paths) -> list[Proposal]:
    """Combine new_concepts across extractions, most often proposed first."""
    by_name: dict[str, list[tuple[str, dict]]] = defaultdict(list)
    for extraction in _valid_extractions(Library(paths))[0]:
        for proposal in extraction.data["new_concepts"]:
            by_name[normalize_for_match(proposal["name"])].append((extraction.id, proposal))

    proposals = []
    for mentions in by_name.values():
        spellings = Counter(proposal["name"] for _, proposal in mentions)
        name = min(spellings, key=lambda spelling: (-spellings[spelling], spelling))
        aliases = [alias for _, proposal in mentions for alias in proposal["aliases"]]
        proposals.append(
            Proposal(
                name=name,
                count=len({source_id for source_id, _ in mentions}),
                aliases=list(dict.fromkeys(aliases)),
                definition=max((proposal["definition"] for _, proposal in mentions), key=len),
            )
        )
    return sorted(proposals, key=lambda proposal: (-proposal.count, proposal.name.casefold()))


@dataclass
class MiningStats:
    episodes: int = 0
    documents: int = 0
    invalid: int = 0
    claims: Counter[str] = field(default_factory=Counter)
    findings: Counter[str] = field(default_factory=Counter)
    predictions: int = 0
    quotes: int = 0
    quotes_passed: int = 0


def _quote_results(extraction: Extraction, library: Library) -> Iterator[bool]:
    """Check each quote in a valid extraction. Without a readable source, a quote fails."""
    data = extraction.data
    if extraction.kind == EPISODE:
        episode = library.episodes.get(extraction.id)
        view = library.load_view(episode) if episode else None
        for item in [*data["claims"], *data["predictions"]]:
            yield view is not None and not view.quote_problem(item["quote"], item["at"])
        return
    document = library.load_document(extraction.id)
    for item in data["findings"]:
        if item["quote"] is not None:
            yield document is not None and not document.quote_problem(item["quote"], item["page"])


def mining_stats(paths: Paths) -> MiningStats:
    library = Library(paths)
    extractions, invalid = _valid_extractions(library)
    stats = MiningStats(invalid=invalid)
    for extraction in extractions:
        data = extraction.data
        if extraction.kind == EPISODE:
            stats.episodes += 1
            stats.claims.update(claim["kind"] for claim in data["claims"])
            stats.predictions += len(data["predictions"])
        else:
            stats.documents += 1
            stats.findings.update(finding["kind"] for finding in data["findings"])
        for passed in _quote_results(extraction, library):
            stats.quotes += 1
            stats.quotes_passed += passed
    return stats
