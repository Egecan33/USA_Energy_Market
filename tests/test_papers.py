"""Tests for papers and reports: resolution, PDF fetching, text extraction and the CLI."""

import gzip
import hashlib
import json
import random
import re
import shutil
import subprocess
import sys
import threading
import time
import tracemalloc
from datetime import UTC, date, datetime, timedelta
from email.utils import format_datetime
from pathlib import Path

import httpx
import pytest
import respx
import yaml
from typer.testing import CliRunner

from kb import papers
from kb.commands import papers as papers_commands
from kb.config import get_paths
from kb.http import make_client
from kb.io import read_jsonl, read_jsonl_dicts, write_jsonl
from kb.mined import DocumentView
from kb.notes import read_note
from kb.registry import PaperEntry, ReportEntry

FIXTURES = Path(__file__).parent / "fixtures" / "papers"
OPENALEX = "https://api.openalex.org/works"
CROSSREF = "https://api.crossref.org/works"

GOLD_DOI = "10.3390/en13092286"
GOLD_PDF = "https://www.mdpi.com/1996-1073/13/9/2286/pdf?version=1589352504"
CLOSED_DOI = "10.1146/annurev-economics-080614-115630"
NO_PDF_DOI = "10.1371/journal.pone.0000308"
JOSKOW_DOI = "10.1016/j.jup.2007.10.003"
JOSKOW_TITLE = "Capacity payments in imperfect electricity markets: Need and design"
# Scores 90.2 against a different 2008 paper in the Crossref fixture, and 86.2 against its own.
JOSKOW_SHORT_TITLE = "Capacity payments in imperfect electricity markets"

GOLD = PaperEntry(id="aleksiejuk2020net", title="Net-metering compared", doi=GOLD_DOI)
CLOSED = PaperEntry(
    id="borenstein2015us",
    title="The US Electricity Industry After 20 Years of Restructuring",
    doi=CLOSED_DOI,
)
PDF_BYTES = (FIXTURES / "sample.pdf").read_bytes()
PDF_URL = "https://files.example/a.pdf"
LONE_SURROGATE = "\ud83d"
OLD_ROW = b'{"id": "old", "url": "https://x.example/o.pdf", "error": "HTTP 403"}'
BROKEN_PROSE = ["the price paid across the whole market for electri-", "city rises"]
JOINED_PROSE = "the price paid across the whole market for electricity rises"
# Rows as pdftotext -layout prints them, with the second column starting at character 38.
TWO_COLUMN_ROWS = [
    "The market clears at the price       Scarcity pricing sets the",
    "that balances supply and demand      price when the system is",
    "across every node of the network     short of operating reserves",
]
HOLD_THE_FETCH_LOCK = """
import time
from kb import papers
from kb.config import get_paths
with papers.fetch_lock(get_paths()):
    print("held", flush=True)
    time.sleep(60)
"""

JOSKOW = PaperEntry(id="joskow2008capacity", title=JOSKOW_TITLE, authors=["Paul L. Joskow"])
REPORT = ReportEntry(
    id="lbnl-2025-queued-up",
    title="Queued Up",
    publisher="Lawrence Berkeley National Laboratory",
    year=2025,
    pdf_url="https://emp.lbl.gov/queued-up.pdf",
)


def load(name: str) -> dict:
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))


def crossref_items(*items: dict) -> dict:
    return {"status": "ok", "message": {"items": list(items)}}


def crossref_item(title: str, doi: str = GOLD_DOI, **fields) -> dict:
    return {"DOI": doi, "title": [title], **fields}


def unframed(body: bytes) -> httpx.Response:
    """A body with no Content-Length, whose only end is the server closing the connection."""
    return httpx.Response(200, content=iter([body]))


def interrupt(_request: httpx.Request) -> None:
    """Stand in for a kill: unlike an HTTP failure, this is not an item a batch can skip."""
    raise KeyboardInterrupt


def write_registry(paper_entries=(), report_entries=()) -> None:
    registry = get_paths().registry
    registry.mkdir(parents=True, exist_ok=True)
    (registry / "papers.yaml").write_text(
        yaml.safe_dump({"papers": [entry.model_dump() for entry in paper_entries]}),
        encoding="utf-8",
    )
    (registry / "reports.yaml").write_text(
        yaml.safe_dump({"reports": [entry.model_dump() for entry in report_entries]}),
        encoding="utf-8",
    )


def catalog() -> dict[str, papers.ResolvedDoc]:
    rows = read_jsonl(get_paths().catalog_papers, papers.ResolvedDoc)
    assert len(rows) == len({row.id for row in rows}), "one row per doc"
    return {row.id: row for row in rows}


def open_doc(doc_id: str = "a", url: str = PDF_URL, **fields) -> papers.ResolvedDoc:
    return papers.ResolvedDoc(
        id=doc_id, kind="paper", title=f"Title {doc_id}", is_oa=True, pdf_url=url, **fields
    )


def write_catalog(*docs: papers.ResolvedDoc) -> None:
    write_jsonl(get_paths().catalog_papers, docs)


def pdf_path(doc_id: str = "a") -> Path:
    return get_paths().cache_papers / f"{doc_id}.pdf"


def text_path(doc_id: str = "a") -> Path:
    return get_paths().text_papers / f"{doc_id}.md"


def manifest() -> list[dict]:
    return read_jsonl_dicts(get_paths().manifests / "papers.jsonl")


def write_manifest(raw: bytes) -> None:
    path = get_paths().manifests / "papers.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def cached_files() -> list[str]:
    return sorted(path.name for path in get_paths().cache_papers.iterdir())


def hold_pdf(doc_id: str = "a", source: str = "sample.pdf") -> None:
    pdf_path(doc_id).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(FIXTURES / source, pdf_path(doc_id))


def fake_pdftotext(monkeypatch, *outputs: str) -> list:
    """Replace the binary. Each call returns the next output, and the commands are recorded."""
    calls = []
    remaining = iter(outputs)

    def run(command, **options):
        calls.append((command, options))
        stdout = next(remaining).encode("utf-8")
        return subprocess.CompletedProcess(command, 0, stdout=stdout, stderr=b"")

    monkeypatch.setattr("subprocess.run", run)
    return calls


def prose(word: str, count: int = 60) -> str:
    """A page of `count` words, kept on one line and unique to `word`."""
    return " ".join([word] * count)


def markers(body: str) -> list[str]:
    return re.findall(r"<!-- page (\d+) -->", body)


needs_poppler = pytest.mark.skipif(shutil.which("pdftotext") is None, reason="needs poppler")


@pytest.fixture(autouse=True)
def kb_root(tmp_path, monkeypatch):
    """Point every path at a temp tree and remove the politeness delay."""
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    monkeypatch.setattr("kb.http.MIN_HOST_INTERVAL_SEC", 0)
    return tmp_path


@pytest.fixture(autouse=True)
def sleeps(monkeypatch) -> list[float]:
    """Record every sleep instead of waiting, so a test can prove none happened."""
    recorded: list[float] = []
    monkeypatch.setattr("time.sleep", recorded.append)
    return recorded


@pytest.fixture
def api():
    with respx.mock(assert_all_called=False) as router:
        yield router


@pytest.fixture
def client(api):
    with make_client() as http:
        yield http


# Abstracts and DOIs


def test_abstract_is_rebuilt_in_position_order():
    index = {"sat": [2], "the": [0, 4], "cat": [1], "on": [3], "mat": [5]}
    assert papers.rebuild_abstract(index) == "the cat sat on the mat"


@pytest.mark.parametrize("index", [None, {}])
def test_work_without_an_abstract_index_has_no_abstract(index):
    assert papers.rebuild_abstract(index) is None


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("10.3390/EN13092286", "10.3390/en13092286"),
        ("https://doi.org/10.3390/en13092286", "10.3390/en13092286"),
        ("http://dx.doi.org/10.3390/en13092286", "10.3390/en13092286"),
        ("doi:10.3390/en13092286", "10.3390/en13092286"),
        ("  10.3390/en13092286 ", "10.3390/en13092286"),
        ("", None),
        ("   ", None),
        (None, None),
    ],
)
def test_doi_spellings_reduce_to_the_bare_form(raw, expected):
    assert papers.normalize_doi(raw) == expected


# Lookup by DOI


def test_doi_lookup_captures_the_work(api, client):
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))

    doc = papers.resolve_paper(client, GOLD)

    assert doc.id == "aleksiejuk2020net"
    assert doc.kind == "paper"
    assert doc.resolved
    assert doc.openalex_id == "W3022728212"
    assert doc.doi == GOLD_DOI
    assert doc.title.startswith("Net-Metering Compared to Battery-Based Electricity Storage")
    assert doc.authors[:2] == ["Joanna Aleksiejuk-Gawron", "Saulė Milčiuvienė"]
    assert len(doc.authors) == 7
    assert doc.year == 2020
    assert doc.venue == "Energies"
    assert doc.cited_by_count == 12
    assert doc.is_oa is True
    assert doc.pdf_url == GOLD_PDF
    assert doc.abstract.startswith("Further increases in the number of photovoltaic installations")
    assert doc.abstract.endswith("decrease in the installation price for batteries is required.")


def test_registry_doi_spelling_does_not_reach_the_request(api, client):
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    entry = PaperEntry(id="a", title="A", doi="https://doi.org/10.3390/EN13092286")

    assert papers.resolve_paper(client, entry).resolved
    assert route.call_count == 1


def test_reserved_doi_characters_stay_in_the_path(api, client):
    doi = "10.1002/(sici)1099-1255(199601)11:1<1::aid-jae1>3.0.co;2-#"
    route = api.get(host="api.openalex.org").respond(json=load("openalex_gold_pdf"))

    papers.resolve_paper(client, PaperEntry(id="a", title="A", doi=doi))

    url = route.calls.last.request.url
    assert url.path == f"/works/doi:{doi}"
    assert url.query == b""


def test_sparse_work_falls_back_to_the_registry(api, client):
    work = {"id": "https://openalex.org/W1", "doi": None, "title": None, "authorships": []}
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=work)
    entry = PaperEntry(
        id="a",
        title="Curated title",
        authors=["Jane Doe"],
        year=1999,
        venue="Curated",
        doi=GOLD_DOI,
    )

    doc = papers.resolve_paper(client, entry)

    assert doc.resolved
    assert doc.doi == GOLD_DOI
    assert doc.title == "Curated title"
    assert doc.authors == ["Jane Doe"]
    assert doc.year == 1999
    assert doc.venue == "Curated"
    assert doc.is_oa is False
    assert doc.abstract is None


def test_markup_is_removed_from_titles(api, client):
    work = load("openalex_closed_no_abstract")
    work["title"] = "Pricing <i>CO<sub>2</sub></i> &amp; gas"
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=work)

    assert papers.resolve_paper(client, GOLD).title == "Pricing CO2 & gas"


def test_a_comparison_in_a_title_is_kept(api, client):
    work = load("openalex_closed_no_abstract")
    work["title"] = "Prices at p<0.05 and load>5 GW"
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=work)

    assert papers.resolve_paper(client, GOLD).title == "Prices at p<0.05 and load>5 GW"


def test_a_title_of_unclosed_brackets_resolves_quickly(api, client):
    work = load("openalex_closed_no_abstract")
    work["title"] = "<" * 200_000
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=work)

    started = time.perf_counter()
    papers.resolve_paper(client, GOLD)

    assert time.perf_counter() - started < 2


# Choosing the PDF, and paywalls


