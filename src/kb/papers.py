"""Resolve, fetch and extract papers and reports.

OpenAlex supplies metadata, Crossref supplies a DOI when the registry has none, and only
open-access or public PDFs are ever fetched. A paywalled work keeps its abstract and stays
without full text.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from collections import Counter
from collections.abc import Callable, Iterable, Iterator
from concurrent.futures import Future, ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import date
from email.utils import parsedate_to_datetime
from itertools import chain
from pathlib import Path
from typing import Annotated, Literal
from urllib.parse import quote, urlparse

import httpx
from pydantic import AfterValidator, BaseModel, Field
from rapidfuzz import fuzz
from tenacity import retry_if_exception

from kb import http
from kb.config import Paths, get_paths
from kb.io import append_jsonl, read_jsonl, write_jsonl
from kb.locks import lock, open_directory
from kb.notes import write_note
from kb.registry import PaperEntry, ReportEntry, load_papers, load_reports
from kb.textutil import html_to_text, normalize_for_match, slugify

OPENALEX_WORKS = "https://api.openalex.org/works"
CROSSREF_WORKS = "https://api.crossref.org/works"
CROSSREF_ROWS = 5
MIN_TITLE_SCORE = 90
MAX_RETRY_AFTER_SEC = 60
MAX_PDF_BYTES = 150 * 1024 * 1024
MAX_PDF_SEC = 15 * 60
PDF_MAGIC = b"%PDF"
PDF_END = b"%%EOF"
# Readers look for the end marker in a file's last kilobyte. A linearized PDF has another one
# near its start, so a marker further back says nothing about the file being complete.
PDF_TAIL_BYTES = 1024
PDFTOTEXT_TIMEOUT_SEC = 300
# Slide decks and fact sheets hold 30 to 45 real words a page once heads and footers go.
MIN_WORDS_PER_PAGE = 25
# Real text layers measure 0.84 or more; a Ghostscript-garbled font layer measured 0.15.
MIN_READABLE_SHARE = 0.6
OCR_DPI = 300
OCR_PAGE_TIMEOUT_SEC = 180
_PAGE_IMAGE_NUMBER = re.compile(r"-(\d+)$")
_READABLE_TOKEN = re.compile(
    r"[(\"'“‘\[]*[A-Za-z]+(?:['’.-][A-Za-z]+)*[.,;:!?)\"'”’\]]*|[$(]?\d[\d.,%$)]*"
)
# A line is a running head or footer if it recurs in the outer lines of enough pages.
EDGE_LINES = 3
MIN_REPEATS = 3
# Odd and even pages often carry different heads, so each one covers under half the pages.
REPEAT_SHARE = 0.4
# Text that starts nearer the margin, or moves by less than this, is indented, not a new column.
MIN_COLUMN_WIDTH = 20
MIN_GUTTER_ROWS = 3

_DOI_PREFIX = re.compile(r"^(https?://(dx\.)?doi\.org/|doi:)", re.IGNORECASE)
_HYPHEN_BREAK = re.compile(r"(?<=[^\W\d_])[-\u00ad\u2010]\n[ \t]*(?=[a-z])")
_COLUMN_GAP = re.compile(r"(?<=\S) {2,}(?=\S)")
_BLANK_RUN = re.compile(r"\n{3,}")
# A nest is taken whole, or removing the inner marker would leave the outer one to pose as a page.
# One pass therefore reaches the fixed point, where looping would be quadratic in the depth. Each
# run of openers is matched whether or not a marker follows, so that none is scanned twice.
_MARKER_LOOKALIKE = re.compile(r"(?:<!--\s*)++(?:(page\s+\d+)(?:\s*-->)++)?", re.IGNORECASE)
_LONE_SURROGATE = re.compile("[\ud800-\udfff]")

Log = Callable[[str], None]


def _replace_lone_surrogates(text: str) -> str:
    """JSON can hold a lone surrogate but UTF-8 cannot, so saving one would crash every run."""
    return _LONE_SURROGATE.sub("\ufffd", text)


CatalogText = Annotated[str, AfterValidator(_replace_lone_surrogates)]


class ResolvedDoc(BaseModel):
    """One paper or report in data/catalog/papers.jsonl."""

    id: CatalogText
    kind: Literal["paper", "report"]
    title: CatalogText
    authors: list[CatalogText] = Field(default_factory=list)
    year: int | None = None
    venue: CatalogText | None = None
    doi: CatalogText | None = None
    openalex_id: CatalogText | None = None
    cited_by_count: int | None = None
    is_oa: bool = False
    pdf_url: CatalogText | None = None
    abstract: CatalogText | None = None
    needs_ocr: bool = False

    @property
    def resolved(self) -> bool:
        """Reports need no lookup. A paper counts once OpenAlex has matched it."""
        return self.kind == "report" or self.openalex_id is not None


@dataclass
class ResolveSummary:
    resolved: int = 0
    unresolved: int = 0
    skipped: int = 0
    failed: int = 0
    deferred: int = 0
    reports: int = 0
    paused: dict[str, float] = field(default_factory=dict)


@dataclass
class FetchSummary:
    fetched: int = 0
    skipped: int = 0
    failed: int = 0
    deferred: int = 0
    paused: dict[str, float] = field(default_factory=dict)


@dataclass
class ExtractSummary:
    extracted: int = 0
    needs_ocr: int = 0
    skipped: int = 0
    failed: int = 0


class FetchError(Exception):
    """A response that cannot be kept as a PDF."""


class FetchBusy(Exception):
    """Another run is fetching into the same cache."""


class HostPaused(Exception):
    """A host answered 429 with a Retry-After too long to wait out."""

    def __init__(self, host: str, retry_after: float) -> None:
        super().__init__(f"{host} paused for {retry_after:.0f}s")
        self.host = host
        self.retry_after = retry_after


class HostPauses:
    """The hosts that get no more calls this run. One instance is shared across a batch."""

    def __init__(self) -> None:
        self.hosts: dict[str, float] = {}

    def check(self, url: str) -> None:
        """Raise HostPaused before a request to a paused host can go out."""
        host = _host(url)
        if host in self.hosts:
            raise HostPaused(host, self.hosts[host])

    def record(self, url: str, response: httpx.Response) -> None:
        """Raise HostPaused if `response` asks for a long pause, pausing the host first."""
        seconds = _long_pause(response)
        if seconds is not None:
            # A redirect can land the 429 on another host, and the next call would land there too.
            self.hosts.update(dict.fromkeys({_host(url), _host(response.url)}, seconds))
            raise HostPaused(_host(response.url), seconds)


def _host(url: str | httpx.URL) -> str:
    return urlparse(str(url)).netloc


def _retry_after_sec(response: httpx.Response) -> float | None:
    """Read a Retry-After header, which holds either seconds or an HTTP date."""
    value = response.headers.get("retry-after", "")
    try:
        return float(value)
    except ValueError:
        pass
    try:
        return parsedate_to_datetime(value).timestamp() - time.time()
    except ValueError:
        return None


def _long_pause(response: httpx.Response) -> float | None:
    """Return the seconds a 429 asks for, if that is too long to wait out."""
    if response.status_code != 429:
        return None
    seconds = _retry_after_sec(response)
    return seconds if seconds is not None and seconds > MAX_RETRY_AFTER_SEC else None


def _worth_retrying(error: BaseException) -> bool:
    if isinstance(error, httpx.HTTPStatusError) and _long_pause(error.response) is not None:
        return False
    return http.is_transient(error)


# http.get retries every 429, but a host asking for hours must not even be asked twice.
_get = http.get.retry_with(retry=retry_if_exception(_worth_retrying))


def _get_json(client: httpx.Client, url: str, pauses: HostPauses, **kwargs) -> dict:
    pauses.check(url)
    try:
        return _get(client, url, **kwargs).json()
    except httpx.HTTPStatusError as error:
        pauses.record(url, error.response)
        raise


def normalize_doi(value: str | None) -> str | None:
    """Reduce any spelling of a DOI to its bare lowercase form, or None when blank."""
    return _DOI_PREFIX.sub("", (value or "").strip()).lower() or None


def rebuild_abstract(index: dict[str, list[int]] | None) -> str | None:
    """Turn OpenAlex's word-to-positions index back into text."""
    if not index:
        return None
    placed = sorted((spot, word) for word, spots in index.items() for spot in spots)
    return " ".join(word for _, word in placed)