def test_paywalled_work_keeps_its_abstract_and_gets_no_pdf(api, client):
    # The fixture is a closed work whose secondary location lists an NBER PDF with is_oa false.
    api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))

    doc = papers.resolve_paper(client, CLOSED)

    assert doc.resolved
    assert doc.is_oa is False
    assert doc.pdf_url is None
    assert doc.abstract.startswith("Electricity restructuring in the 1990s ended the era")


def test_open_work_without_a_pdf_link_records_none(api, client):
    # oa_url here is only the DOI landing page.
    api.get(f"{OPENALEX}/doi:{NO_PDF_DOI}").respond(json=load("openalex_gold_no_pdf"))
    entry = PaperEntry(id="piwowar2007sharing", title="Sharing data", doi=NO_PDF_DOI)

    doc = papers.resolve_paper(client, entry)

    assert doc.is_oa is True
    assert doc.pdf_url is None
    assert doc.abstract.startswith("BACKGROUND: Sharing research data provides benefit")


def test_pdf_on_a_secondary_open_location_is_used(api, client):
    work = load("openalex_gold_no_pdf")
    work["locations"] = [
        {"is_oa": False, "pdf_url": "https://paywall.example/closed.pdf"},
        {"is_oa": True, "pdf_url": None},
        {"is_oa": True, "pdf_url": "https://repo.example/open.pdf"},
    ]
    api.get(f"{OPENALEX}/doi:{NO_PDF_DOI}").respond(json=work)

    doc = papers.resolve_paper(client, PaperEntry(id="a", title="A", doi=NO_PDF_DOI))

    assert doc.pdf_url == "https://repo.example/open.pdf"


def test_closed_work_ignores_a_location_flagged_open(api, client):
    work = load("openalex_closed_no_abstract")
    work["locations"] = [{"is_oa": True, "pdf_url": "https://paywall.example/closed.pdf"}]
    api.get(f"{OPENALEX}/doi:{JOSKOW_DOI}").respond(json=work)

    doc = papers.resolve_paper(client, PaperEntry(id="a", title="A", doi=JOSKOW_DOI))

    assert doc.pdf_url is None


# Falling back to Crossref


def test_no_doi_finds_one_through_crossref(api, client):
    crossref = api.get(CROSSREF).respond(json=load("crossref_capacity_payments"))
    openalex = api.get(f"{OPENALEX}/doi:{JOSKOW_DOI}").respond(
        json=load("openalex_closed_no_abstract")
    )

    doc = papers.resolve_paper(client, JOSKOW)

    assert doc.resolved
    assert doc.doi == JOSKOW_DOI
    assert doc.openalex_id == "W2018248975"
    assert doc.venue == "Utilities Policy"
    assert doc.abstract is None
    assert openalex.call_count == 1
    params = crossref.calls.last.request.url.params
    assert params["query.bibliographic"] == JOSKOW_TITLE
    assert params["rows"] == "5"


def test_doi_unknown_to_openalex_falls_back_to_the_title(api, client):
    typo = "10.1016/j.jup.2007.10.999"
    api.get(f"{OPENALEX}/doi:{typo}").respond(404, html="<title>404 Not Found</title>")
    api.get(CROSSREF).respond(json=load("crossref_capacity_payments"))
    api.get(f"{OPENALEX}/doi:{JOSKOW_DOI}").respond(json=load("openalex_closed_no_abstract"))
    entry = JOSKOW.model_copy(update={"doi": typo})

    doc = papers.resolve_paper(client, entry)

    assert doc.resolved
    assert doc.doi == JOSKOW_DOI


def test_doi_unknown_everywhere_stays_unresolved_and_keeps_the_doi(api, client):
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(404, html="<title>404</title>")
    api.get(CROSSREF).respond(json=crossref_items(crossref_item(GOLD.title, doi=GOLD_DOI)))

    doc = papers.resolve_paper(client, GOLD)

    assert not doc.resolved
    assert doc.doi == GOLD_DOI
    assert route.call_count == 1


def test_wrong_title_is_rejected_and_openalex_is_not_called(api, client):
    api.get(CROSSREF).respond(json=load("crossref_capacity_payments"))
    entry = PaperEntry(
        id="schweppe1988spot", title="Spot Pricing of Electricity", authors=["Fred Schweppe"]
    )

    doc = papers.resolve_paper(client, entry)

    assert not doc.resolved
    assert doc.openalex_id is None
    assert doc.doi is None
    assert doc.title == "Spot Pricing of Electricity"
    assert doc.authors == ["Fred Schweppe"]


def test_title_above_the_bar_by_a_different_author_is_rejected(api, client):
    api.get(CROSSREF).respond(json=load("crossref_capacity_payments"))
    entry = PaperEntry(id="a", title=JOSKOW_SHORT_TITLE, authors=["Paul L. Joskow"])

    assert not papers.resolve_paper(client, entry).resolved


def test_title_above_the_bar_is_accepted_when_no_authors_are_curated(api, client):
    api.get(CROSSREF).respond(json=load("crossref_capacity_payments"))
    other = "10.1016/j.jup.2008.01.006"
    api.get(f"{OPENALEX}/doi:{other}").respond(json=load("openalex_closed_no_abstract"))

    doc = papers.resolve_paper(client, PaperEntry(id="a", title=JOSKOW_SHORT_TITLE))

    assert doc.resolved


@pytest.mark.parametrize(
    ("candidate", "accepted"),
    [
        ("abcdefghij", True),  # 100
        ("abcdefghix", True),  # exactly 90: one substitution in ten characters
        ("abcdefgh", False),  # 88.9: two characters of ten dropped
    ],
)
def test_title_score_bar_is_ninety(api, client, candidate, accepted):
    api.get(CROSSREF).respond(json=crossref_items(crossref_item(candidate)))
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))

    doc = papers.resolve_paper(client, PaperEntry(id="a", title="abcdefghij"))

    assert doc.resolved is accepted


@pytest.mark.parametrize("best_comes_first", [True, False])
def test_best_scoring_candidate_wins(api, client, best_comes_first):
    best = crossref_item("Scarcity pricing in thin markets evidence from auctions", doi=GOLD_DOI)
    near = crossref_item("Scarcity pricing in thin markets evidence from auction", doi="10.1/near")
    candidates = [best, near] if best_comes_first else [near, best]
    api.get(CROSSREF).respond(json=crossref_items(*candidates))
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    entry = PaperEntry(id="a", title="Scarcity Pricing in Thin Markets: Evidence From Auctions")

    assert papers.resolve_paper(client, entry).resolved
    assert route.call_count == 1


def test_same_title_from_a_reviewer_loses_to_the_real_authors(api, client):
    title = "Spot Pricing of Electricity"
    review = crossref_item(title, doi="10.1/review", author=[{"family": "Reviewer"}])
    book = crossref_item(title, doi=GOLD_DOI, author=[{"given": "F.", "family": "Schweppe"}])
    api.get(CROSSREF).respond(json=crossref_items(review, book))
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    entry = PaperEntry(id="a", title=title, authors=["Fred C. Schweppe", "Michael Caramanis"])

    assert papers.resolve_paper(client, entry).resolved
    assert route.call_count == 1


@pytest.mark.parametrize(
    ("registry_name", "family"),
    [
        ("Vincent Larivière", "Lariviere"),
        ("Jan van der Berg", "van der Berg"),
        ("Doe, J.", "Doe"),
    ],
)
def test_author_spelling_differences_still_agree(api, client, registry_name, family):
    author = [{"given": "X", "family": family}]
    api.get(CROSSREF).respond(json=crossref_items(crossref_item("Some title", author=author)))
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    entry = PaperEntry(id="a", title="Some title", authors=[registry_name])

    assert papers.resolve_paper(client, entry).resolved


def test_candidate_with_only_an_organization_author_is_judged_on_its_title(api, client):
    author = [{"name": "Lawrence Berkeley National Laboratory", "sequence": "first"}]
    api.get(CROSSREF).respond(json=crossref_items(crossref_item("Queued Up", author=author)))
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    entry = PaperEntry(id="a", title="Queued Up", authors=["Joseph Rand"])

    assert papers.resolve_paper(client, entry).resolved


@pytest.mark.parametrize(
    "candidate",
    [
        "SCARCITY PRICING: THIN MARKETS, RECONSIDERED",
        "<scp>Scarcity</scp> <scp>Pricing</scp> <i>Thin</i> <i>Markets</i> Reconsidered",
    ],
)
def test_case_punctuation_and_markup_do_not_lower_the_score(api, client, candidate):
    api.get(CROSSREF).respond(json=crossref_items(crossref_item(candidate)))
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    entry = PaperEntry(id="a", title="Scarcity pricing thin markets reconsidered")

    assert papers.resolve_paper(client, entry).resolved


def test_crossref_item_without_a_title_is_ignored(api, client):
    api.get(CROSSREF).respond(
        json=crossref_items({"DOI": "10.1/untitled"}, {"DOI": "10.1/empty", "title": []})
    )

    assert not papers.resolve_paper(client, PaperEntry(id="a", title="Anything")).resolved


def test_lookups_carry_no_contact_details(api, client):
    crossref = api.get(CROSSREF).respond(json=load("crossref_capacity_payments"))
    openalex = api.get(f"{OPENALEX}/doi:{JOSKOW_DOI}").respond(
        json=load("openalex_closed_no_abstract")
    )

    papers.resolve_paper(client, JOSKOW)

    for route in (crossref, openalex):
        request = route.calls.last.request
        assert "mailto" not in str(request.url)
        assert "@" not in str(request.url)
        assert "@" not in request.headers["user-agent"]


# Long Retry-After


@pytest.mark.parametrize("retry_after", ["61", "29465"])
def test_long_retry_after_is_never_waited_out(api, client, sleeps, retry_after):
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(
        429, headers={"retry-after": retry_after, "x-ratelimit-cost-required-usd": "0.001"}
    )

    with pytest.raises(papers.HostPaused) as caught:
        papers.resolve_paper(client, GOLD)

    assert caught.value.host == "api.openalex.org"
    assert caught.value.retry_after == float(retry_after)
    assert route.call_count == 1
    assert sleeps == []


def test_retry_after_given_as_a_date_counts(api, client, sleeps):
    later = format_datetime(datetime.now(UTC) + timedelta(hours=8), usegmt=True)
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(429, headers={"retry-after": later})

    with pytest.raises(papers.HostPaused) as caught:
        papers.resolve_paper(client, GOLD)

    assert caught.value.retry_after == pytest.approx(8 * 3600, abs=60)
    assert route.call_count == 1
    assert sleeps == []


def test_paused_host_gets_no_more_calls_this_run(api, client):
    first = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(429, headers={"retry-after": "30000"})
    second = api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))
    pauses = papers.HostPauses()

    with pytest.raises(papers.HostPaused):
        papers.resolve_paper(client, GOLD, pauses)
    with pytest.raises(papers.HostPaused):
        papers.resolve_paper(client, CLOSED, pauses)

    assert first.call_count == 1
    assert second.call_count == 0
    assert pauses.hosts == {"api.openalex.org": 30000}


@pytest.mark.parametrize(
    "headers", [{"retry-after": "60"}, {"retry-after": "soon"}, {"retry-after": "0"}, {}]
)
def test_short_or_unknown_retry_after_is_retried(api, client, headers):
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").mock(
        side_effect=[
            httpx.Response(429, headers=headers),
            httpx.Response(200, json=load("openalex_gold_pdf")),
        ]
    )

    assert papers.resolve_paper(client, GOLD).resolved
    assert route.call_count == 2