def _title_key(title: str) -> str:
    return normalize_for_match(html_to_text(title))


def _name_words(names: Iterable[str | None]) -> set[str]:
    return {word for name in names if name for word in slugify(name, max_words=12).split("-")}


def _authors_agree(entry: PaperEntry, item: dict) -> bool:
    """Reject a candidate only when both sides name people and share no surname.

    A title score alone is not enough: "Capacity payments in imperfect electricity markets"
    scores 90 against "Capacity mechanisms in imperfect electricity markets", another paper.
    """
    surnames = _name_words(person.get("family") for person in item.get("author", []))
    curated = _name_words(entry.authors)
    return not surnames or not curated or bool(surnames & curated)


def _crossref_doi(client: httpx.Client, entry: PaperEntry, pauses: HostPauses) -> str | None:
    """Return the DOI of the best candidate that clears the title and author checks."""
    params = {"query.bibliographic": entry.title, "rows": CROSSREF_ROWS}
    payload = _get_json(client, CROSSREF_WORKS, pauses, params=params)
    wanted = _title_key(entry.title)
    best_doi, best_score = None, 0.0
    for item in payload["message"]["items"]:
        score = fuzz.token_sort_ratio(wanted, _title_key((item.get("title") or [""])[0]))
        if score >= MIN_TITLE_SCORE and score > best_score and _authors_agree(entry, item):
            best_doi, best_score = item.get("DOI"), score
    return normalize_doi(best_doi)