def test_retry_after_on_a_server_error_does_not_pause(api, client):
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").mock(
        side_effect=[
            httpx.Response(503, headers={"retry-after": "30000"}),
            httpx.Response(200, json=load("openalex_gold_pdf")),
        ]
    )

    assert papers.resolve_paper(client, GOLD).resolved
    assert route.call_count == 2


# Reports


def test_report_uses_its_pdf_url_with_no_lookup():
    doc = papers.report_doc(REPORT)

    assert doc.id == "lbnl-2025-queued-up"
    assert doc.kind == "report"
    assert doc.resolved
    assert doc.title == "Queued Up"
    assert doc.year == 2025
    assert doc.venue == "Lawrence Berkeley National Laboratory"
    assert doc.is_oa is True
    assert doc.pdf_url == "https://emp.lbl.gov/queued-up.pdf"


def test_report_without_a_pdf_url_is_not_open():
    doc = papers.report_doc(ReportEntry(id="r", title="R", publisher="P"))

    assert doc.resolved
    assert doc.is_oa is False
    assert doc.pdf_url is None


# Curated identity and targeted resolution


def curated_entry(**fields):
    return PaperEntry.model_validate(
        {
            "id": GOLD.id,
            "title": "Curated title",
            "authors": ["Correct Author"],
            "year": 2005,
            "venue": "Curated Journal",
            "doi": GOLD_DOI,
            "prefer_registry_metadata": True,
            **fields,
        }
    )


def test_opted_in_identity_overrides_bad_upstream_without_changing_acquisition(api, client):
    work = load("openalex_gold_pdf") | {
        "title": "WRONG TITLE*",
        "publication_year": 2003,
        "authorships": [{"author": {"display_name": "Correct Author Z"}}],
        "doi": "https://doi.org/10.1/wrong",
    }
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=work)
    curated = papers.resolve_paper(client, curated_entry())
    ordinary = papers.resolve_paper(client, curated_entry(prefer_registry_metadata=False))

    assert (curated.title, curated.authors, curated.year, curated.venue, curated.doi) == (
        "Curated title",
        ["Correct Author"],
        2005,
        "Curated Journal",
        GOLD_DOI,
    )
    assert (ordinary.title, ordinary.authors, ordinary.year, ordinary.doi) == (
        "WRONG TITLE*",
        ["Correct Author Z"],
        2003,
        "10.1/wrong",
    )
    for field in ("is_oa", "pdf_url", "abstract", "openalex_id", "cited_by_count", "resolved"):
        assert getattr(curated, field) == getattr(ordinary, field)
    assert curated.pdf_url == GOLD_PDF
    assert curated.openalex_id == "W3022728212"


def test_empty_curated_fields_leave_provider_values(api, client):
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    entry = curated_entry(title=" ", authors=[], year=None, venue=" ", doi=GOLD_DOI)
    doc = papers.resolve_paper(client, entry)
    ordinary = papers.resolve_paper(client, GOLD)
    assert (doc.title, doc.authors, doc.year, doc.venue) == (
        ordinary.title,
        ordinary.authors,
        ordinary.year,
        ordinary.venue,
    )


def test_targeted_curation_skips_network_and_other_papers_and_reports(client, api):
    write_registry([curated_entry(), CLOSED], [REPORT])
    bad = open_doc(
        GOLD.id,
        openalex_id="W3022728212",
        needs_ocr=True,
        authors=["Wrong Z"],
        year=2003,
        abstract="Original abstract",
        cited_by_count=88,
    )
    second = open_doc(CLOSED.id, openalex_id="W2")
    report = papers.report_doc(REPORT).model_copy(update={"title": "Old report"})
    write_catalog(bad, second, report)
    before = catalog()
    lines = []

    summary = papers.resolve_all(client, source_id=GOLD.id, log=lines.append)

    rows = catalog()
    assert rows[GOLD.id].title == "Curated title"
    assert rows[GOLD.id].authors == ["Correct Author"]
    assert rows[GOLD.id].year == 2005
    assert rows[GOLD.id].needs_ocr
    for field in ("is_oa", "pdf_url", "abstract", "openalex_id", "cited_by_count", "resolved"):
        assert getattr(rows[GOLD.id], field) == getattr(bad, field)
    assert rows[CLOSED.id] == before[CLOSED.id]
    assert rows[REPORT.id] == before[REPORT.id]
    assert (summary.skipped, summary.reports) == (1, 0)
    assert not api.calls
    assert len(lines) == 1 and "curated" in lines[0] and GOLD.id in lines[0]
    frozen = get_paths().catalog_papers.read_bytes()
    lines.clear()
    papers.resolve_all(client, source_id=GOLD.id, log=lines.append)
    assert get_paths().catalog_papers.read_bytes() == frozen
    assert not lines


@pytest.mark.parametrize("status", [200, 404, 503])
def test_targeted_curated_identity_survives_forced_and_failed_refresh(api, client, status):
    write_registry([curated_entry(), CLOSED], [REPORT])
    bad = open_doc(
        GOLD.id,
        openalex_id="W3022728212",
        needs_ocr=True,
        authors=["Wrong Z"],
        year=2003,
        abstract="Keep on failure",
        cited_by_count=88,
    )
    second = open_doc(CLOSED.id, openalex_id="W2")
    report = papers.report_doc(REPORT).model_copy(update={"title": "Old report"})
    write_catalog(bad, second, report)
    other = api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}")
    if status == 200:
        route.respond(json=load("openalex_gold_pdf"))
    else:
        route.respond(status)
    api.get(CROSSREF).respond(json=crossref_items())
    for _ in range(2):
        papers.resolve_all(client, force=True, source_id=GOLD.id)
        rows = catalog()
        doc = rows[GOLD.id]
        assert (doc.title, doc.authors, doc.year, doc.venue, doc.doi) == (
            "Curated title",
            ["Correct Author"],
            2005,
            "Curated Journal",
            GOLD_DOI,
        )
        assert doc.needs_ocr and doc.resolved
        assert rows[CLOSED.id] == second
        assert rows[REPORT.id] == report
        assert other.call_count == 0
        if status != 200:
            assert (doc.pdf_url, doc.abstract, doc.openalex_id, doc.cited_by_count) == (
                PDF_URL,
                "Keep on failure",
                "W3022728212",
                88,
            )
        else:
            assert doc.pdf_url == GOLD_PDF
            assert doc.openalex_id == "W3022728212"
            assert doc.abstract != "Keep on failure"


@pytest.mark.parametrize("existing", [False, True])
def test_unknown_resolution_id_fails_before_any_write_or_request(client, api, existing):
    write_registry([GOLD], [REPORT])
    if existing:
        write_catalog(open_doc(GOLD.id, openalex_id="W1"))
    path = get_paths().catalog_papers
    before = path.read_bytes() if path.exists() else None
    with pytest.raises(ValueError, match="Unknown document ID"):
        papers.resolve_all(client, source_id="missing")
    assert (path.read_bytes() if path.exists() else None) == before
    assert not api.calls


def test_targeting_a_report_refreshes_only_that_report(client, api):
    write_registry([GOLD], [REPORT])
    old_paper = open_doc(GOLD.id, openalex_id="W1")
    write_catalog(old_paper)
    done = papers.resolve_all(client, source_id=REPORT.id)
    assert catalog()[GOLD.id] == old_paper
    assert catalog()[REPORT.id].title == "Queued Up"
    assert (done.reports, done.resolved, done.skipped) == (1, 0, 0)
    assert not api.calls


# The resolve batch


def test_resolve_writes_one_row_per_doc(api, client):
    write_registry([GOLD, CLOSED], [REPORT])
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))

    summary = papers.resolve_all(client)

    rows = catalog()
    assert sorted(rows) == ["aleksiejuk2020net", "borenstein2015us", "lbnl-2025-queued-up"]
    assert rows["aleksiejuk2020net"].kind == "paper"
    assert rows["aleksiejuk2020net"].pdf_url == GOLD_PDF
    assert rows["lbnl-2025-queued-up"].kind == "report"
    assert rows["lbnl-2025-queued-up"].pdf_url == REPORT.pdf_url
    assert (summary.resolved, summary.unresolved, summary.failed) == (2, 0, 0)
    assert summary.reports == 1


def test_catalog_rows_are_sorted_so_reruns_diff_cleanly(api, client):
    write_registry([CLOSED, GOLD], [REPORT])
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))

    papers.resolve_all(client)

    assert list(catalog()) == sorted(catalog())


def test_rerun_skips_resolved_papers(api, client):
    write_registry([GOLD])
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    papers.resolve_all(client)

    summary = papers.resolve_all(client)

    assert route.call_count == 1
    assert (summary.resolved, summary.skipped) == (0, 1)


def test_force_looks_resolved_papers_up_again(api, client):
    write_registry([GOLD])
    fresher = load("openalex_gold_pdf") | {"cited_by_count": 99}
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").mock(
        side_effect=[
            httpx.Response(200, json=load("openalex_gold_pdf")),
            httpx.Response(200, json=fresher),
        ]
    )
    papers.resolve_all(client)

    summary = papers.resolve_all(client, force=True)

    assert route.call_count == 2
    assert summary.resolved == 1
    assert catalog()[GOLD.id].cited_by_count == 99


def test_unresolved_paper_is_kept_and_retried_next_run(api, client):
    write_registry([JOSKOW])
    api.get(CROSSREF).mock(
        side_effect=[
            httpx.Response(200, json=crossref_items()),
            httpx.Response(200, json=load("crossref_capacity_payments")),
        ]
    )
    api.get(f"{OPENALEX}/doi:{JOSKOW_DOI}").respond(json=load("openalex_closed_no_abstract"))
    lines: list[str] = []

    first = papers.resolve_all(client, log=lines.append)

    assert first.unresolved == 1
    assert lines == ["unresolved joskow2008capacity"]
    assert not catalog()[JOSKOW.id].resolved
    assert catalog()[JOSKOW.id].title == JOSKOW_TITLE

    second = papers.resolve_all(client)

    assert second.resolved == 1
    assert catalog()[JOSKOW.id].resolved


def test_failed_lookup_does_not_stop_the_batch(api, client):
    write_registry([GOLD, CLOSED])
    bad = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(503)
    api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))
    lines: list[str] = []

    summary = papers.resolve_all(client, log=lines.append)

    assert (summary.resolved, summary.failed) == (1, 1)
    assert lines == ["failed aleksiejuk2020net: HTTP 503"]
    assert catalog()[CLOSED.id].resolved
    assert not catalog()[GOLD.id].resolved

    bad.respond(json=load("openalex_gold_pdf"))
    assert papers.resolve_all(client).resolved == 1
    assert catalog()[GOLD.id].resolved


def test_malformed_payload_does_not_stop_the_batch(api, client):
    write_registry([GOLD, CLOSED])
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(200, text="<html>not json</html>")
    api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))

    summary = papers.resolve_all(client)

    assert (summary.resolved, summary.failed) == (1, 1)


def test_lone_surrogate_in_a_record_does_not_stop_the_batch(api, client):
    write_registry([GOLD, CLOSED])
    work = load("openalex_gold_pdf") | {"title": f"Solar {LONE_SURROGATE} panels"}
    # json.dumps escapes the surrogate as an API would. respond(json=...) could not encode it.
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(content=json.dumps(work))
    later = api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))

    summary = papers.resolve_all(client)

    assert (summary.resolved, summary.failed) == (2, 0)
    assert later.call_count == 1
    assert catalog()[GOLD.id].title == "Solar � panels"
    assert catalog()[CLOSED.id].resolved


@pytest.mark.parametrize(
    "fields",
    [
        {"title": "Solar \ude00 panels"},  # the low half of a pair, this time
        {"abstract_inverted_index": {f"bad{LONE_SURROGATE}word": [0]}},
        {"authorships": [{"author": {"display_name": f"Jo{LONE_SURROGATE}e"}}]},
        {"primary_location": {"source": {"display_name": f"Ener{LONE_SURROGATE}gies"}}},
        {"best_oa_location": {"is_oa": True, "pdf_url": f"https://a.example/{LONE_SURROGATE}.pdf"}},
        {"doi": f"https://doi.org/10.1/{LONE_SURROGATE}"},
        {"id": f"https://openalex.org/W{LONE_SURROGATE}"},
    ],
)
def test_no_field_can_carry_a_lone_surrogate_into_the_catalog(api, client, fields):
    write_registry([GOLD])
    work = load("openalex_gold_pdf") | fields
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(content=json.dumps(work))

    papers.resolve_all(client)

    assert "�" in get_paths().catalog_papers.read_text(encoding="utf-8")


def test_complete_emoji_in_a_record_is_kept(api, client):
    write_registry([GOLD])
    work = load("openalex_gold_pdf") | {"title": "Solar \U0001f600 panels"}
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(content=json.dumps(work))

    papers.resolve_all(client)

    assert catalog()[GOLD.id].title == "Solar \U0001f600 panels"


@pytest.mark.parametrize("status", [404, 503])
def test_forced_lookup_that_fails_keeps_the_good_row(api, client, status):
    write_registry([GOLD])
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    api.get(CROSSREF).respond(json=crossref_items())
    papers.resolve_all(client)

    route.respond(status, html="<title>gone</title>")
    papers.resolve_all(client, force=True)

    assert catalog()[GOLD.id].openalex_id == "W3022728212"
    assert catalog()[GOLD.id].pdf_url == GOLD_PDF


def test_ocr_flag_survives_a_forced_lookup(api, client):
    write_registry([GOLD])
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    papers.resolve_all(client)
    row = catalog()[GOLD.id]
    row.needs_ocr = True
    write_jsonl(get_paths().catalog_papers, [row])

    papers.resolve_all(client, force=True)

    assert catalog()[GOLD.id].needs_ocr


def test_changed_report_link_lands_on_the_next_run(client):
    write_registry([], [REPORT])
    papers.resolve_all(client)
    moved = REPORT.model_copy(update={"pdf_url": "https://emp.lbl.gov/moved.pdf"})
    write_registry([], [moved])

    papers.resolve_all(client)

    assert catalog()[REPORT.id].pdf_url == "https://emp.lbl.gov/moved.pdf"


def test_openalex_pause_ends_its_calls_and_is_reported(api, client, sleeps):
    write_registry([GOLD, CLOSED], [REPORT])
    first = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(429, headers={"retry-after": "30000"})
    second = api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))

    summary = papers.resolve_all(client)

    assert first.call_count == 1
    assert second.call_count == 0
    assert sleeps == []
    assert summary.paused == {"api.openalex.org": 30000}
    assert (summary.resolved, summary.failed, summary.deferred) == (0, 0, 2)
    assert sorted(catalog()) == sorted([GOLD.id, CLOSED.id, REPORT.id])
    assert not catalog()[GOLD.id].resolved


def test_paused_works_resolve_on_the_next_run(api, client):
    write_registry([GOLD])
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").mock(
        side_effect=[
            httpx.Response(429, headers={"retry-after": "30000"}),
            httpx.Response(200, json=load("openalex_gold_pdf")),
        ]
    )
    papers.resolve_all(client)

    summary = papers.resolve_all(client)

    assert route.call_count == 2
    assert summary.paused == {}
    assert catalog()[GOLD.id].resolved


def test_crossref_pause_leaves_doi_lookups_running(api, client):
    no_doi = PaperEntry(id="a", title="First without a DOI")
    also_no_doi = PaperEntry(id="b", title="Second without a DOI")
    write_registry([no_doi, also_no_doi, GOLD])
    crossref = api.get(CROSSREF).respond(429, headers={"retry-after": "30000"})
    openalex = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))

    summary = papers.resolve_all(client)

    assert crossref.call_count == 1
    assert openalex.call_count == 1
    assert summary.paused == {"api.crossref.org": 30000}
    assert (summary.resolved, summary.deferred) == (1, 2)


def test_killed_resolve_keeps_finished_work_and_resumes(api, client):
    write_registry([CLOSED, GOLD])
    done = api.get(f"{OPENALEX}/doi:{CLOSED_DOI}").respond(json=load("openalex_closed_abstract"))
    killed = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").mock(side_effect=interrupt)

    with pytest.raises(KeyboardInterrupt):
        papers.resolve_all(client)

    assert list(catalog()) == [CLOSED.id]

    killed.mock(side_effect=None, return_value=httpx.Response(200, json=load("openalex_gold_pdf")))
    summary = papers.resolve_all(client)

    assert done.call_count == 1
    assert (summary.resolved, summary.skipped) == (1, 1)
    assert sorted(catalog()) == sorted([CLOSED.id, GOLD.id])


# The fetch batch


def test_fetch_saves_the_pdf_and_records_it(api, client):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=PDF_BYTES, headers={"content-type": "application/pdf"})

    summary = papers.fetch_all(client)

    assert summary.fetched == 1
    assert pdf_path().read_bytes() == PDF_BYTES
    assert cached_files() == ["a.pdf"]
    assert manifest() == [
        {
            "id": "a",
            "url": PDF_URL,
            "sha256": hashlib.sha256(PDF_BYTES).hexdigest(),
            "bytes": len(PDF_BYTES),
            "date": date.today().isoformat(),
        }
    ]


def test_report_is_fetched_from_its_public_url(api, client):
    write_catalog(papers.report_doc(REPORT))
    api.get(REPORT.pdf_url).respond(content=PDF_BYTES)

    assert papers.fetch_all(client).fetched == 1
    assert pdf_path(REPORT.id).read_bytes() == PDF_BYTES


@pytest.mark.parametrize(
    "body",
    [
        b"<!doctype html><html><title>Sign in</title></html>",
        b"\n\n<html>%PDF</html>",
        b"%PD",
        b"",
    ],
)
def test_response_that_is_not_a_pdf_is_rejected(api, client, body):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=body, headers={"content-type": "application/pdf"})
    lines: list[str] = []

    summary = papers.fetch_all(client, log=lines.append)

    assert (summary.fetched, summary.failed) == (0, 1)
    assert lines == ["failed a: not a PDF"]
    assert cached_files() == []
    assert manifest() == [
        {"id": "a", "url": PDF_URL, "date": date.today().isoformat(), "error": "not a PDF"}
    ]


def test_cut_off_download_is_rejected_and_tried_again(api, client):
    write_catalog(open_doc())
    route = api.get(PDF_URL).mock(side_effect=lambda _: unframed(PDF_BYTES[:-100]))
    lines: list[str] = []

    summary = papers.fetch_all(client, log=lines.append)

    assert (summary.fetched, summary.failed) == (0, 1)
    assert lines == ["failed a: truncated PDF"]
    assert cached_files() == []
    assert [row["error"] for row in manifest()] == ["truncated PDF"]

    route.mock(side_effect=lambda _: unframed(PDF_BYTES))
    assert papers.fetch_all(client).fetched == 1
    assert pdf_path().read_bytes() == PDF_BYTES


@pytest.mark.parametrize(("padding", "saved"), [(1018, True), (1019, False)])
def test_end_marker_must_sit_in_the_last_kilobyte(api, client, padding, saved):
    # PDF_BYTES ends in "%%EOF\n". A linearized PDF has an early marker that must not count.
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=PDF_BYTES + b"\n" * padding)

    assert papers.fetch_all(client).fetched == int(saved)


def test_end_marker_split_across_chunks_still_counts(api, client):
    split = PDF_BYTES.rindex(b"%%EOF") + 2
    pieces = [PDF_BYTES[:split], PDF_BYTES[split:]]
    write_catalog(open_doc())
    api.get(PDF_URL).mock(side_effect=lambda _: httpx.Response(200, content=iter(pieces)))

    assert papers.fetch_all(client).fetched == 1


def test_rejected_doc_is_tried_again_next_run(api, client):
    write_catalog(open_doc())
    route = api.get(PDF_URL).respond(html="<html>busy</html>")
    papers.fetch_all(client)

    route.respond(content=PDF_BYTES)
    summary = papers.fetch_all(client)

    assert summary.fetched == 1
    assert pdf_path().exists()


@pytest.mark.parametrize(("declared", "saved"), [(149_000_000, True), (158_000_000, False)])
def test_declared_size_is_checked_against_the_150_mb_cap(api, client, declared, saved):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=PDF_BYTES, headers={"content-length": str(declared)})
    lines: list[str] = []

    papers.fetch_all(client, log=lines.append)

    assert pdf_path().exists() is saved
    assert lines == ([] if saved else ["failed a: over the size cap"])


def test_a_pdf_can_arrive_a_byte_at_a_time(api, client):
    write_catalog(open_doc())
    pieces = [PDF_BYTES[:1], PDF_BYTES[1:2], PDF_BYTES[2:]]
    api.get(PDF_URL).mock(side_effect=lambda _: httpx.Response(200, content=iter(pieces)))

    assert papers.fetch_all(client).fetched == 1
    assert pdf_path().read_bytes() == PDF_BYTES


@pytest.mark.parametrize("pieces", [[], [b"%"], [b"%", b"PD"], [b"<", b"html>"]])
def test_a_short_or_wrong_body_is_not_a_pdf(api, client, pieces):
    write_catalog(open_doc())
    api.get(PDF_URL).mock(side_effect=lambda _: httpx.Response(200, content=iter(pieces)))
    lines: list[str] = []

    papers.fetch_all(client, log=lines.append)

    assert lines == ["failed a: not a PDF"]
    assert not pdf_path().exists()


def test_stacked_compression_is_refused_before_a_pdf_is_expanded(api, client):
    inflated = 32 * 1024 * 1024
    nested = gzip.compress(gzip.compress(PDF_BYTES + bytes(inflated)))
    assert len(nested) < 64 * 1024
    write_catalog(open_doc())
    headers = {"content-encoding": "gzip, gzip"}
    api.get(PDF_URL).mock(
        side_effect=lambda _: httpx.Response(200, headers=headers, content=iter([nested]))
    )
    lines: list[str] = []

    tracemalloc.start()
    try:
        papers.fetch_all(client, log=lines.append)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    assert lines == ["failed a: refusing stacked content encodings"]
    assert peak < inflated / 4
    assert not pdf_path().exists()


def test_a_pdf_still_arriving_at_the_time_limit_is_dropped(api, client, monkeypatch):
    monkeypatch.setattr(papers, "MAX_PDF_SEC", -1)
    pulled = []

    def body():
        yield PDF_BYTES
        for number in range(100):
            pulled.append(number)
            yield b"x"

    write_catalog(open_doc())
    api.get(PDF_URL).mock(side_effect=lambda _: httpx.Response(200, content=body()))
    lines: list[str] = []

    papers.fetch_all(client, log=lines.append)

    assert lines == ["failed a: body still arriving at the deadline"]
    assert pulled == []  # Each read reaches the check, so a host cannot hide behind buffering.
    assert not pdf_path().exists()