def _openalex_work(client: httpx.Client, doi: str, pauses: HostPauses) -> dict | None:
    """Look up one work. Single-work lookups stay free, while OpenAlex search spends a budget."""
    url = f"{OPENALEX_WORKS}/doi:{quote(doi, safe='/')}"
    try:
        return _get_json(client, url, pauses)
    except httpx.HTTPStatusError as error:
        if error.response.status_code == 404:
            return None
        raise


def _best_pdf_url(work: dict) -> str | None:
    """Pick a PDF from an open location, best first.

    A closed work can still list a PDF on a location that is not open. open_access.oa_url
    adds nothing: it repeats the best location's PDF or else points at a landing page.
    """
    if not (work.get("open_access") or {}).get("is_oa"):
        return None
    for location in [work.get("best_oa_location"), *(work.get("locations") or [])]:
        if location and location.get("is_oa") and location.get("pdf_url"):
            return location["pdf_url"]
    return None


def _work_doc(entry: PaperEntry, work: dict, doi: str) -> ResolvedDoc:
    source = (work.get("primary_location") or {}).get("source") or {}
    people = (authorship.get("author") or {} for authorship in work.get("authorships") or [])
    return ResolvedDoc(
        id=entry.id,
        kind="paper",
        title=html_to_text(work.get("title") or "") or entry.title,
        authors=[p["display_name"] for p in people if p.get("display_name")] or entry.authors,
        year=work.get("publication_year") or entry.year,
        venue=source.get("display_name") or entry.venue,
        doi=normalize_doi(work.get("doi")) or doi,
        openalex_id=work["id"].rsplit("/", 1)[-1],
        cited_by_count=work.get("cited_by_count"),
        is_oa=bool((work.get("open_access") or {}).get("is_oa")),
        pdf_url=_best_pdf_url(work),
        abstract=rebuild_abstract(work.get("abstract_inverted_index")),
    )


def _unresolved_doc(entry: PaperEntry, doi: str | None = None) -> ResolvedDoc:
    return ResolvedDoc(
        id=entry.id,
        kind="paper",
        title=entry.title,
        authors=entry.authors,
        year=entry.year,
        venue=entry.venue,
        doi=doi or normalize_doi(entry.doi),
    )