def test_the_body_of_a_redirect_to_a_pdf_is_never_read(api, client):
    pulled = []

    def body():
        pulled.append(1)
        yield b"x"

    write_catalog(open_doc())
    moved = httpx.Response(302, headers={"location": f"{PDF_URL}?v=2"}, content=body())
    api.get(PDF_URL, params={"v": "2"}).respond(content=PDF_BYTES)
    api.get(PDF_URL).mock(moved)

    assert papers.fetch_all(client).fetched == 1
    assert pulled == []


@pytest.mark.parametrize(("spare", "saved"), [(0, True), (-1, False)])
def test_size_cap_holds_without_a_declared_length(api, client, monkeypatch, spare, saved):
    monkeypatch.setattr(papers, "MAX_PDF_BYTES", len(PDF_BYTES) + spare)
    write_catalog(open_doc())
    api.get(PDF_URL).mock(side_effect=lambda _: httpx.Response(200, content=iter([PDF_BYTES])))

    summary = papers.fetch_all(client)

    assert (summary.fetched, summary.failed) == ((1, 0) if saved else (0, 1))
    assert cached_files() == (["a.pdf"] if saved else [])


def test_http_failure_is_logged_and_the_batch_continues(api, client):
    good = open_doc("b", "https://files.example/b.pdf")
    write_catalog(open_doc(), good)
    api.get(PDF_URL).respond(403)
    api.get(good.pdf_url).respond(content=PDF_BYTES)
    lines: list[str] = []

    summary = papers.fetch_all(client, log=lines.append)

    assert (summary.fetched, summary.failed) == (1, 1)
    assert lines == ["failed a: HTTP 403"]
    assert cached_files() == ["b.pdf"]
    assert [row["id"] for row in manifest() if "error" in row] == ["a"]


def test_transport_failure_is_logged_and_the_batch_continues(api, client):
    good = open_doc("b", "https://files.example/b.pdf")
    write_catalog(open_doc(), good)
    api.get(PDF_URL).mock(side_effect=httpx.ConnectError("connection refused"))
    api.get(good.pdf_url).respond(content=PDF_BYTES)
    lines: list[str] = []

    summary = papers.fetch_all(client, log=lines.append)

    assert (summary.fetched, summary.failed) == (1, 1)
    assert lines == ["failed a: connection refused"]


def test_closed_work_is_never_requested(api, client):
    closed = papers.ResolvedDoc(id="a", kind="paper", title="T", is_oa=False, pdf_url=PDF_URL)
    route = api.get(PDF_URL).respond(content=PDF_BYTES)
    write_catalog(closed)

    summary = papers.fetch_all(client)

    assert route.call_count == 0
    assert summary.fetched == 0
    assert manifest() == []


def test_open_work_without_a_link_needs_no_request(api, client):
    write_catalog(open_doc(url=None))

    summary = papers.fetch_all(client)

    assert (summary.fetched, summary.failed, summary.skipped) == (0, 0, 0)


def test_rerun_skips_saved_pdfs(api, client):
    write_catalog(open_doc())
    route = api.get(PDF_URL).respond(content=PDF_BYTES)
    papers.fetch_all(client)

    summary = papers.fetch_all(client)

    assert route.call_count == 1
    assert (summary.fetched, summary.skipped) == (0, 1)
    assert len(manifest()) == 1


def test_doc_with_extracted_text_is_not_downloaded_again(api, client):
    # data/cache is git-ignored, so a fresh clone holds the text and not the PDF.
    write_catalog(open_doc())
    route = api.get(PDF_URL).respond(content=PDF_BYTES)
    text_path().parent.mkdir(parents=True)
    text_path().write_text("<!-- page 1 -->\nText", encoding="utf-8")

    summary = papers.fetch_all(client)

    assert route.call_count == 0
    assert summary.skipped == 1


def test_temp_file_from_a_killed_download_does_not_outlive_the_rerun(api, client):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=PDF_BYTES)
    pdf_path().parent.mkdir(parents=True)
    pdf_path().with_name("a.pdf.part").write_bytes(b"%PDF half a file")

    papers.fetch_all(client)

    assert cached_files() == ["a.pdf"]
    assert pdf_path().read_bytes() == PDF_BYTES


def test_pdf_saved_by_a_killed_run_is_recorded_once_on_resume(api, client):
    # The kill landed between saving the file and writing its manifest row.
    write_catalog(open_doc())
    route = api.get(PDF_URL).respond(content=PDF_BYTES)
    pdf_path().parent.mkdir(parents=True)
    pdf_path().write_bytes(PDF_BYTES)

    papers.fetch_all(client)
    papers.fetch_all(client)

    assert route.call_count == 0
    assert [row["sha256"] for row in manifest()] == [hashlib.sha256(PDF_BYTES).hexdigest()]


def test_earlier_failure_does_not_stop_a_saved_pdf_being_recorded(api, client):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(html="<html>busy</html>")
    papers.fetch_all(client)
    pdf_path().write_bytes(PDF_BYTES)

    papers.fetch_all(client)

    assert [row["sha256"] for row in manifest() if "sha256" in row] == [
        hashlib.sha256(PDF_BYTES).hexdigest()
    ]


@pytest.mark.parametrize(
    "fragment",
    [
        b'{"id": "torn", "url": "http:',
        b'{"id": "torn", "error": "caf\xc3',  # cut inside a two-byte character
        b"{",
    ],
)
def test_torn_last_manifest_line_does_not_stop_the_fetch(api, client, fragment):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=PDF_BYTES)
    write_manifest(OLD_ROW + b"\n" + fragment)

    summary = papers.fetch_all(client)

    assert summary.fetched == 1
    # manifest() reads strictly, so this also proves the new row did not land on the fragment.
    assert [row["id"] for row in manifest()] == ["old", "a"]


def test_torn_line_inside_the_manifest_is_dropped_too(api, client):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=PDF_BYTES)
    write_manifest(b'{"id": "torn", "url": "http:\n' + OLD_ROW + b"\n")

    papers.fetch_all(client)

    assert [row["id"] for row in manifest()] == ["old", "a"]


def test_manifest_row_that_lost_only_its_newline_is_kept(api, client):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(content=PDF_BYTES)
    write_manifest(OLD_ROW)

    papers.fetch_all(client)

    assert [row["id"] for row in manifest()] == ["old", "a"]


def test_saved_pdf_whose_manifest_row_was_torn_is_recorded_without_a_download(api, client):
    write_catalog(open_doc())
    route = api.get(PDF_URL).respond(content=PDF_BYTES)
    hold_pdf()
    write_manifest(b'{"id": "a", "url": "http:')

    papers.fetch_all(client)

    assert route.call_count == 0
    assert [row["sha256"] for row in manifest()] == [hashlib.sha256(PDF_BYTES).hexdigest()]


def test_interrupt_cancels_the_queue_and_the_rerun_finishes_it(api, client):
    docs = [open_doc(name, f"https://files.example/{name}.pdf") for name in "abcd"]
    write_catalog(*docs)
    never = threading.Event()

    def hold_the_worker(_request):
        never.wait(0.3)
        return httpx.Response(200, content=PDF_BYTES)

    def stop(_line):
        raise KeyboardInterrupt

    first = api.get(docs[0].pdf_url).respond(503)
    api.get(docs[1].pdf_url).mock(side_effect=hold_the_worker)
    queued = [api.get(doc.pdf_url).respond(content=PDF_BYTES) for doc in docs[2:]]

    with pytest.raises(KeyboardInterrupt):
        papers.fetch_all(client, workers=1, log=stop)

    assert [route.call_count for route in queued] == [0, 0]
    assert cached_files() == ["b.pdf"]

    first.respond(content=PDF_BYTES)
    summary = papers.fetch_all(client)

    assert (summary.fetched, summary.failed) == (3, 0)
    assert cached_files() == ["a.pdf", "b.pdf", "c.pdf", "d.pdf"]
    assert sorted(row["id"] for row in manifest() if "sha256" in row) == list("abcd")


def test_overlapping_fetch_is_refused_and_the_running_one_finishes(api, client):
    write_catalog(open_doc())
    refused: list[str] = []
    overlapped = False

    def second_run_starts_mid_download(_request):
        nonlocal overlapped
        if not overlapped:
            overlapped = True
            try:
                papers.fetch_all(client)
            except papers.FetchBusy as error:
                refused.append(str(error))
        return httpx.Response(200, content=PDF_BYTES)

    route = api.get(PDF_URL).mock(side_effect=second_run_starts_mid_download)

    summary = papers.fetch_all(client)

    assert refused == ["another run is active"]
    assert route.call_count == 1
    assert summary.fetched == 1
    assert pdf_path().read_bytes() == PDF_BYTES
    assert len(manifest()) == 1


def test_fetch_lock_holds_across_processes_and_dies_with_a_killed_owner(api, client):
    write_catalog(open_doc())
    route = api.get(PDF_URL).respond(content=PDF_BYTES)
    owner = subprocess.Popen(
        [sys.executable, "-c", HOLD_THE_FETCH_LOCK], stdout=subprocess.PIPE, text=True
    )
    try:
        assert owner.stdout.readline().strip() == "held"

        with pytest.raises(papers.FetchBusy):
            papers.fetch_all(client)
        assert route.call_count == 0
    finally:
        owner.kill()
        owner.wait()
        owner.stdout.close()

    assert papers.fetch_all(client).fetched == 1


def test_limit_caps_downloads_and_the_next_run_continues(api, client):
    docs = [open_doc(name, f"https://files.example/{name}.pdf") for name in "abc"]
    write_catalog(*docs)
    for doc in docs:
        api.get(doc.pdf_url).respond(content=PDF_BYTES)

    first = papers.fetch_all(client, limit=2)
    second = papers.fetch_all(client, limit=2)

    assert first.fetched == 2
    assert (second.fetched, second.skipped) == (1, 2)


def test_workers_download_at_the_same_time(api, client):
    docs = [open_doc(name, f"https://files.example/{name}.pdf") for name in "ab"]
    write_catalog(*docs)
    both_in_flight = threading.Barrier(2, timeout=5)

    def respond(_request):
        both_in_flight.wait()
        return httpx.Response(200, content=PDF_BYTES)

    for doc in docs:
        api.get(doc.pdf_url).mock(side_effect=respond)

    assert papers.fetch_all(client, workers=2).fetched == 2


def test_long_429_pauses_the_host_for_the_rest_of_the_fetch(api, client, sleeps):
    docs = [
        open_doc("a", "https://files.example/a.pdf"),
        open_doc("b", "https://files.example/b.pdf"),
        open_doc("c", "https://other.example/c.pdf"),
    ]
    write_catalog(*docs)
    first = api.get(docs[0].pdf_url).respond(429, headers={"retry-after": "30000"})
    second = api.get(docs[1].pdf_url).respond(content=PDF_BYTES)
    other = api.get(docs[2].pdf_url).respond(content=PDF_BYTES)

    summary = papers.fetch_all(client, workers=1)

    assert first.call_count == 1
    assert second.call_count == 0
    assert other.call_count == 1
    assert sleeps == []
    assert summary.paused == {"files.example": 30000}
    assert (summary.fetched, summary.failed, summary.deferred) == (1, 0, 2)
    assert [row["id"] for row in manifest()] == ["c"]