def _curated_doc(doc: ResolvedDoc, entry: PaperEntry, log: Log | None = None) -> ResolvedDoc:
    """Apply only explicit bibliographic identity; acquisition fields belong to the provider."""
    if not entry.prefer_registry_metadata:
        return doc
    fields = {
        "title": entry.title,
        "authors": entry.authors,
        "year": entry.year,
        "venue": entry.venue,
        "doi": normalize_doi(entry.doi),
    }
    changes = {
        key: value
        for key, value in fields.items()
        if value and (not isinstance(value, str) or value.strip()) and value != getattr(doc, key)
    }
    if not changes:
        return doc
    # Validate curated strings with the same UTF-8 sanitation as provider strings.
    curated = ResolvedDoc.model_validate(doc.model_dump() | changes)
    changed = [key for key in changes if getattr(curated, key) != getattr(doc, key)]
    if log and changed:
        log(f"curated {entry.id}: {', '.join(changed)}")
    return curated


def resolve_paper(
    client: httpx.Client,
    entry: PaperEntry,
    pauses: HostPauses | None = None,
    *,
    log: Log | None = None,
) -> ResolvedDoc:
    """Enrich one registry paper, by DOI and then by title. The doc is unresolved on no match.

    Raises HostPaused when a host this paper needs has asked for a long pause. Pass the same
    `pauses` across calls so that paused hosts get no more requests.
    """
    pauses = pauses or HostPauses()
    doi = normalize_doi(entry.doi)
    work = _openalex_work(client, doi, pauses) if doi else None
    if work is None:
        found = _crossref_doi(client, entry, pauses)
        if found and found != doi:
            doi = found
            work = _openalex_work(client, doi, pauses)
    doc = _unresolved_doc(entry, doi) if work is None else _work_doc(entry, work, doi)
    return _curated_doc(doc, entry, log)


def report_doc(entry: ReportEntry) -> ResolvedDoc:
    """Reports need no lookup: the registry's public PDF link is the source."""
    return ResolvedDoc(
        id=entry.id,
        kind="report",
        title=entry.title,
        year=entry.year,
        venue=entry.publisher,
        is_oa=entry.pdf_url is not None,
        pdf_url=entry.pdf_url,
    )


def _silent(_line: str) -> None:
    pass


def _reason(error: Exception) -> str:
    """Reduce an error to one line for the log."""
    if isinstance(error, httpx.HTTPStatusError):
        return f"HTTP {error.response.status_code}"
    if isinstance(error, subprocess.CalledProcessError):
        return f"pdftotext exit {error.returncode}"
    return " ".join(str(error).split())[:200] or type(error).__name__


def _read_catalog(paths: Paths) -> dict[str, ResolvedDoc]:
    return {doc.id: doc for doc in read_jsonl(paths.catalog_papers, ResolvedDoc)}


def _write_catalog(paths: Paths, catalog: dict[str, ResolvedDoc]) -> None:
    write_jsonl(paths.catalog_papers, sorted(catalog.values(), key=lambda doc: doc.id))


def _merge(catalog: dict[str, ResolvedDoc], doc: ResolvedDoc) -> None:
    """Store `doc`, never letting a failed lookup replace what an earlier run found."""
    known = catalog.get(doc.id)
    if known is None:
        catalog[doc.id] = doc
    elif doc.resolved or not known.resolved:
        doc.needs_ocr = known.needs_ocr
        catalog[doc.id] = doc


def resolve_all(
    client: httpx.Client,
    force: bool = False,
    log: Log = _silent,
    *,
    source_id: str | None = None,
) -> ResolveSummary:
    """Bring the catalog up to date with the registry, saving after every paper."""
    paths = get_paths()
    entries = load_papers(paths)
    reports = load_reports(paths)
    if source_id is not None:
        if source_id not in {entry.id for entry in [*entries, *reports]}:
            raise ValueError(f"Unknown document ID: {source_id}")
        entries = [entry for entry in entries if entry.id == source_id]
        reports = [report for report in reports if report.id == source_id]
    catalog = _read_catalog(paths)
    for report in reports:
        _merge(catalog, report_doc(report))
    _write_catalog(paths, catalog)

    pauses = HostPauses()
    summary = ResolveSummary(reports=len(reports), paused=pauses.hosts)
    for entry in entries:
        known = catalog.get(entry.id)
        if known and known.resolved and not force:
            curated = _curated_doc(known, entry, log)
            if curated != known:
                catalog[entry.id] = curated
                _write_catalog(paths, catalog)
            summary.skipped += 1
            continue
        doc = _unresolved_doc(entry)
        try:
            doc = resolve_paper(client, entry, pauses, log=log)
        except HostPaused:
            summary.deferred += 1
        except Exception as error:
            summary.failed += 1
            log(f"failed {entry.id}: {_reason(error)}")
        else:
            if doc.resolved:
                summary.resolved += 1
            else:
                summary.unresolved += 1
                log(f"unresolved {entry.id}")
        _merge(catalog, doc)
        # A failed lookup can retain an old resolved row; curate that retained identity too.
        catalog[entry.id] = _curated_doc(catalog[entry.id], entry, log)
        _write_catalog(paths, catalog)
    return summary


def _pdf_path(paths: Paths, doc: ResolvedDoc) -> Path:
    return paths.cache_papers / f"{doc.id}.pdf"


def _text_path(paths: Paths, doc: ResolvedDoc) -> Path:
    return paths.text_papers / f"{doc.id}.md"


def _manifest_path(paths: Paths) -> Path:
    return paths.manifests / "papers.jsonl"


def _opening(chunks: Iterator[bytes]) -> bytes:
    """Read enough of a body to recognise a PDF, since a chunk can be a single byte."""
    opening = b""
    while len(opening) < len(PDF_MAGIC):
        chunk = next(chunks, None)
        if chunk is None:
            break
        opening += chunk
    return opening


def _download(client: httpx.Client, url: str, target: Path, pauses: HostPauses) -> tuple[str, int]:
    """Stream `url` into `target`, returning its sha256 and size.

    The temp name is fixed so that a rerun overwrites what a killed download left behind.
    `fetch_lock` is what keeps a second run from writing into the same file.
    """
    temp = target.with_name(f"{target.name}.part")
    digest = hashlib.sha256()
    size = 0
    tail = b""
    pauses.check(url)
    try:
        with http.stream(client, url) as response, temp.open("wb") as sink:
            declared = response.headers.get("content-length", "")
            if declared.isdigit() and int(declared) > MAX_PDF_BYTES:
                raise FetchError("over the size cap")
            deadline = time.monotonic() + MAX_PDF_SEC
            chunks = http.iter_bounded(response, MAX_PDF_BYTES, deadline)
            opening = _opening(chunks)
            if not opening.startswith(PDF_MAGIC):
                raise FetchError("not a PDF")
            for chunk in chain([opening], chunks):
                size += len(chunk)
                digest.update(chunk)
                sink.write(chunk)
                tail = (tail + chunk)[-PDF_TAIL_BYTES:]
            # With no Content-Length, a dropped connection looks like a normal end of body.
            if PDF_END not in tail:
                raise FetchError("truncated PDF")
        temp.replace(target)
    except httpx.HTTPStatusError as error:
        pauses.record(url, error.response)
        raise
    finally:
        temp.unlink(missing_ok=True)
    return digest.hexdigest(), size


def _log_fetch(paths: Paths, doc: ResolvedDoc, **outcome) -> None:
    row = {"id": doc.id, "url": doc.pdf_url, **outcome, "date": date.today().isoformat()}
    append_jsonl(_manifest_path(paths), row)


def _parse_row(line: bytes) -> dict | None:
    try:
        return json.loads(line)
    except ValueError:
        return None