def test_pause_behind_a_redirect_covers_both_hosts(api, client):
    docs = [
        open_doc("a", "https://handle.example/a"),
        open_doc("b", "https://handle.example/b"),
        open_doc("c", "https://repo.example/c.pdf"),
    ]
    write_catalog(*docs)
    api.get(docs[0].pdf_url).respond(302, headers={"location": "https://repo.example/a.pdf"})
    api.get("https://repo.example/a.pdf").respond(429, headers={"retry-after": "30000"})
    second = api.get(docs[1].pdf_url).respond(content=PDF_BYTES)
    third = api.get(docs[2].pdf_url).respond(content=PDF_BYTES)

    summary = papers.fetch_all(client, workers=1)

    assert (second.call_count, third.call_count) == (0, 0)
    assert summary.paused == {"handle.example": 30000, "repo.example": 30000}


def test_short_429_counts_as_a_failed_download(api, client):
    docs = [open_doc(name, f"https://files.example/{name}.pdf") for name in "ab"]
    write_catalog(*docs)
    api.get(docs[0].pdf_url).respond(429, headers={"retry-after": "5"})
    second = api.get(docs[1].pdf_url).respond(content=PDF_BYTES)

    summary = papers.fetch_all(client, workers=1)

    assert summary.paused == {}
    assert second.call_count == 1
    assert (summary.fetched, summary.failed) == (1, 1)


# Splitting and cleaning text


@pytest.mark.parametrize(
    ("raw", "pages"),
    [
        ("one\ftwo\f", ["one", "two"]),
        ("one\ftwo", ["one", "two"]),
        ("one\f\fthree\f", ["one", "", "three"]),
        ("\f\f", ["", ""]),
        ("", []),
    ],
)
def test_form_feeds_end_pages_and_blank_pages_keep_their_place(raw, pages):
    assert papers.split_pages(raw) == pages


def test_repeated_header_and_page_numbers_are_removed():
    pages = [
        "Journal of Energy\n\nFirst body line.\nSecond body line.\n\n12",
        "Journal of Energy\n\nThird body line.\nFourth body line.\n\n13",
        "Journal of Energy\n\nFifth body line.\nSixth body line.\n\n14",
    ]

    assert papers.clean_pages(pages) == [
        "First body line.\nSecond body line.",
        "Third body line.\nFourth body line.",
        "Fifth body line.\nSixth body line.",
    ]


def test_footer_differing_only_by_its_numbers_is_removed():
    pages = [
        "Alpha body.\n\nEnergy Policy 120 (2018) 45-60",
        "Beta body.\n\nEnergy Policy 120 (2018) 46-60",
        "Gamma body.\n\nEnergy Policy 120 (2018) 47-60",
    ]

    assert papers.clean_pages(pages) == ["Alpha body.", "Beta body.", "Gamma body."]


def test_stacked_footer_lines_are_all_removed_up_to_three_from_the_edge():
    footer = "Keep this rule\nDownloaded from example.org\nAll rights reserved\nPublished online"
    bodies = ["\n".join(f"{word} {place}" for place in "abc") for word in ("one", "two", "three")]
    pages = [f"{body}\n{footer}" for body in bodies]

    cleaned = papers.clean_pages(pages)

    assert cleaned == [f"{body}\nKeep this rule" for body in bodies]


def test_alternating_running_heads_are_both_removed():
    bodies = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta"]
    pages = [
        f"{'Short Title' if index % 2 else f'{index} Journal of Energy'}\n\n{body} text"
        for index, body in enumerate(bodies)
    ]

    assert papers.clean_pages(pages) == [f"{body} text" for body in bodies]


def test_line_on_too_small_a_share_of_pages_is_kept():
    bodies = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta", "iota", "kappa"]
    pages = [f"{body} text" for body in bodies]
    for index in range(3):
        pages[index] = f"Figure notes\n{pages[index]}"

    assert papers.clean_pages(pages) == pages


def test_two_pages_are_too_few_to_call_a_line_repeated():
    pages = ["Same line\nalpha", "Same line\nbeta"]

    assert papers.clean_pages(pages) == pages


def test_repeated_line_in_the_middle_of_a_page_is_kept():
    middle = "one\ntwo\nthree\nJournal of Energy\nfour\nfive\nsix"
    pages = ["Journal of Energy\nalpha", "Journal of Energy\nbeta", "Journal of Energy\ngamma"]

    cleaned = papers.clean_pages([*pages, middle])

    assert cleaned == ["alpha", "beta", "gamma", middle]


def test_numeric_table_rows_at_page_edges_are_not_taken_for_page_numbers():
    pages = [
        "Alpha text\n2019   1,204   3.5\n2020   1,318   3.7",
        "Beta text\n2021   1,402   3.9\n2022   1,455   4.1",
        "Gamma text\n2023   1,501   4.2\n2024   1,560   4.4",
    ]

    assert papers.clean_pages(pages) == pages


@pytest.mark.parametrize("folio", ["- {} -", "{}", "[{}]"])
def test_decorated_page_numbers_are_removed(folio):
    pages = [f"{word} text\n{folio.format(number)}" for number, word in enumerate("abc", 7)]

    assert papers.clean_pages(pages) == ["a text", "b text", "c text"]


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("the price of electri-\ncity rises", "the price of electricity rises"),
        ("electri-\n      city", "electricity"),
        (f"electri-\n{' ' * 19}city", "electricity"),
        (f"electri-\n{' ' * 20}city", f"electri-\n{' ' * 20}city"),
        ("electri-   \ncity", "electricity"),
        ("[12]    On the electri-\n        city market", "[12]    On the electricity market"),
        (
            f"Region        Balancing authority   Transmission con-\n{' ' * 36}straints apply",
            "Region        Balancing authority   Transmission constraints apply",
        ),
        ("electri\u00ad\ncity", "electricity"),
        ("electri\u2010\ncity", "electricity"),
        ("day-ahead\nmarket", "day-ahead\nmarket"),
        ("Order 2023-\nA compliance", "Order 2023-\nA compliance"),
        ("cost -\nbenefit", "cost -\nbenefit"),
        ("Section-\n2 of the Act", "Section-\n2 of the Act"),
        ("first-\n\nsecond", "first-\n\nsecond"),
    ],
)
def test_only_words_broken_at_a_line_end_are_rejoined(raw, expected):
    assert papers.clean_pages([raw]) == [expected]


@pytest.mark.parametrize(
    "rows",
    [
        pytest.param(
            [
                "The market clears at the price       Scarcity pricing lifts the elec-",
                "that balances supply and demand      tricity price when the system is",
            ],
            id="right column above left column",
        ),
        pytest.param(
            [
                "The market clears at the price  Scarcity pricing lifts the elec-",
                "that balances supply and demand  tricity price when the system is",
            ],
            id="columns two spaces apart",
        ),
        pytest.param(
            [
                "                                     Scarcity pricing lifts the elec-",
                "that balances supply and demand",
            ],
            id="right column alone above left column",
        ),
        pytest.param(
            [
                "that balances supply and de-",
                "                                     tricity price when the system is",
            ],
            id="left column above right column alone",
        ),
    ],
)
def test_word_is_not_rejoined_across_columns(rows):
    page = "\n".join(rows)

    assert papers.clean_pages([page]) == [page]


def test_columns_a_single_space_apart_are_told_apart_by_the_rest_of_the_page():
    merged = [
        "available for each dispatch hour now the demand curve for elec-",
        "that publishes the resulting prices for all who settle on them",
    ]
    page = "\n".join([*TWO_COLUMN_ROWS, *merged])

    assert papers.clean_pages([page]) == [page]


def test_word_broken_in_the_right_column_is_rejoined_on_a_row_of_its_own():
    rows = [
        "while the operator keeps reserves    the demand curve for those trans-",
        "                                     mission constrained reserves sets",
    ]

    assert papers.clean_pages(["\n".join([*TWO_COLUMN_ROWS, *rows])]) == [
        "\n".join(
            [
                *TWO_COLUMN_ROWS,
                "while the operator keeps reserves    the demand curve for those "
                "transmission constrained reserves sets",
            ]
        )
    ]


def test_word_broken_on_a_right_column_row_of_its_own_is_rejoined_below():
    rows = [
        "                                     the demand curve for those trans-",
        "                                     mission constrained reserves sets",
    ]

    assert papers.clean_pages(["\n".join([*TWO_COLUMN_ROWS, *rows])]) == [
        "\n".join(
            [
                *TWO_COLUMN_ROWS,
                "                                     the demand curve for those "
                "transmission constrained reserves sets",
            ]
        )
    ]


def test_word_broken_in_the_left_column_is_rejoined_under_itself():
    rows = [
        "the operator keeps elec-",
        "tricity flowing at all hours         the adder paid to all generators",
    ]

    assert papers.clean_pages(["\n".join([*TWO_COLUMN_ROWS, *rows])]) == [
        "\n".join(
            [
                *TWO_COLUMN_ROWS,
                "the operator keeps electricity flowing at all hours         "
                "the adder paid to all generators",
            ]
        )
    ]


def test_aligned_indents_are_not_taken_for_a_second_column():
    # Display equations can all start at the same place on a page of one column.
    equations = [f"{' ' * 24}F(q{number}) = 0" for number in range(5)]
    page = "\n".join([*equations, *BROKEN_PROSE])

    assert papers.clean_pages([page]) == ["\n".join([*equations, JOINED_PROSE])]


def test_labels_at_the_margin_are_not_taken_for_a_first_column():
    items = [f"[{number}]    Reference number {number} in a list" for number in range(1, 4)]
    page = "\n".join([*items, *BROKEN_PROSE])

    assert papers.clean_pages([page]) == ["\n".join([*items, JOINED_PROSE])]


def test_two_aligned_rows_are_too_few_to_be_a_second_column():
    table = [f"Balancing authority {name}      12.5" for name in "ab"]
    page = "\n".join([*table, *BROKEN_PROSE])

    assert papers.clean_pages([page]) == ["\n".join([*table, JOINED_PROSE])]


def test_whitespace_is_tidied_but_layout_inside_lines_is_kept():
    raw = "\n\nColumn A      Column B   \n\n\n\n\nNext line\n\n"

    assert papers.clean_pages([raw]) == ["Column A      Column B\n\nNext line"]


def test_page_marker_in_untrusted_text_cannot_pose_as_a_page():
    assert papers.clean_pages(["real text <!-- page 99 --> more"]) == ["real text page 99 more"]


def test_a_nested_page_marker_loses_all_its_comment_syntax():
    assert papers.clean_pages(["see <!-- <!-- page 40 --> --> here"]) == ["see page 40 here"]


@pytest.mark.parametrize(
    "text",
    [
        "<!-- <!-- page 40 --> -->",
        "<!-- <!-- <!-- page 40 --> --> -->",
        "<!--<!--page 40-->-->",
        "<!--\n<!--\npage 40\n-->\n-->",
        "<!-- <!-- PAGE 40 --> -->",
        "<!-- <!-- page 40 -->",
        "<!-- page 40 --> -->",
        "<!-- <!-- page 40 --> x -->",
        "<!-- <!-- x --> page 40 -->",
        "<!-- page 4<!-- page 0 -->0 -->",
        "<!<!-- page 1 -->-- page 40 -->",
    ],
)
def test_a_nested_page_marker_cannot_forge_a_page_for_the_quote_check(text):
    cleaned = papers.clean_pages([f"before {text} after"])[0]

    assert DocumentView(cleaned).page_count == 1