def _read_manifest(paths: Paths) -> list[dict]:
    """Return the run log, removing any line that a short write cut off.

    Skipping a fragment is not enough: the next row appended would land on it and be lost.
    """
    path = _manifest_path(paths)
    data = path.read_bytes() if path.exists() else b""
    rows = [row for row in map(_parse_row, data.splitlines()) if row]
    if data and (len(rows) != data.count(b"\n") or not data.endswith(b"\n")):
        write_jsonl(path, rows)
    return rows


def _record_saved_pdfs(docs: list[ResolvedDoc], paths: Paths) -> None:
    """Add the manifest row a run missed if it was killed just after saving a PDF."""
    recorded = {row["id"] for row in _read_manifest(paths) if "sha256" in row}
    for doc in docs:
        pdf = _pdf_path(paths, doc)
        if doc.id not in recorded and pdf.exists():
            data = pdf.read_bytes()
            _log_fetch(paths, doc, sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))


def _tally_fetch(
    future: Future, doc: ResolvedDoc, paths: Paths, summary: FetchSummary, log: Log
) -> None:
    try:
        sha256, size = future.result()
    except HostPaused:
        summary.deferred += 1
    except Exception as error:
        summary.failed += 1
        reason = _reason(error)
        _log_fetch(paths, doc, error=reason)
        log(f"failed {doc.id}: {reason}")
    else:
        summary.fetched += 1
        _log_fetch(paths, doc, sha256=sha256, bytes=size)


@contextmanager
def fetch_lock(paths: Paths) -> Iterator[None]:
    """Hold the PDF cache for one run, raising FetchBusy if another run already holds it.

    The system drops a flock when its process ends, so even a kill leaves nothing to clean up.
    """
    paths.cache_papers.mkdir(parents=True, exist_ok=True)
    directory = open_directory(paths.cache_papers)
    try:
        try:
            lock(directory, blocking=False)
        except BlockingIOError:
            raise FetchBusy("another run is active") from None
        yield
    finally:
        os.close(directory)


def fetch_all(
    client: httpx.Client, limit: int | None = None, workers: int = 4, log: Log = _silent
) -> FetchSummary:
    """Download every open PDF not yet held. A failed doc is tried again on the next run.

    Raises FetchBusy while another run is fetching into this cache.
    """
    paths = get_paths()
    with fetch_lock(paths):
        return _fetch_pending(client, paths, limit, workers, log)


def _fetch_pending(
    client: httpx.Client, paths: Paths, limit: int | None, workers: int, log: Log
) -> FetchSummary:
    docs = read_jsonl(paths.catalog_papers, ResolvedDoc)
    docs = [doc for doc in docs if doc.is_oa and doc.pdf_url]
    _record_saved_pdfs(docs, paths)
    # The cache is git-ignored, so on a fresh clone the text alone marks a doc as finished.
    pending = [
        doc
        for doc in docs
        if not (_pdf_path(paths, doc).exists() or _text_path(paths, doc).exists())
    ]

    pauses = HostPauses()
    summary = FetchSummary(skipped=len(docs) - len(pending), paused=pauses.hosts)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(_download, client, doc.pdf_url, _pdf_path(paths, doc), pauses): doc
            for doc in pending[:limit]
        }
        try:
            for future in as_completed(futures):
                _tally_fetch(future, futures[future], paths, summary, log)
        except BaseException:
            # Otherwise the pool works through its whole queue before the interrupt lands.
            pool.shutdown(wait=False, cancel_futures=True)
            raise
    return summary


def _run_pdftotext(pdf: Path) -> str:
    """Return a PDF's text. The path is a plain argument, so no shell ever parses it."""
    command = ["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"]
    result = subprocess.run(command, capture_output=True, check=True, timeout=PDFTOTEXT_TIMEOUT_SEC)
    return result.stdout.decode("utf-8", errors="replace")


def split_pages(text: str) -> list[str]:
    """Split on the form feed that ends each page. A blank page keeps its place."""
    pages = text.split("\f")
    if not pages[-1].strip():
        pages.pop()
    return pages


def _fingerprint(line: str) -> str | None:
    """Mask numbers so that `Page 3` matches `Page 4`. Returns None for a row of figures."""
    if len(re.findall(r"\d+", line)) > 1 and not any(char.isalpha() for char in line):
        return None
    return re.sub(r"\d+", "#", " ".join(line.split()))


def _edge_indexes(lines: list[str]) -> set[int]:
    filled = [index for index, line in enumerate(lines) if line.strip()]
    return set(filled[:EDGE_LINES] + filled[-EDGE_LINES:])


def _strip_repeated_lines(pages: list[list[str]]) -> list[list[str]]:
    edges = [_edge_indexes(lines) for lines in pages]
    seen: Counter[str | None] = Counter()
    for lines, indexes in zip(pages, edges, strict=True):
        seen.update({_fingerprint(lines[index]) for index in indexes})
    del seen[None]
    bar = max(MIN_REPEATS, REPEAT_SHARE * len(pages))
    return [
        [
            line
            for index, line in enumerate(lines)
            if index not in indexes or seen[_fingerprint(line)] < bar
        ]
        for lines, indexes in zip(pages, edges, strict=True)
    ]


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip())


def _gap_ends(line: str) -> list[int]:
    return [match.end() for match in _COLUMN_GAP.finditer(line)]


def _gutter(lines: list[str]) -> int | None:
    """Return where a page's second column starts, or None for a page of one column.

    Only gaps inside a row count, because display equations can share an indent on any page.
    """
    starts = Counter(end for line in lines for end in _gap_ends(line) if end >= MIN_COLUMN_WIDTH)
    gutter, rows = max(starts.items(), key=lambda item: item[1], default=(None, 0))
    return gutter if rows >= MIN_GUTTER_ROWS else None


def _continues(line: str, next_line: str, gutter: int | None) -> bool:
    """Tell whether a word broken at the end of `line` can go on at the start of `next_line`.

    pdftotext -layout prints columns side by side, so the next row usually starts in another
    column. Two checks are needed. Baselines that do not line up give each column rows of its
    own, which only the start positions show. Columns can also end up a single space apart,
    which only the page's gutter shows.
    """
    indent = _indent(next_line)
    starts_below = abs(max(_gap_ends(line), default=_indent(line)) - indent) < MIN_COLUMN_WIDTH
    same_side = gutter is None or (len(line) > gutter) == (indent >= gutter)
    return starts_below and same_side


def _rejoin_hyphens(lines: list[str]) -> str:
    gutter = _gutter(lines)
    page = "\n".join(lines)

    def rejoin(match: re.Match[str]) -> str:
        row = page.count("\n", 0, match.start())
        return "" if _continues(lines[row], lines[row + 1], gutter) else match[0]

    return _HYPHEN_BREAK.sub(rejoin, page)


def clean_pages(pages: list[str]) -> list[str]:
    """Drop repeated heads and footers, rejoin hyphenated words and tidy whitespace.

    PDF text is untrusted, so anything shaped like a page marker loses its comment syntax.
    """
    rows = _strip_repeated_lines([[line.rstrip() for line in page.splitlines()] for page in pages])
    cleaned = []
    for lines in rows:
        page = _MARKER_LOOKALIKE.sub(lambda run: run[1] or run[0], _rejoin_hyphens(lines))
        cleaned.append(_BLANK_RUN.sub("\n\n", page).strip("\n"))
    return cleaned


def has_text_layer(cleaned: list[str], page_count: int) -> bool:
    """Whether cleaned pages hold enough readable words to stand in for the document.

    Count after cleaning, because a stamp repeated on every page of a scan is not a text layer,
    and count readable words, because a substituted font yields tokens that are not words.
    """
    tokens = [token for page in cleaned for token in page.split()]
    if len(tokens) < MIN_WORDS_PER_PAGE * max(page_count, 1):
        return False
    readable = sum(bool(_READABLE_TOKEN.fullmatch(token)) for token in tokens)
    return readable >= MIN_READABLE_SHARE * len(tokens)