@pytest.mark.parametrize("seed", range(5))
def test_no_mix_of_marker_pieces_leaves_a_marker(seed):
    rng = random.Random(seed)
    pieces = ["<!--", "-->", "page 4", "PAGE 40", " ", "\n", "0", "x", "<!", "--"]
    weights = [8, 8, 4, 4, 2, 1, 1, 1, 1, 1]
    for _ in range(3000):
        text = "".join(rng.choices(pieces, weights, k=rng.randint(1, 14)))
        assert DocumentView(papers.clean_pages([text])[0]).page_count == 1, repr(text)


@pytest.mark.parametrize(
    "text",
    [
        "<!-- " * 100_000 + "page 40" + " -->" * 100_000,
        "<!-- " * 200_000,
        ("<!-- " * 5 + "x ") * 30_000,
        "<!-- page 4 " * 80_000,
    ],
    ids=["deep", "unclosed", "runs", "no-closer"],
)
def test_marker_neutralising_is_linear(text):
    started = time.perf_counter()
    papers.clean_pages([text])
    assert time.perf_counter() - started < 3


# The extract batch


@needs_poppler
def test_extract_builds_a_marked_file_from_a_real_pdf():
    write_catalog(open_doc())
    hold_pdf()

    summary = papers.extract_all()

    assert summary.extracted == 1
    note = read_note(text_path())
    assert note.meta == {"id": "a", "title": "Title a", "pages": 3}
    assert markers(note.body) == ["1", "2", "3"]
    assert "<!-- page 1 -->\nPage one opens the argument." in note.body
    assert "<!-- page 3 -->\nPage three closes the argument." in note.body
    assert "the price of electricity" in note.body
    assert "Journal of Grid Economics" not in note.body
    assert not re.search(r"^Page \d$", note.body, re.MULTILINE)


@needs_poppler
def test_two_column_pdf_keeps_its_columns_apart():
    write_catalog(open_doc())
    hold_pdf(source="two_column.pdf")

    assert papers.extract_all().extracted == 1

    rows = [" ".join(row.split()) for row in read_note(text_path()).body.splitlines()]
    assert rows[1:3] == [
        "The market clears at the price Scarcity pricing lifts the elec-",
        "that balances supply and demand tricity price when the system is",
    ]
    assert len(rows) == 11


@needs_poppler
def test_scanned_pdf_is_flagged_and_gets_no_text_file():
    write_catalog(open_doc())
    hold_pdf(source="scanned.pdf")
    lines: list[str] = []

    summary = papers.extract_all(log=lines.append)

    assert (summary.extracted, summary.needs_ocr) == (0, 1)
    assert lines == ["needs-ocr a"]
    assert not text_path().exists()
    assert catalog()["a"].needs_ocr


@needs_poppler
def test_corrupt_pdf_is_logged_and_the_batch_continues():
    write_catalog(open_doc("a"), open_doc("b"))
    hold_pdf("b")
    pdf_path("a").write_bytes(b"%PDF-1.4 garbage")
    lines: list[str] = []

    summary = papers.extract_all(log=lines.append)

    assert (summary.extracted, summary.failed) == (1, 1)
    assert lines == ["failed a: pdftotext exit 1"]
    assert text_path("b").exists()
    assert not text_path("a").exists()


def test_pdftotext_gets_the_path_as_a_plain_argument(monkeypatch):
    doc_id = "a; touch pwned"
    write_catalog(open_doc(doc_id))
    hold_pdf(doc_id)
    calls = fake_pdftotext(monkeypatch, prose("alpha") + "\f")

    papers.extract_all()

    command, options = calls[0]
    assert command == ["pdftotext", "-layout", "-enc", "UTF-8", str(pdf_path(doc_id)), "-"]
    assert not options.get("shell")


def test_blank_page_keeps_later_pages_on_their_real_numbers(monkeypatch):
    write_catalog(open_doc())
    hold_pdf()
    fake_pdftotext(monkeypatch, f"{prose('alpha', 90)}\f\f{prose('gamma', 90)}\f")

    papers.extract_all()

    note = read_note(text_path())
    assert note.meta["pages"] == 3
    assert markers(note.body) == ["1", "2", "3"]
    assert note.body.index("alpha") < note.body.index("<!-- page 2 -->")
    assert note.body.index("<!-- page 3 -->") < note.body.index("gamma")


@pytest.mark.parametrize(("last_page_words", "written"), [(25, True), (24, False)])
def test_scan_bar_is_an_average_of_twenty_five_words_per_page(
    monkeypatch, last_page_words, written
):
    # Slide decks and fact sheets carry 30 to 45 real words a page; a scan carries none.
    write_catalog(open_doc())
    hold_pdf()
    output = f"{prose('alpha', 25)}\f{prose('beta', 25)}\f{prose('gamma', last_page_words)}\f"
    fake_pdftotext(monkeypatch, output)

    summary = papers.extract_all()

    assert text_path().exists() is written
    assert (summary.extracted, summary.needs_ocr) == ((1, 0) if written else (0, 1))
    assert catalog()["a"].needs_ocr is not written


def test_repeated_stamp_does_not_count_as_text(monkeypatch):
    write_catalog(open_doc())
    hold_pdf()
    stamp = "\n".join(prose(word, 20) for word in ("stamp", "notice", "rights"))
    fake_pdftotext(monkeypatch, f"{stamp}\f" * 5)

    summary = papers.extract_all()

    assert (summary.extracted, summary.needs_ocr) == (0, 1)
    assert not text_path().exists()
    assert catalog()["a"].needs_ocr


def test_cover_page_with_short_stamps_does_not_pass_as_text(monkeypatch):
    write_catalog(open_doc())
    hold_pdf()
    stamp = prose("stamp", 40)
    fake_pdftotext(monkeypatch, f"{prose('cover', 100)}\n{stamp}\f" + f"{stamp}\f" * 4)

    assert papers.extract_all().needs_ocr == 1
    assert not text_path().exists()


@pytest.mark.parametrize(("body_words", "written"), [(25, True), (24, False)])
def test_scan_bar_counts_the_words_left_after_cleaning(monkeypatch, body_words, written):
    write_catalog(open_doc())
    hold_pdf()
    head = prose("journal", 10)
    pages = [f"{head}\n{prose(word, body_words)}\f" for word in ("alpha", "beta", "gamma")]
    fake_pdftotext(monkeypatch, "".join(pages))

    papers.extract_all()

    assert text_path().exists() is written


def test_a_garbled_font_layer_counts_as_scanned(monkeypatch):
    # A Ghostscript-substituted font turns words into runs like this, 37 a page in the real case.
    runs = ["89R&1!'M!1$@J&%2!", "&9%7!*27&#!,+!27&!", "i*$#27?!89+3!*4!", "2*!12$>3(!!!"]
    pages = [
        " ".join(f"{run}{page}{tail}" for tail in "abcdefghijklmno" for run in runs)
        for page in "xyz"
    ]
    write_catalog(open_doc())
    hold_pdf()
    fake_pdftotext(monkeypatch, "".join(f"{page}\f" for page in pages))

    summary = papers.extract_all()

    assert (summary.extracted, summary.needs_ocr) == (0, 1)
    assert not text_path().exists()


def test_a_sparse_slide_deck_is_text(monkeypatch):
    write_catalog(open_doc())
    hold_pdf()
    slides = [
        "Wind capacity additions by region, 2025 (GW). Source: LBNL interconnection data.",
        "Turbine nameplate, hub height and rotor diameter keep rising across vintages.",
        "Levelized PPA prices by contract year, in 2025 dollars per megawatt-hour.",
    ]
    fake_pdftotext(
        monkeypatch,
        "".join(f"{slide} {prose('slide' + 'abc'[n], 18)}\f" for n, slide in enumerate(slides)),
    )

    assert papers.extract_all().extracted == 1


def fake_ocr(monkeypatch, *page_texts: str) -> list:
    """Replace pdftoppm and tesseract. pdftoppm leaves one image per page, as the real one does."""
    calls = []

    def run(command, **options):
        calls.append(command)
        if command[0] == "pdftoppm":
            prefix = Path(command[-1])
            for number in range(1, len(page_texts) + 1):
                prefix.with_name(f"{prefix.name}-{number:02d}.png").write_bytes(b"png")
            return subprocess.CompletedProcess(command, 0, stdout=b"", stderr=b"")
        if command[0] == "pdftotext":  # The scan's text layer is empty.
            return subprocess.CompletedProcess(command, 0, stdout=b"", stderr=b"")
        assert command[0] == "tesseract"
        number = int(Path(command[1]).stem.rsplit("-", 1)[1])
        stdout = page_texts[number - 1].encode("utf-8")
        return subprocess.CompletedProcess(command, 0, stdout=stdout, stderr=b"")

    monkeypatch.setattr("subprocess.run", run)
    return calls


def flag_for_ocr(doc_id: str = "a") -> None:
    write_catalog(open_doc(doc_id).model_copy(update={"needs_ocr": True}))
    hold_pdf(doc_id)


def test_ocr_reads_a_flagged_scan_into_a_marked_file(monkeypatch):
    flag_for_ocr()
    calls = fake_ocr(monkeypatch, prose("alpha"), "", prose("gamma"))

    summary = papers.extract_all(ocr=True)

    assert (summary.extracted, summary.needs_ocr) == (1, 0)
    note = read_note(text_path())
    assert note.meta == {"id": "a", "title": "Title a", "pages": 3, "ocr": "tesseract"}
    assert markers(note.body) == ["1", "2", "3"]
    assert note.body.index("alpha") < note.body.index("<!-- page 3 -->") < note.body.index("gamma")
    assert not catalog()["a"].needs_ocr
    assert calls[0][0] == "pdftotext"
    assert calls[1][:5] == ["pdftoppm", "-r", "300", "-gray", "-png"]
    assert calls[1][5] == str(pdf_path("a"))
    assert [call[0] for call in calls[2:]] == ["tesseract"] * 3


def test_a_flagged_doc_whose_text_layer_now_passes_is_not_read_by_ocr(monkeypatch):
    flag_for_ocr()
    calls = fake_pdftotext(monkeypatch, prose("alpha", 30) + "\f")

    assert papers.extract_all(ocr=True).extracted == 1
    assert [command[0] for command, _ in calls] == ["pdftotext"]
    assert "ocr" not in read_note(text_path()).meta
    assert not catalog()["a"].needs_ocr


def test_ocr_orders_pages_by_number_past_nine(monkeypatch):
    flag_for_ocr()
    texts = [prose(word) for word in "abcdefghijk"]
    fake_ocr(monkeypatch, *texts)

    papers.extract_all(ocr=True)

    body = read_note(text_path()).body
    assert body.index("j j j") < body.index("<!-- page 11 -->") < body.index("k k k")


def test_ocr_that_reads_nothing_keeps_the_flag(monkeypatch):
    flag_for_ocr()
    fake_ocr(monkeypatch, "", "", "")

    summary = papers.extract_all(ocr=True, log=(lines := []).append)

    assert (summary.extracted, summary.needs_ocr) == (0, 1)
    assert lines == ["needs-ocr a"]
    assert not text_path().exists()
    assert catalog()["a"].needs_ocr


def test_without_ocr_a_flagged_scan_is_left_alone(monkeypatch):
    flag_for_ocr()
    calls = fake_ocr(monkeypatch, prose("alpha"))

    summary = papers.extract_all()

    assert calls == []
    assert summary.skipped == 1