def _run_ocr(pdf: Path) -> list[str]:
    """Render each page with pdftoppm and read it with tesseract, one string per page.

    Paths are plain arguments, so no shell parses them. Images live in a temporary folder.
    """
    with tempfile.TemporaryDirectory(prefix="kb-ocr-") as folder:
        prefix = Path(folder) / "page"
        render = ["pdftoppm", "-r", str(OCR_DPI), "-gray", "-png", str(pdf), str(prefix)]
        subprocess.run(render, capture_output=True, check=True, timeout=PDFTOTEXT_TIMEOUT_SEC)
        images = sorted(
            Path(folder).glob("page-*.png"),
            key=lambda image: int(_PAGE_IMAGE_NUMBER.search(image.stem)[1]),
        )
        pages = []
        for image in images:
            read = ["tesseract", str(image), "-", "-l", "eng"]
            result = subprocess.run(
                read, capture_output=True, check=True, timeout=OCR_PAGE_TIMEOUT_SEC
            )
            pages.append(result.stdout.decode("utf-8", errors="replace"))
    return pages


def _write_text(doc: ResolvedDoc, paths: Paths, pages: list[str], ocr: bool) -> bool:
    """Write the doc's text file from raw pages. Returns False if they hold no usable text."""
    cleaned = clean_pages(pages)
    if not has_text_layer(cleaned, len(pages)):
        return False
    numbered = enumerate(cleaned, start=1)
    body = "\n\n".join(f"<!-- page {number} -->\n{page}" for number, page in numbered)
    meta = {"id": doc.id, "title": doc.title, "pages": len(pages)}
    if ocr:
        meta["ocr"] = "tesseract"
    write_note(_text_path(paths, doc), meta, body)
    return True


def _extract(doc: ResolvedDoc, paths: Paths, ocr: bool = False) -> bool:
    """Write the doc's text file. Returns False if the PDF has no usable text.

    The text layer always goes first, so OCR never replaces text the PDF already holds.
    """
    pdf = _pdf_path(paths, doc)
    if _write_text(doc, paths, split_pages(_run_pdftotext(pdf)), ocr=False):
        return True
    return ocr and _write_text(doc, paths, _run_ocr(pdf), ocr=True)


def extract_all(limit: int | None = None, log: Log = _silent, ocr: bool = False) -> ExtractSummary:
    """Convert held PDFs to text. A doc with text is finished.

    A doc flagged for OCR is finished too, unless `ocr` asks to read its rendered pages.
    """
    paths = get_paths()
    catalog = _read_catalog(paths)
    summary = ExtractSummary()
    pending = []
    for doc in catalog.values():
        if _text_path(paths, doc).exists() or (doc.needs_ocr and not ocr):
            summary.skipped += 1
        elif _pdf_path(paths, doc).exists():
            pending.append(doc)

    for doc in pending[:limit]:
        try:
            has_text = _extract(doc, paths, ocr=doc.needs_ocr)
        except Exception as error:
            summary.failed += 1
            log(f"failed {doc.id}: {_reason(error)}")
            continue
        if has_text:
            summary.extracted += 1
            if doc.needs_ocr:
                doc.needs_ocr = False
                _write_catalog(paths, catalog)
        else:
            summary.needs_ocr += 1
            log(f"needs-ocr {doc.id}")
            doc.needs_ocr = True
            _write_catalog(paths, catalog)
    return summary


def status_counts() -> dict[str, int]:
    """Count docs by state. No full text means resolved with no PDF to fetch and no text."""
    paths = get_paths()
    docs = read_jsonl(paths.catalog_papers, ResolvedDoc)
    extracted = {doc.id for doc in docs if _text_path(paths, doc).exists()}
    return {
        "docs": len(docs),
        "resolved": sum(doc.resolved for doc in docs),
        "open access": sum(doc.is_oa for doc in docs),
        "downloaded": sum(_pdf_path(paths, doc).exists() for doc in docs),
        "extracted": len(extracted),
        "needs ocr": sum(doc.needs_ocr for doc in docs),
        "no full text": sum(
            doc.resolved and not doc.pdf_url and doc.id not in extracted for doc in docs
        ),
    }