@needs_poppler
@pytest.mark.skipif(shutil.which("tesseract") is None, reason="tesseract is not installed")
def test_ocr_reads_a_real_rendered_page():
    flag_for_ocr()  # sample.pdf is digital, but OCR of its rendered pages must still read it.

    assert papers.extract_all(ocr=True).extracted == 1
    assert "argument" in read_note(text_path()).body


def test_empty_output_counts_as_scanned(monkeypatch):
    write_catalog(open_doc())
    hold_pdf()
    fake_pdftotext(monkeypatch, "")

    assert papers.extract_all().needs_ocr == 1


def test_title_with_yaml_syntax_survives_the_header(monkeypatch):
    title = 'Spot pricing: a "new" design\n# of markets'
    write_catalog(open_doc().model_copy(update={"title": title}))
    hold_pdf()
    fake_pdftotext(monkeypatch, prose("alpha") + "\f")

    papers.extract_all()

    assert read_note(text_path()).meta["title"] == title


def test_rerun_skips_docs_with_text_and_docs_flagged_for_ocr(monkeypatch):
    write_catalog(open_doc("a"), open_doc("b"))
    hold_pdf("a")
    hold_pdf("b")
    calls = fake_pdftotext(monkeypatch, prose("alpha") + "\f", "\f")
    papers.extract_all()
    assert len(calls) == 2

    summary = papers.extract_all()

    assert len(calls) == 2
    assert (summary.extracted, summary.needs_ocr, summary.skipped) == (0, 0, 2)


def test_doc_without_a_held_pdf_is_left_for_later(monkeypatch):
    write_catalog(open_doc())
    calls = fake_pdftotext(monkeypatch)

    summary = papers.extract_all()

    assert calls == []
    assert (summary.extracted, summary.failed, summary.skipped) == (0, 0, 0)


@pytest.mark.parametrize(
    "error",
    [
        subprocess.CalledProcessError(1, ["pdftotext"]),
        subprocess.TimeoutExpired(["pdftotext"], 300),
        FileNotFoundError("pdftotext"),
        OSError("first line\nsecond line " + "x" * 500),
    ],
)
def test_tool_failure_is_logged_on_one_line_and_the_batch_continues(monkeypatch, error):
    write_catalog(open_doc("a"), open_doc("b"))
    hold_pdf("a")
    hold_pdf("b")
    outcomes = iter([error, prose("alpha") + "\f"])

    def run(command, **_options):
        outcome = next(outcomes)
        if isinstance(outcome, Exception):
            raise outcome
        return subprocess.CompletedProcess(command, 0, stdout=outcome.encode(), stderr=b"")

    monkeypatch.setattr("subprocess.run", run)
    lines: list[str] = []

    summary = papers.extract_all(log=lines.append)

    assert (summary.extracted, summary.failed) == (1, 1)
    assert len(lines) == 1
    assert lines[0].startswith("failed a: ")
    assert "\n" not in lines[0]
    assert len(lines[0]) < 250


def test_killed_extract_keeps_finished_work_and_resumes(monkeypatch):
    write_catalog(open_doc("a"), open_doc("b"))
    hold_pdf("a")
    hold_pdf("b")
    outcomes = iter([prose("alpha") + "\f", KeyboardInterrupt(), prose("beta") + "\f"])

    def run(command, **_options):
        outcome = next(outcomes)
        if isinstance(outcome, BaseException):
            raise outcome
        return subprocess.CompletedProcess(command, 0, stdout=outcome.encode(), stderr=b"")

    monkeypatch.setattr("subprocess.run", run)

    with pytest.raises(KeyboardInterrupt):
        papers.extract_all()

    assert text_path("a").exists()
    assert not text_path("b").exists()

    summary = papers.extract_all()

    assert (summary.extracted, summary.skipped) == (1, 1)
    assert text_path("b").exists()


def test_limit_caps_extraction_and_the_next_run_continues(monkeypatch):
    write_catalog(open_doc("a"), open_doc("b"), open_doc("c"))
    for name in "abc":
        hold_pdf(name)
    fake_pdftotext(monkeypatch, *[prose(word) + "\f" for word in ("alpha", "beta", "gamma")])

    first = papers.extract_all(limit=2)
    second = papers.extract_all(limit=2)

    assert first.extracted == 2
    assert (second.extracted, second.skipped) == (1, 2)


# Status


def test_status_counts_each_state():
    paywalled = papers.ResolvedDoc(
        id="closed", kind="paper", title="T", openalex_id="W1", abstract="An abstract."
    )
    landing_only = papers.ResolvedDoc(
        id="landing", kind="paper", title="T", openalex_id="W2", is_oa=True
    )
    unresolved = papers.ResolvedDoc(id="unknown", kind="paper", title="T")
    no_link = papers.report_doc(ReportEntry(id="report-no-pdf", title="R", publisher="P"))
    waiting = open_doc("waiting", openalex_id="W3")
    saved = open_doc("saved", openalex_id="W4")
    done = open_doc("done", openalex_id="W5")
    scanned = open_doc("scanned", openalex_id="W6", needs_ocr=True)
    report = papers.report_doc(REPORT)
    write_catalog(
        paywalled, landing_only, unresolved, no_link, waiting, saved, done, scanned, report
    )
    for name in ("saved", "done", "scanned"):
        hold_pdf(name)
    text_path("done").parent.mkdir(parents=True)
    text_path("done").write_text("<!-- page 1 -->\nText", encoding="utf-8")

    assert papers.status_counts() == {
        "docs": 9,
        "resolved": 8,
        "open access": 6,
        "downloaded": 3,
        "extracted": 1,
        "needs ocr": 1,
        "no full text": 3,
    }


def test_status_of_an_empty_catalog_is_all_zero():
    assert set(papers.status_counts().values()) == {0}


def test_extracted_doc_is_not_counted_as_lacking_full_text():
    # A catalog row can lose its link after a forced lookup while the text stays on disk.
    write_catalog(papers.ResolvedDoc(id="a", kind="paper", title="T", openalex_id="W1"))
    text_path().parent.mkdir(parents=True)
    text_path().write_text("<!-- page 1 -->\nText", encoding="utf-8")

    counts = papers.status_counts()

    assert (counts["extracted"], counts["no full text"]) == (1, 0)


# The CLI


runner = CliRunner()


def invoke(*args: str):
    return runner.invoke(papers_commands.app, list(args))


def test_group_is_discovered_by_the_cli():
    from kb.cli import app

    result = runner.invoke(app, ["papers", "--help"])

    assert result.exit_code == 0
    for command in ("resolve", "fetch", "extract", "status"):
        assert command in result.output


def test_resolve_command_prints_problems_then_a_summary(api):
    write_registry([JOSKOW, GOLD], [REPORT])
    api.get(CROSSREF).respond(json=crossref_items())
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))

    result = invoke("resolve")

    assert result.exit_code == 0
    assert result.output.splitlines() == [
        "unresolved joskow2008capacity",
        "resolve: 1 resolved, 1 unresolved, 0 skipped, 0 failed, 0 deferred, 1 reports",
    ]


def test_resolve_force_flag_reaches_the_batch(api):
    write_registry([GOLD])
    route = api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    invoke("resolve")

    assert invoke("resolve").output.startswith("resolve: 0 resolved, 0 unresolved, 1 skipped")
    assert invoke("resolve", "--force").output.startswith("resolve: 1 resolved")
    assert route.call_count == 2


def test_resolve_command_reports_a_paused_host_in_its_summary(api):
    write_registry([GOLD])
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(429, headers={"retry-after": "30000"})

    result = invoke("resolve")

    assert result.exit_code == 0
    assert result.output.splitlines() == [
        "resolve: 0 resolved, 0 unresolved, 0 skipped, 0 failed, 1 deferred, 0 reports, "
        "paused api.openalex.org for 30000s"
    ]


def test_fetch_command_passes_its_flags_and_summarizes(api):
    docs = [open_doc(name, f"https://files.example/{name}.pdf") for name in "abc"]
    write_catalog(*docs)
    api.get(docs[0].pdf_url).respond(html="<html>sign in</html>")
    api.get(docs[1].pdf_url).respond(content=PDF_BYTES)
    third = api.get(docs[2].pdf_url).respond(content=PDF_BYTES)

    result = invoke("fetch", "--limit", "2", "--workers", "1")

    assert result.exit_code == 0
    assert third.call_count == 0
    assert result.output.splitlines() == [
        "failed a: not a PDF",
        "fetch: 1 fetched, 1 failed, 0 deferred, 0 skipped",
    ]


def test_fetch_command_reports_a_paused_host_in_its_summary(api):
    write_catalog(open_doc())
    api.get(PDF_URL).respond(429, headers={"retry-after": "30000"})

    assert invoke("fetch").output.splitlines() == [
        "fetch: 0 fetched, 0 failed, 1 deferred, 0 skipped, paused files.example for 30000s"
    ]


def test_fetch_command_reports_a_run_already_active():
    write_catalog(open_doc())

    with papers.fetch_lock(get_paths()):
        result = invoke("fetch")

    assert result.exit_code == 1
    assert result.output.splitlines() == ["fetch: another run is active"]


def test_fetch_command_workers_flag_sets_the_concurrency(api):
    docs = [open_doc(name, f"https://files.example/{name}.pdf") for name in "abc"]
    write_catalog(*docs)
    lock = threading.Lock()
    in_flight = 0
    peak = 0

    def respond(_request):
        nonlocal in_flight, peak
        with lock:
            in_flight += 1
            peak = max(peak, in_flight)
        threading.Event().wait(0.05)
        with lock:
            in_flight -= 1
        return httpx.Response(200, content=PDF_BYTES)

    for doc in docs:
        api.get(doc.pdf_url).mock(side_effect=respond)

    result = invoke("fetch", "--workers", "1")

    assert result.output.startswith("fetch: 3 fetched")
    assert peak == 1


def test_fetch_command_treats_zero_workers_as_a_usage_error():
    assert invoke("fetch", "--workers", "0").exit_code == 2


def test_extract_command_passes_its_limit_and_summarizes(monkeypatch):
    write_catalog(open_doc("a"), open_doc("b"), open_doc("c"))
    for name in "abc":
        hold_pdf(name)
    fake_pdftotext(monkeypatch, prose("alpha") + "\f", "\f")

    result = invoke("extract", "--limit", "2")

    assert result.exit_code == 0
    assert result.output.splitlines() == [
        "needs-ocr b",
        "extract: 1 extracted, 1 needs ocr, 0 failed, 0 skipped",
    ]


def test_status_command_prints_one_summary_line():
    write_catalog(open_doc(openalex_id="W1"))

    result = invoke("status")

    assert result.exit_code == 0
    assert result.output.splitlines() == [
        "status: 1 docs, 1 resolved, 1 open access, 0 downloaded, 0 extracted, "
        "0 needs ocr, 0 no full text"
    ]


def test_resolve_id_cli_limits_the_catalog_to_the_selected_source(api):
    write_registry([GOLD, CLOSED], [REPORT])
    api.get(f"{OPENALEX}/doi:{GOLD_DOI}").respond(json=load("openalex_gold_pdf"))
    result = invoke("resolve", "--id", GOLD.id)
    assert result.exit_code == 0, result.output
    assert list(catalog()) == [GOLD.id]
    assert "0 reports" in result.output


def test_resolve_unknown_id_cli_reports_the_error_without_catalog_write(api):
    write_registry([GOLD], [REPORT])
    result = invoke("resolve", "--id", "missing")
    assert result.exit_code != 0
    assert "Unknown document ID" in result.output
    assert not get_paths().catalog_papers.exists()
    assert not api.calls
