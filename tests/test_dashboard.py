"""Tests for the dashboard generator: the data contract, safety, determinism and the page."""

import base64
import json
import os
import re
import shutil
import subprocess
import sys
import zlib
from html.parser import HTMLParser
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from kb.cli import app
from kb.commands import dashboard as dashboard_command
from kb.config import Paths, get_paths
from kb.dashboard import (
    MAX_PAGE_BYTES,
    build_dashboard,
    embed_json,
    link_targets,
    render_markdown,
    safe_url,
)

REPO = Path(__file__).parents[1]
FIXTURES = Path(__file__).parent / "fixtures" / "dashboard"
VENDOR = REPO / "dashboard" / "vendor"

CAPACITY = "gridtalk-2024-05-22-capacity-markets"
SELECTED_ONLY = "gridtalk-2024-03-10-selected-only"
MINED_ONLY = "gridtalk-2023-01-05-mined-only"
HOSTILE = "</script><script>alert(1)</script>"

TOP_LEVEL = {
    "as_of",
    "stats",
    "pillars",
    "tracks",
    "lessons",
    "labs",
    "markets",
    "atlas",
    "guides",
    "terms",
    "shows",
    "episodes",
    "documents",
    "datasets",
    "evidence",
}
# The contract names dashboard/content/howto.md but gives it no key, so one is added after the rest.
SECTIONS = TOP_LEVEL | {"howto"}
STATS = {
    "shows",
    "shows_with_feed",
    "episodes",
    "selected",
    "selected_hours",
    "transcripts",
    "mined_episodes",
    "papers",
    "reports",
    "books",
    "datasets",
    "documents_with_text",
    "mined_documents",
    "terms",
    "guides",
    "lessons_written",
    "lessons_planned",
    "labs",
}
TRACK = {"id", "title", "title_tr", "summary", "summary_tr", "hue", "lessons"}
# The contract leaves out `bridge`, which tracks.yaml holds and a planned lesson's page shows.
TRACK_LESSON = {"id", "title", "title_tr", "minutes", "status", "labs", "bridge", "bridge_tr"}
LESSON = {
    "id",
    "track",
    "title",
    "minutes",
    "status",
    "as_of",
    "updated",
    "html",
    "headings",
    "labs",
    "sources",
    "quiz",
}
HEADING = {"id", "text", "level"}
# The contract leaves out `date`, but the lesson shape wants each source dated.
SOURCE = {"title", "url", "section", "date"}
QUIZ = {"q", "choices", "answer", "why"}
LAB = {"id", "title", "title_tr", "summary", "summary_tr", "track", "lesson"}
MARKET = {"id", "name", "states", "summary", "facts", "guide"}
FACT = {"label", "value"}
SYSTEM = {"id", "name", "owner", "kind", "url", "access", "auth", "summary", "html"}
CROSSWALK = {"topic", "eptr", "us"}
CROSSWALK_US = {"system", "name", "note"}
GUIDE = {"id", "title", "pillars", "status", "as_of", "html", "headings"}
# The contract leaves out no_autolink, which the page needs to keep everyday words unlinked.
TERM = {"id", "name", "aliases", "definition", "tr", "pillars", "no_autolink"}
SHOW = {
    "id",
    "name",
    "hosts",
    "tier",
    "access",
    "pillars",
    "focus",
    "perspective",
    "episodes",
    "last_episode",
    "url",
}
EPISODE = {
    "id",
    "show",
    "title",
    "date",
    "minutes",
    "transcript",
    "mined",
    "signal",
    "one_liner",
    "summary",
    "url",
}
DOCUMENT = {
    "id",
    "kind",
    "title",
    "authors",
    "year",
    "venue",
    "url",
    "pillars",
    "why",
    "importance",
    "has_text",
    "mined",
    "signal",
    "summary",
}
DATASET = {"id", "name", "publisher", "what", "access", "url", "pillars"}
EVIDENCE_ITEM = {
    "kind",
    "text",
    "pillars",
    "source",
    "source_title",
    "citation",
    "as_of",
    "confidence",
}


@pytest.fixture
def paths(tmp_path, monkeypatch) -> Paths:
    root = tmp_path / "kb"
    shutil.copytree(FIXTURES, root)
    shutil.copytree(REPO / "schemas", root / "schemas")
    monkeypatch.setenv("KB_ROOT", str(root))
    return get_paths()


class _ScriptTags(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.tags: list[dict] = []

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.tags.append(dict(attrs))


def script_tags(page: str) -> list[dict]:
    parser = _ScriptTags()
    parser.feed(page)
    return parser.tags


def page_data(page: str) -> dict:
    match = re.search(r'<script type="application/json" id="kb-data">(.*?)</script>', page, re.S)
    assert match, "the page has no kb-data block"
    value = json.loads(match[1])
    if value.get("encoding") == "deflate-base64":
        return json.loads(zlib.decompress(base64.b64decode(value["data"])))
    return value


def build(paths: Paths, **options) -> tuple[str, dict]:
    report = build_dashboard(paths, **options)
    page = report.output.read_text(encoding="utf-8")
    return page, page_data(page)


def html(text: str, targets: dict | None = None) -> str:
    return render_markdown(text, targets or {}).html


def edit_yaml(path: Path, change) -> None:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(raw)
    path.write_text(yaml.safe_dump(raw, allow_unicode=True, sort_keys=False), encoding="utf-8")


def replace_in(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")


def by_id(entries: list[dict]) -> dict[str, dict]:
    return {entry["id"]: entry for entry in entries}


# The data contract


def test_every_section_matches_the_contract_key_for_key(paths):
    _, data = build(paths)
    assert set(data) == SECTIONS
    assert set(data["howto"]) == {"html", "headings"}
    assert set(data["stats"]) == STATS
    assert all(set(pillar) == {"id", "name"} for pillar in data["pillars"])

    assert data["tracks"]
    for track in data["tracks"]:
        assert set(track) == TRACK
        assert all(set(lesson) == TRACK_LESSON for lesson in track["lessons"])

    assert data["lessons"]
    for lesson_id, lesson in data["lessons"].items():
        assert lesson["id"] == lesson_id
        assert set(lesson) == {"id", "en", "tr"}
        assert lesson["en"] is None
        assert set(lesson["tr"]) == LESSON
        assert all(set(heading) == HEADING for heading in lesson["tr"]["headings"])
        assert all(set(source) == SOURCE for source in lesson["tr"]["sources"])
        assert all(set(question) == QUIZ for question in lesson["tr"]["quiz"])

    assert data["markets"]
    for market in data["markets"]:
        assert set(market) == MARKET
        assert all(set(fact) == FACT for fact in market["facts"])

    assert set(data["atlas"]) == {"systems", "crosswalk"}
    assert all(set(system) == SYSTEM for system in data["atlas"]["systems"])
    for row in data["atlas"]["crosswalk"]:
        assert set(row) == CROSSWALK
        assert all(set(entry) == CROSSWALK_US for entry in row["us"])

    for section, keys in (
        ("labs", LAB),
        ("guides", GUIDE),
        ("terms", TERM),
        ("shows", SHOW),
        ("episodes", EPISODE),
        ("documents", DOCUMENT),
        ("datasets", DATASET),
    ):
        assert data[section], section
        assert all(set(entry) == keys for entry in data[section]), section

    evidence = data["evidence"]
    assert set(evidence) == {"totals", "shown", "items"}
    assert set(evidence["totals"]) == set(evidence["shown"]) == {"claims", "numbers", "predictions"}
    assert evidence["items"]
    assert all(set(item) == EVIDENCE_ITEM for item in evidence["items"])


def test_stats_count_the_repository(paths):
    _, data = build(paths)
    assert data["stats"] == {
        "shows": 2,
        "shows_with_feed": 1,
        "episodes": 4,
        "selected": 2,
        "selected_hours": 1.5,
        "transcripts": 1,
        "mined_episodes": 2,
        "papers": 2,
        "reports": 1,
        "books": 1,
        "datasets": 1,
        "documents_with_text": 1,
        "mined_documents": 1,
        "terms": 4,
        "guides": 2,
        "lessons_written": 1,
        "lessons_planned": 1,
        "labs": 1,
    }


def test_missing_registries_give_empty_sections(tmp_path):
    paths = Paths(tmp_path / "bare")
    report = build_dashboard(paths)
    data = page_data(report.output.read_text(encoding="utf-8"))
    assert set(data) == SECTIONS
    assert data["howto"] == {"html": "", "headings": []}
    assert data["as_of"] == ""
    assert set(data["stats"]) == STATS
    assert not any(data["stats"].values())
    for section in ("pillars", "tracks", "labs", "markets", "guides", "terms", "shows"):
        assert data[section] == [], section
    for section in ("episodes", "documents", "datasets"):
        assert data[section] == [], section
    assert data["lessons"] == {}
    assert data["atlas"] == {"systems": [], "crosswalk": []}
    zero = {"claims": 0, "numbers": 0, "predictions": 0}
    assert data["evidence"] == {"totals": zero, "shown": zero, "items": []}


def test_as_of_comes_from_the_inputs_and_not_the_clock(paths):
    _, data = build(paths)
    assert data["as_of"] == "2026-10-30"


def test_a_section_that_cannot_be_read_costs_only_that_section(paths):
    (paths.dashboard_content / "labs.yaml").write_text("labs: [unclosed", encoding="utf-8")
    report = build_dashboard(paths)
    data = page_data(report.output.read_text(encoding="utf-8"))
    assert data["labs"] == []
    assert data["tracks"]
    assert any("labs.yaml" in warning for warning in report.warnings)


# Registries and their shards


def test_taxonomy_falls_back_to_shards_with_duplicates_removed(paths):
    assert not (paths.registry / "taxonomy.yaml").exists()
    _, data = build(paths)
    terms = by_id(data["terms"])
    assert len(terms) == len(data["terms"]) == 4
    market = terms["capacity-market"]
    assert market["definition"] == "First definition, which wins."
    assert market["pillars"] == ["capacity-adequacy", "wholesale-design"]
    assert terms["effective-load-carrying-capability"]["tr"] == "Etkin yük taşıma kabiliyeti"
    assert market["tr"] == ""


def test_terms_say_which_names_must_stay_unlinked(paths):
    edit_yaml(
        paths.registry / "shards" / "taxonomy" / "capacity-adequacy.yaml",
        lambda raw: raw["concepts"][0].update(no_autolink=["capacity auction"]),
    )
    _, data = build(paths)
    terms = by_id(data["terms"])
    assert terms["capacity-market"]["no_autolink"] == ["capacity auction"]
    assert terms["capacity-market"]["aliases"] == ["capacity auction"]
    assert terms["locational-marginal-price"]["no_autolink"] == []


def test_entities_are_terms_and_their_note_is_the_definition(paths):
    _, data = build(paths)
    entity = by_id(data["terms"])["pjm-interconnection"]
    assert entity["definition"] == "The largest US grid operator."
    assert entity["aliases"] == ["PJM"]


def test_library_falls_back_to_shards_with_duplicates_removed(paths):
    _, data = build(paths)
    documents = by_id(data["documents"])
    assert len(documents) == len(data["documents"]) == 4
    assert documents["joskow2007reliability"]["why"] == "The first entry, which wins."
    assert data["datasets"] == [
        {
            "id": "pjm-dataminer",
            "name": "PJM Data Miner 2",
            "publisher": "PJM",
            "what": "Hourly market data.",
            "access": "open",
            "url": "https://dataminer2.pjm.com",
            "pillars": ["capacity-adequacy"],
        }
    ]


def test_a_merged_registry_replaces_its_shards(paths):
    (paths.registry / "taxonomy.yaml").write_text(
        yaml.safe_dump(
            {
                "pillars": [{"id": "generation", "name": "Generation", "scope": "Plants."}],
                "concepts": [
                    {
                        "name": "Heat Rate",
                        "pillars": ["generation"],
                        "definition": "Fuel per MWh.",
                        "tr": "Isı oranı",
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    (paths.registry / "papers.yaml").write_text(
        yaml.safe_dump({"papers": [{"id": "only", "title": "The Only Paper"}]}),
        encoding="utf-8",
    )
    (paths.registry / "data_sources.yaml").write_text(
        yaml.safe_dump({"data_sources": [{"id": "eia", "name": "EIA"}]}),
        encoding="utf-8",
    )
    _, data = build(paths)
    assert data["pillars"] == [{"id": "generation", "name": "Generation"}]
    assert [term["name"] for term in data["terms"]] == ["Heat Rate"]
    assert data["terms"][0]["tr"] == "Isı oranı"
    assert data["terms"][0]["pillars"] == ["generation"]
    assert [doc["id"] for doc in data["documents"] if doc["kind"] == "paper"] == ["only"]
    assert [dataset["id"] for dataset in data["datasets"]] == ["eia"]


def test_pillars_fall_back_to_the_mining_schema(paths):
    _, data = build(paths)
    assert len(data["pillars"]) == 20
    assert data["pillars"][0] == {"id": "grid-fundamentals", "name": "Grid Fundamentals"}


def test_documents_of_each_kind(paths):
    _, data = build(paths)
    documents = by_id(data["documents"])
    assert documents["joskow2007reliability"] == {
        "id": "joskow2007reliability",
        "kind": "paper",
        "title": "Reliability and Competitive Electricity Markets",
        "authors": ["Paul Joskow", "Jean Tirole"],
        "year": 2007,
        "venue": "RAND Journal of Economics",
        "url": "https://doi.org/10.1111/j.1756-2171.2007.tb00044.x",
        "pillars": ["capacity-adequacy"],
        "why": "The first entry, which wins.",
        "importance": 4,
        "has_text": True,
        "mined": True,
        "signal": 4,
        "summary": "A summary of the paper on reliability and competitive markets.",
    }
    report = documents["pjm-2026-bra"]
    assert (report["kind"], report["venue"], report["importance"]) == ("report", "PJM", 3)
    assert report["authors"] == []
    book = documents["stoft2002power"]
    assert (book["kind"], book["venue"], book["url"]) == ("book", "Wiley", "")
    assert book["authors"] == ["Steven Stoft"]
    assert not (book["has_text"] or book["mined"])
    assert documents["hogan1992contract"]["url"] == ""


# Lessons, tracks and content


def test_a_lesson_without_a_file_is_planned(paths):
    _, data = build(paths)
    assert data["tracks"][0]["lessons"][1] == {
        "id": "ftr-temelleri",
        "title": "FTR temelleri",
        "title_tr": "",
        "bridge_tr": "",
        "minutes": 25,
        "status": "plan",
        "labs": ["ftr-odeme"],
        "bridge": "Türkiye'de iletim hakkı piyasası yok.",
    }
    assert "ftr-temelleri" not in data["lessons"]


def test_a_written_lesson_overrides_its_plan(paths):
    _, data = build(paths)
    assert data["tracks"][0]["lessons"][0] == {
        "id": "lmp-bilesenleri",
        "title": "Planlanan başlık",
        "title_tr": "LMP'nin üç bileşeni",
        "bridge_tr": "",
        "minutes": 20,
        "status": "taslak",
        "labs": ["lmp-3bara"],
        "bridge": "Türkiye'de tek PTF var.",
    }


def test_tracks_carry_their_order_and_hue(paths):
    _, data = build(paths)
    assert [track["id"] for track in data["tracks"]] == ["fiyat", "kapasite"]
    assert [track["hue"] for track in data["tracks"]] == [2, 2]
    assert data["tracks"][1]["summary"] == "Kapasite mekanizmasından RPM'e."


def test_a_lesson_is_rendered_with_its_metadata(paths):
    _, data = build(paths)
    lesson = data["lessons"]["lmp-bilesenleri"]["tr"]
    assert lesson["track"] == "fiyat"
    assert lesson["as_of"] == "2026-10-30"
    assert lesson["labs"] == ["lmp-3bara"]
    body = lesson["html"]
    assert '<div class="kopru">' in body
    assert '<div class="formul">' in body
    assert '<div class="math block">' in body
    assert r"LMP_i = \lambda + MCC_i + MLC_i" in body
    assert '<div class="lab-embed" data-lab="lmp-3bara"></div>' in body
    assert r'<span class="math">\lambda</span>' in body


def test_lesson_sources_keep_their_section_and_lose_bad_links(paths):
    _, data = build(paths)
    assert data["lessons"]["lmp-bilesenleri"]["tr"]["sources"] == [
        {
            "title": "PJM Manual 28: Operating Agreement Accounting",
            "url": "https://example.com/m28.pdf",
            "section": "5.1",
            "date": "2026-03-01",
        },
        {"title": "Kötü bağlantı", "url": "", "section": "1", "date": ""},
    ]


def test_a_quiz_question_with_a_bad_answer_is_dropped_and_reported(paths):
    report = build_dashboard(paths)
    data = page_data(report.output.read_text(encoding="utf-8"))
    assert data["lessons"]["lmp-bilesenleri"]["tr"]["quiz"] == [
        {
            "q": "LMP kaç bileşenden oluşur?",
            "choices": ["Bir", "İki", "Üç"],
            "answer": 2,
            "why": "Enerji, tıkanıklık ve kayıp.",
        }
    ]
    assert any("lmp-bilesenleri" in warning for warning in report.warnings)


def test_a_lesson_status_other_than_the_two_allowed_reads_as_taslak(paths):
    lesson = paths.dashboard_content / "lessons" / "tr" / "lmp-bilesenleri.md"
    replace_in(lesson, "status: taslak", "status: verified")
    _, data = build(paths)
    assert data["lessons"]["lmp-bilesenleri"]["tr"]["status"] == "taslak"
    assert data["tracks"][0]["lessons"][0]["status"] == "taslak"


def test_a_lesson_outside_the_curriculum_is_kept_and_reported(paths):
    stray = paths.dashboard_content / "lessons" / "kayip-ders.md"
    stray.write_text("---\ntitle: Kayıp ders\ntrack: fiyat\n---\n\nMetin.\n", encoding="utf-8")
    report = build_dashboard(paths)
    data = page_data(report.output.read_text(encoding="utf-8"))
    assert data["lessons"]["kayip-ders"]["tr"]["title"] == "Kayıp ders"
    assert any("kayip-ders" in warning for warning in report.warnings)


def test_a_lesson_that_cannot_be_read_stays_planned(paths):
    lesson = paths.dashboard_content / "lessons" / "tr" / "lmp-bilesenleri.md"
    lesson.write_text("---\ntitle: [unclosed\n---\n\nMetin.\n", encoding="utf-8")
    report = build_dashboard(paths)
    data = page_data(report.output.read_text(encoding="utf-8"))
    assert data["lessons"] == {}
    assert data["tracks"][0]["lessons"][0]["status"] == "plan"
    assert any("lmp-bilesenleri" in warning for warning in report.warnings)


def test_labs_markets_and_atlas_come_from_content(paths):
    _, data = build(paths)
    assert data["labs"] == [
        {
            "id": "lmp-3bara",
            "title": "3 baralı LMP",
            "title_tr": "",
            "summary_tr": "",
            "summary": "Üç baralı bir ağda LMP hesabı.",
            "track": "fiyat",
            "lesson": "lmp-bilesenleri",
        }
    ]
    markets = by_id(data["markets"])
    assert markets["pjm"]["guide"] == "wholesale-power-market-design-field-guide"
    assert markets["pjm"]["states"] == ["PA", "NJ", "OH"]
    assert markets["pjm"]["facts"] == [{"label": "Zirve yük", "value": "165 GW"}]
    assert markets["ercot"]["guide"] == ""

    systems = by_id(data["atlas"]["systems"])
    assert "<strong>PTF</strong>" in systems["pjm-dataminer"]["html"]
    assert systems["kirik-baglanti"]["url"] == ""
    assert data["atlas"]["crosswalk"] == [
        {
            "topic": "Gün öncesi fiyat",
            "eptr": "PTF",
            "us": [
                {
                    "system": "pjm-dataminer",
                    "name": "da_hrl_lmps",
                    "note": "Bara bazında saatlik LMP.",
                }
            ],
        }
    ]


def test_the_howto_text_is_rendered(paths):
    (paths.dashboard_content / "howto.md").write_text(
        "## Sayfa\n\n[[LMP|Fiyat]] için `kb` komutu.\n", encoding="utf-8"
    )
    _, data = build(paths)
    assert data["howto"]["headings"] == [{"id": "h-sayfa", "text": "Sayfa", "level": 2}]
    assert '<a href="#terim-locational-marginal-price">Fiyat</a>' in data["howto"]["html"]


def test_without_a_howto_file_its_section_is_empty(paths):
    report = build_dashboard(paths)
    data = page_data(report.output.read_text(encoding="utf-8"))
    assert data["howto"] == {"html": "", "headings": []}
    assert not any("howto" in warning for warning in report.warnings)


def test_content_may_be_a_bare_list(paths):
    (paths.dashboard_content / "labs.yaml").write_text(
        "- id: tek-lab\n  title: Tek lab\n", encoding="utf-8"
    )
    _, data = build(paths)
    assert [lab["id"] for lab in data["labs"]] == ["tek-lab"]


# Podcasts


def test_episodes_hold_selected_or_mined_only(paths):
    _, data = build(paths)
    assert [episode["id"] for episode in data["episodes"]] == [
        CAPACITY,
        SELECTED_ONLY,
        MINED_ONLY,
    ]
    assert data["stats"]["episodes"] == 4


def test_an_episode_joins_catalog_transcript_and_extraction(paths):
    _, data = build(paths)
    episodes = by_id(data["episodes"])
    assert episodes[CAPACITY] == {
        "id": CAPACITY,
        "show": "gridtalk",
        "title": "Capacity Markets Explained",
        "date": "2024-05-22",
        "minutes": 60,
        "transcript": "asr-parakeet",
        "mined": True,
        "signal": 5,
        "one_liner": "Why capacity prices jumped in the last PJM auction.",
        "summary": "A long summary of the argument about capacity prices.",
        "url": "https://example.com/ep1",
    }
    selected = episodes[SELECTED_ONLY]
    assert (selected["minutes"], selected["transcript"], selected["url"]) == (30, "", "")
    assert (selected["mined"], selected["signal"], selected["one_liner"]) == (False, 0, "")
    assert episodes[MINED_ONLY]["minutes"] == 0


def test_a_selection_row_outside_the_catalog_is_skipped_and_reported(paths):
    with paths.selection.open("a", encoding="utf-8") as stream:
        stream.write('{"rank":3,"episode_id":"gone","duration_sec":600}\n')
    report = build_dashboard(paths)
    data = page_data(report.output.read_text(encoding="utf-8"))
    assert "gone" not in {episode["id"] for episode in data["episodes"]}
    assert data["stats"]["selected"] == 3
    assert any("catalog" in warning for warning in report.warnings)


def test_shows_count_the_whole_catalog(paths):
    _, data = build(paths)
    shows = by_id(data["shows"])
    grid = shows["gridtalk"]
    assert (grid["episodes"], grid["last_episode"]) == (4, "2024-05-22")
    assert grid["url"] == "https://example.com/gridtalk"
    assert grid["hosts"] == ["Ada Example"]
    quiet = shows["quiet-show"]
    assert (quiet["episodes"], quiet["last_episode"], quiet["url"]) == (0, "", "")


# Evidence


def test_evidence_covers_claims_numbers_predictions_and_findings(paths):
    _, data = build(paths)
    evidence = data["evidence"]
    assert evidence["totals"] == {"claims": 3, "numbers": 1, "predictions": 1}
    assert evidence["shown"] == evidence["totals"]
    assert [item["kind"] for item in evidence["items"]] == [
        "claim",
        "number",
        "prediction",
        "claim",
        "claim",
    ]
    assert [item["source"] for item in evidence["items"]] == [
        CAPACITY,
        CAPACITY,
        CAPACITY,
        "joskow2007reliability",
        MINED_ONLY,
    ]


def test_evidence_items_carry_their_source_and_citation(paths):
    _, data = build(paths)
    claim, number, prediction, finding, untimed = data["evidence"]["items"]
    assert claim == {
        "kind": "claim",
        "text": "Capacity prices rose tenfold in one auction.",
        "pillars": ["capacity-adequacy"],
        "source": CAPACITY,
        "source_title": "Capacity Markets Explained",
        "citation": "Grid Talk 12:34",
        "as_of": "2024-05-22",
        "confidence": "high",
    }
    assert number["text"] == "PJM capacity price: 269.92 $/MW-day (PJM, as of 2025)"
    assert (number["as_of"], number["citation"]) == ("2025", "Grid Talk 1:02:03")
    assert number["confidence"] == ""
    assert prediction["text"] == "Prices will stay high through 2027."
    assert finding["text"] == "Price caps create a missing money problem."
    assert finding["source_title"] == "Reliability and Competitive Electricity Markets"
    assert finding["citation"] == "Joskow 2007 p. 12"
    assert finding["as_of"] == "2007"
    assert untimed["citation"] == "Grid Talk ¶12"


def test_evidence_from_a_placeholder_timeline_is_cited_untimed(paths):
    transcript = paths.transcripts / "gridtalk" / f"{CAPACITY}.json"
    data = json.loads(transcript.read_text(encoding="utf-8"))
    data["source"] = "publisher-rss"
    data["segments"] = [
        {"start": i, "end": i + 1, "speaker": None, "text": f"Paragraph {i}."} for i in range(120)
    ]
    transcript.write_text(json.dumps(data), encoding="utf-8")
    catalog = paths.catalog_episodes / "gridtalk.jsonl"
    rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
    for row in rows:
        if row["id"] == CAPACITY:
            row["duration_sec"] = 3600
    catalog.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")

    _, built = build(paths)
    citations = {item["text"]: item["citation"] for item in built["evidence"]["items"]}
    assert citations["Capacity prices rose tenfold in one auction."] == "Grid Talk untimed"
    assert "Grid Talk ¶12" in citations.values()


def test_a_broken_extraction_is_skipped(paths):
    (paths.mined_episodes / "broken.json").write_text("{not json", encoding="utf-8")
    (paths.mined_episodes / "listed.json").write_text("[1, 2]", encoding="utf-8")
    bad_shapes = {"claims": "none", "signal": "high", "numbers": [3], "predictions": None}
    (paths.mined_episodes / "odd.json").write_text(json.dumps(bad_shapes), encoding="utf-8")
    _, data = build(paths)
    assert data["evidence"]["totals"] == {"claims": 3, "numbers": 1, "predictions": 1}


# The size cap


def test_the_size_cap_keeps_the_strongest_evidence_and_records_real_totals(paths):
    full = build_dashboard(paths)
    cap = full.total - 150
    report = build_dashboard(paths, max_bytes=cap)
    page = report.output.read_bytes()
    assert len(page) == report.total <= cap
    evidence = page_data(page.decode("utf-8"))["evidence"]
    assert evidence["totals"] == {"claims": 3, "numbers": 1, "predictions": 1}
    assert 0 < sum(evidence["shown"].values()) < 5
    assert sum(evidence["shown"].values()) == len(evidence["items"])
    assert MINED_ONLY not in {item["source"] for item in evidence["items"]}
    assert CAPACITY in {item["source"] for item in evidence["items"]}


def test_a_page_too_large_without_evidence_is_rejected(paths):
    with pytest.raises(ValueError, match="budget of 1000"):
        build_dashboard(paths, max_bytes=1000)
    assert not paths.dashboard_output.exists()


def test_the_limit_is_the_page_contract_limit():
    assert MAX_PAGE_BYTES == 16_000_000


# Untrusted data


def test_a_hostile_title_cannot_escape_the_json_block(paths):
    clean = len(script_tags(build_dashboard(paths).output.read_text(encoding="utf-8")))
    replace_in(
        paths.catalog_episodes / "gridtalk.jsonl",
        "Capacity Markets Explained",
        HOSTILE,
    )
    replace_in(
        paths.registry / "shards" / "library" / "capacity-adequacy.yaml",
        "Reliability and Competitive Electricity Markets",
        HOSTILE,
    )
    page, data = build(paths)
    assert len(script_tags(page)) == clean
    assert "<script>alert(1)" not in page
    assert by_id(data["episodes"])[CAPACITY]["title"] == HOSTILE
    assert by_id(data["documents"])["joskow2007reliability"]["title"] == HOSTILE
    assert data["evidence"]["items"][0]["source_title"] == HOSTILE


def test_embedded_json_escapes_what_could_end_a_script():
    dangerous = "<>&" + chr(0x2028) + chr(0x2029)
    text = embed_json({"a": dangerous})
    assert text == '{"a":"\\u003c\\u003e\\u0026\\u2028\\u2029"}'
    assert json.loads(text) == {"a": dangerous}


def test_embedded_json_keeps_turkish_letters_and_survives_a_lone_surrogate():
    assert embed_json("şğıİ") == '"şğıİ"'
    embed_json("\ud83d").encode("utf-8")


@pytest.mark.parametrize(
    "url",
    ["https://example.com/a?b=c#d", "http://example.com", "HTTPS://EXAMPLE.COM/x"],
)
def test_web_urls_pass(url):
    assert safe_url(url) == url


@pytest.mark.parametrize(
    "url",
    [
        "javascript:alert(1)",
        " JaVaScRiPt:alert(1)",
        "java\nscript:alert(1)",
        "data:text/html,<script>alert(1)</script>",
        "vbscript:msgbox(1)",
        "ftp://example.com/file",
        "file:///etc/passwd",
        "//example.com",
        "/relative/path",
        "https://",
        "http://exa mple.com",
        'https://example.com/"onmouseover="alert(1)',
        "",
        None,
        5,
    ],
)
def test_everything_else_is_dropped(url):
    assert safe_url(url) == ""


def test_a_javascript_url_is_dropped_everywhere(paths):
    edit_yaml(
        paths.registry / "shards" / "library" / "capacity-adequacy.yaml",
        lambda raw: raw["datasets"][0].update(url="javascript:alert(1)"),
    )
    page, data = build(paths)
    assert by_id(data["shows"])["quiet-show"]["url"] == ""
    assert by_id(data["episodes"])[SELECTED_ONLY]["url"] == ""
    assert data["datasets"][0]["url"] == ""
    assert "javascript:alert" not in page


# Markdown


def test_dollar_amounts_stay_text():
    rendered = html("Paid $269.92/MW-day and $300 in total.")
    assert "math" not in rendered
    assert "$269.92/MW-day and $300" in rendered


def test_a_price_after_a_digit_is_not_math():
    assert "math" not in html("Spot 20$/MWh ve vadeli 30$/MWh oldu.")


def test_a_closing_dollar_needs_text_on_its_left():
    assert "math" not in html("a $x $ b")


def test_inline_math_keeps_its_tex_as_text():
    assert html(r"Fiyat $\lambda_i$ olur.") == (
        '<p>Fiyat <span class="math">\\lambda_i</span> olur.</p>\n'
    )


def test_math_can_open_a_line_that_ends_in_a_digit():
    assert '<span class="math">x</span>' in html("$x$ değeri 5")


def test_math_text_is_escaped():
    assert '<span class="math">a&lt;b</span>' in html("$a<b$ olsun.")


def test_display_math_is_a_block():
    rendered = html("$$\n\\sum_i x_i < 1\n$$\n")
    assert rendered == '<div class="math block">\\sum_i x_i &lt; 1</div>\n'


@pytest.mark.parametrize("name", ["kopru", "formul", "ornek", "veri", "dikkat"])
def test_containers_become_classed_blocks(name):
    assert html(f"::: {name}\nMetin\n:::\n") == f'<div class="{name}">\n<p>Metin</p>\n</div>\n'


def test_an_unknown_container_stays_text():
    assert "<div" not in html("::: uyari\nMetin\n:::\n")


def test_a_lab_embed_is_a_block():
    assert html("{{lab:lmp-3bara}}") == '<div class="lab-embed" data-lab="lmp-3bara"></div>\n'


def test_a_lab_embed_ends_a_paragraph():
    assert html("Metin\n{{lab:lmp-3bara}}\n") == (
        '<p>Metin</p>\n<div class="lab-embed" data-lab="lmp-3bara"></div>\n'
    )


def test_a_lab_id_with_markup_stays_text():
    rendered = html('{{lab:"><img src=x onerror=alert(1)>}}')
    assert "lab-embed" not in rendered
    assert "<img" not in rendered


def test_github_tables_render():
    rendered = html("| A | B |\n|---|---|\n| 1 | 2 |\n")
    assert "<th>A</th>" in rendered
    assert "<td>2</td>" in rendered


def test_a_table_takes_the_page_table_style_and_leaves_its_wrapper_to_the_page():
    rendered = html("| A |\n|---|\n| 1 |\n")
    assert rendered.startswith('<table class="data-table">')
    assert "table-wrap" not in rendered


def test_raw_html_is_off():
    rendered = html('<script>alert(1)</script>\n\n<b onclick="x()">kalın</b>')
    assert "<script" not in rendered
    assert "<b " not in rendered
    assert "&lt;b onclick" in rendered


@pytest.mark.parametrize(
    ("source", "kept"),
    [
        ("[metin](javascript:alert(1))", "metin"),
        ("[metin](data:text/html;base64,AAAA)", "metin"),
        ("[metin](/relative)", "metin"),
        ("[metin][ref]\n\n[ref]: vbscript:x", "metin"),
    ],
)
def test_links_keep_only_web_urls(source, kept):
    rendered = html(source)
    assert "<a " not in rendered
    assert kept in rendered
    assert "javascript:" not in rendered


def test_web_links_open_in_a_new_tab():
    assert html("[PJM](https://pjm.com/a)") == (
        '<p><a href="https://pjm.com/a" target="_blank" rel="noopener noreferrer">PJM</a></p>\n'
    )


def test_images_become_their_alt_text():
    rendered = html("![Harita](https://example.com/tracker.png)")
    assert "<img" not in rendered
    assert "tracker.png" not in rendered
    assert "Harita" in rendered


def test_a_comment_line_is_dropped():
    assert html("Önce\n\n<!--PART2-->\n\nSonra") == "<p>Önce</p>\n<p>Sonra</p>\n"


def test_block_anchors_are_dropped():
    assert html("Bir iddia. ^t001234") == "<p>Bir iddia.</p>\n"
    assert html("Bir iddia. ^p0012\nDevamı") == "<p>Bir iddia.\nDevamı</p>\n"


def test_a_caret_in_text_stays():
    assert "x ^2" in html("Birim x ^2")


TARGETS = link_targets(
    guides=[{"id": "grid-guide", "title": "Grid Fundamentals Field Guide"}],
    terms=[{"id": "lmp", "name": "Locational Marginal Price", "aliases": ["LMP"]}],
)


def test_wikilinks_to_guides_and_terms_become_app_links():
    rendered = html("[[Grid Fundamentals Field Guide]] ve [[LMP|fiyat]]", TARGETS)
    assert '<a href="#rehber-grid-guide">Grid Fundamentals Field Guide</a>' in rendered
    assert '<a href="#terim-lmp">fiyat</a>' in rendered


def test_a_wikilink_to_an_unknown_note_is_plain_text():
    assert html("[[Unknown Note]] ve [[Other|metin]]", TARGETS) == "<p>Unknown Note ve metin</p>\n"


def test_block_references_are_dropped_from_wikilinks():
    rendered = html("[[Volts 2024 Title (Transcript)#^t001234|Volts 12:34]]", TARGETS)
    assert rendered == "<p>Volts 12:34</p>\n"
    known = html("[[Locational Marginal Price#^t001234|fiyat]]", TARGETS)
    assert known == '<p><a href="#terim-lmp">fiyat</a></p>\n'


def test_a_wikilink_label_is_text():
    rendered = html("[[Unknown|<img src=x onerror=alert(1)>]]", TARGETS)
    assert "<img" not in rendered


def test_a_wikilink_in_a_table_keeps_its_label():
    rendered = html("| A |\n|---|\n| [[Locational Marginal Price\\|LMP]] |\n", TARGETS)
    assert '<td><a href="#terim-lmp">LMP</a></td>' in rendered


def test_a_wikilink_in_code_stays_literal():
    assert "<code>[[LMP]]</code>" in html("`[[LMP]]`", TARGETS)


def test_heading_ids_are_ascii_and_unique():
    rendered = render_markdown("## Nasıl çalışır\n\n### İlk şart\n\n## Nasıl çalışır\n", {})
    assert rendered.headings == [
        {"id": "h-nasil-calisir", "text": "Nasıl çalışır", "level": 2},
        {"id": "h-ilk-sart", "text": "İlk şart", "level": 3},
        {"id": "h-nasil-calisir-2", "text": "Nasıl çalışır", "level": 2},
    ]
    assert '<h2 id="h-nasil-calisir">' in rendered.html


def test_a_heading_with_inline_markup_lists_its_plain_text():
    rendered = render_markdown("## **Kalın** $x$ ve [[LMP|fiyat]]\n", TARGETS)
    assert rendered.headings[0]["text"] == "Kalın x ve fiyat"


def test_guides_link_to_guides_and_terms_they_know(paths):
    _, data = build(paths)
    guides = by_id(data["guides"])
    guide = guides["capacity-markets-and-resource-adequacy-field-guide"]
    assert guide["title"] == "Capacity Markets and Resource Adequacy Field Guide"
    assert (guide["status"], guide["as_of"]) == ("draft", "2026-10-20")
    assert guide["pillars"] == ["capacity-adequacy"]
    assert [heading["text"] for heading in guide["headings"]] == [
        "The Short Version",
        "The Price",
    ]
    body = guide["html"]
    assert (
        '<a href="#rehber-wholesale-power-market-design-field-guide">'
        "Wholesale Power Market Design Field Guide</a>"
    ) in body
    assert '<a href="#terim-locational-marginal-price">LMP</a>' in body
    assert '<a href="#terim-pjm-interconnection">PJM</a>' in body
    assert "a missing note" in body
    assert "No Such Note" not in body
    assert "[[" not in body
    assert "$269.92/MW-day and $300" in body
    assert '<div class="math block">' in body


# The page


def test_the_page_follows_the_page_contract(paths):
    page, _ = build(paths)
    assert page.startswith("<!doctype html>")
    assert '<html lang="en">' in page
    assert "<title>US Energy Knowledge Base</title>" in page[:8192]
    assert 'name="viewport"' in page[:8192]
    assert "viewport-fit=cover" in page[:8192]
    assert '<meta charset="utf-8">' in page[:1024]


GUTTERS = (
    "padding-left: max(16px, env(safe-area-inset-left, 0px));",
    "padding-right: max(16px, env(safe-area-inset-right, 0px));",
)
SIDES_META = '<meta name="claude:viewport-fit-sides" content="cover">'


@pytest.mark.parametrize(
    ("rules", "expected"),
    [
        ((), False),
        (GUTTERS[:1], False),
        (GUTTERS[1:], False),
        (GUTTERS, True),
    ],
)
def test_the_sides_meta_needs_both_gutters(paths, rules, expected):
    with (paths.dashboard_app / "30-layout.css").open("w", encoding="utf-8") as stream:
        stream.write("body {" + " ".join(rules) + "}\n")
    page, _ = build(paths)
    assert (SIDES_META in page) is expected


def test_vendored_fonts_become_base64_font_faces(paths):
    page, _ = build(paths)
    latin = paths.dashboard_vendor / "fonts" / "barlow" / "barlow-latin-400-normal.woff2"
    encoded = base64.b64encode(latin.read_bytes()).decode("ascii")
    assert f"data:font/woff2;base64,{encoded}" in page
    assert 'font-family:"Barlow";font-style:normal;font-weight:400' in page
    assert 'font-family:"Source Serif 4";font-style:italic;font-weight:400' in page
    assert "U+0000-00FF,U+0131" in page
    assert "U+0100-02BA" in page


def test_katex_css_is_inlined_with_woff2_only(paths):
    page, _ = build(paths)
    font = paths.dashboard_vendor / "katex" / "fonts" / "KaTeX_Main-Regular.woff2"
    encoded = base64.b64encode(font.read_bytes()).decode("ascii")
    assert f'src:url(data:font/woff2;base64,{encoded}) format("woff2")' in page
    assert "url(fonts/" not in page
    assert "truetype" not in page


def test_assets_come_in_the_specified_order(paths):
    page, _ = build(paths)
    positions = [
        page.index("@font-face"),
        page.index(".katex{"),
        page.index(".core {"),
        page.index(".extra {"),
        page.index("window.katex"),
        page.index("window.KB ="),
        page.index("addEventListener"),
        page.index("KB.registerLab"),
        page.index('id="kb-data"'),
    ]
    assert positions == sorted(positions)


def test_inlined_script_text_cannot_close_its_tag(paths):
    page, _ = build(paths)
    assert len(script_tags(page)) == 5
    assert "<\\/script> stays inside this string" in page


def test_a_missing_vendor_folder_is_reported(tmp_path):
    report = build_dashboard(Paths(tmp_path / "bare"))
    assert any("KaTeX" in warning for warning in report.warnings)


# Determinism


def test_two_builds_are_byte_identical(paths):
    first = build_dashboard(paths).output.read_bytes()
    second = build_dashboard(paths).output.read_bytes()
    assert first == second


def test_builds_do_not_depend_on_the_hash_seed(paths):
    pages = []
    for seed in ("1", "2"):
        env = {**os.environ, "KB_ROOT": str(paths.root), "PYTHONHASHSEED": seed}
        subprocess.run(
            [sys.executable, "-m", "kb.cli", "dashboard", "build"],
            env=env,
            check=True,
            capture_output=True,
        )
        pages.append(paths.dashboard_output.read_bytes())
    assert pages[0] == pages[1]


# The command


def test_the_command_prints_the_output_and_each_section(paths):
    result = CliRunner().invoke(app, ["dashboard", "build"])
    assert result.exit_code == 0, result.output
    assert str(paths.dashboard_output) in result.output
    for section in TOP_LEVEL:
        assert section in result.output
    assert paths.dashboard_output.exists()


def test_the_open_flag_opens_the_page(paths, monkeypatch):
    calls = []
    monkeypatch.setattr(dashboard_command.subprocess, "run", lambda args, **_: calls.append(args))
    result = CliRunner().invoke(app, ["dashboard", "build", "--open"])
    assert result.exit_code == 0, result.output
    assert calls == [["open", str(paths.dashboard_output)]]


def test_without_the_flag_nothing_opens(paths, monkeypatch):
    calls = []
    monkeypatch.setattr(dashboard_command.subprocess, "run", lambda args, **_: calls.append(args))
    CliRunner().invoke(app, ["dashboard", "build"])
    assert calls == []


def test_the_command_fails_when_the_page_is_over_the_limit(paths, monkeypatch):
    monkeypatch.setattr(dashboard_command, "MAX_PAGE_BYTES", 1000)
    result = CliRunner().invoke(app, ["dashboard", "build"])
    assert result.exit_code == 1


# The vendored assets in the repo


def test_vendor_keeps_licences_and_a_readme():
    assert (VENDOR / "README.md").is_file()
    for family in (
        "fflate",
        "katex",
        "fonts/barlow",
        "fonts/barlow-semi-condensed",
        "fonts/source-serif-4",
    ):
        assert (VENDOR / family / "LICENSE").is_file(), family


def test_vendor_holds_woff2_fonts_only():
    assert len(list((VENDOR / "katex" / "fonts").glob("*"))) == 20
    assert not [path for path in VENDOR.rglob("*") if path.suffix in (".ttf", ".woff")]


@pytest.mark.parametrize(
    ("family", "faces"),
    [
        ("barlow", ("400-normal", "500-normal", "600-normal")),
        ("barlow-semi-condensed", ("400-normal", "500-normal", "600-normal")),
        ("source-serif-4", ("400-normal", "400-italic", "600-normal")),
    ],
)
def test_vendor_has_both_subsets_of_every_face(family, faces):
    expected = {
        f"{family}-{subset}-{face}.woff2" for subset in ("latin", "latin-ext") for face in faces
    }
    found = {path.name for path in (VENDOR / "fonts" / family).glob("*.woff2")}
    assert found == expected


def test_the_real_vendor_folder_inlines_completely(paths):
    shutil.rmtree(paths.dashboard_vendor)
    shutil.copytree(VENDOR, paths.dashboard_vendor)
    page, _ = build(paths)
    assert page.count("data:font/woff2;base64,") == 38
    assert "url(fonts/" not in page
    assert ".ttf" not in page


# Bilingual source and transport regression coverage.


def language_lesson(paths, language, text=None):
    root = paths.dashboard_content / "lessons"
    path = root / language / "lmp-bilesenleri.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    if text is None:
        text = (root / "tr" / "lmp-bilesenleri.md").read_text(encoding="utf-8")
    path.write_text(text, encoding="utf-8")
    return path


def test_bilingual_lessons_keep_full_actual_variants_and_unique_counts(paths):
    tr = language_lesson(paths, "tr")
    english = tr.read_text(encoding="utf-8").replace(
        "LMP'nin üç bileşeni", "The three LMP components"
    )
    english = english.replace("status: taslak", "status: dogrulandi").replace(
        "as_of: 2026-10-30", "as_of: 2026-10-31"
    )
    english = english.replace("minutes: 20", "minutes: 20\nupdated: 2026-11-01")
    language_lesson(paths, "en", english)
    _, data = build(paths)
    lesson = data["lessons"]["lmp-bilesenleri"]
    assert set(lesson) == {"id", "en", "tr"}
    assert lesson["en"]["status"] == "dogrulandi"
    assert lesson["en"]["updated"] == "2026-11-01"
    assert lesson["en"]["as_of"] == "2026-10-31"
    assert lesson["tr"]["status"] == "taslak"
    assert lesson["tr"]["title"] == "LMP'nin üç bileşeni"
    assert lesson["en"]["sources"] == lesson["tr"]["sources"]
    assert data["stats"]["lessons_written"] == 1
    assert data["as_of"] == "2026-10-31"


@pytest.mark.parametrize(
    "invalid", ["", "---\ntitle: [broken\n---\nBody", "---\ntitle: Empty\n---\n   "]
)
def test_unusable_translation_is_absent_while_turkish_remains(paths, invalid):
    language_lesson(paths, "tr")
    language_lesson(paths, "en", invalid)
    _, data = build(paths)
    assert data["lessons"]["lmp-bilesenleri"]["en"] is None
    assert data["lessons"]["lmp-bilesenleri"]["tr"]["html"]


def test_language_folder_has_priority_over_legacy_flat_file(paths):
    flat = paths.dashboard_content / "lessons" / "lmp-bilesenleri.md"
    flat.write_text("---\ntitle: Legacy loses\n---\nOld body", encoding="utf-8")
    language_lesson(paths, "tr", "---\ntitle: Folder wins\n---\nActual body")
    _, data = build(paths)
    assert data["lessons"]["lmp-bilesenleri"]["tr"]["title"] == "Folder wins"
    assert data["lessons"]["lmp-bilesenleri"]["en"] is None


def test_catalogues_preserve_both_language_labels(paths):
    edit_yaml(
        paths.dashboard_content / "tracks.yaml",
        lambda raw: raw["tracks"][0].update(
            title="Pricing", title_tr="Fiyat", summary="Prices", summary_tr="Fiyatlar"
        ),
    )
    edit_yaml(
        paths.dashboard_content / "tracks.yaml",
        lambda raw: raw["tracks"][0]["lessons"][1].update(
            title="FTR basics", title_tr="FTR temelleri", bridge_tr="Türkçe açıklama"
        ),
    )
    edit_yaml(
        paths.dashboard_content / "labs.yaml",
        lambda raw: raw["labs"][0].update(
            title="LMP lab", title_tr="LMP deneyi", summary_tr="Türkçe özet"
        ),
    )
    _, data = build(paths)
    assert data["tracks"][0]["title_tr"] == "Fiyat"
    assert data["tracks"][0]["summary_tr"] == "Fiyatlar"
    assert data["tracks"][0]["lessons"][1]["title"] == "FTR basics"
    assert data["tracks"][0]["lessons"][1]["title_tr"] == "FTR temelleri"
    assert data["tracks"][0]["lessons"][1]["bridge_tr"] == "Türkçe açıklama"
    assert data["labs"][0]["title_tr"] == "LMP deneyi"
    assert data["labs"][0]["summary_tr"] == "Türkçe özet"


@pytest.mark.parametrize(
    "old,new",
    [
        ("answer: 2", "answer: 1"),
        ('choices: ["Bir", "İki", "Üç"]', 'choices: ["Bir", "İki", "Üç", "Dört"]'),
    ],
)
def test_bilingual_quiz_shape_or_answer_disagreement_rejects_build(paths, old, new):
    tr = language_lesson(paths, "tr")
    language_lesson(paths, "en", tr.read_text(encoding="utf-8").replace(old, new))
    with pytest.raises(ValueError, match="quiz.*lmp-bilesenleri|lmp-bilesenleri.*quiz"):
        build_dashboard(paths)


def test_build_uses_deterministic_deflate_transport(paths):
    first, decoded = build(paths)
    second, again = build(paths)
    assert first == second
    assert decoded == again
    match = re.search(r'<script type="application/json" id="kb-data">(.*?)</script>', first, re.S)
    packed = json.loads(match[1])
    assert packed["encoding"] == "deflate-base64"
    assert isinstance(packed["data"], str)
    assert '<html lang="en">' in first
    assert "<title>US Energy Knowledge Base</title>" in first


def test_mandatory_content_over_budget_rejects_without_replacing_output(paths):
    report = build_dashboard(paths)
    before = report.output.read_bytes()
    with pytest.raises(ValueError, match="budget"):
        build_dashboard(paths, max_bytes=100)
    assert report.output.read_bytes() == before


def test_distributed_page_includes_offline_decoder_and_its_license(paths):
    shutil.copytree(VENDOR / "fflate", paths.dashboard_vendor / "fflate")
    page, _ = build(paths)
    assert "unzlibSync" in page
    assert "Copyright (c) 2023 Arjun Barrett" in page
    assert "THE SOFTWARE IS PROVIDED" in page


def write_quiz_variant(root, language, *, answer="1", quiz=None, header=None):
    path = root / "dashboard" / "content" / "lessons" / language / "example.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    if quiz is None:
        quiz = (
            "  - q: First\n    choices: [A, B]\n    answer: " + answer + "\n"
            "  - q: Second\n    choices: [A, B]\n    answer: 0\n"
        )
    if header is None:
        header = "title: Example\nquiz:\n" + quiz
    path.write_text("---\n" + header + "\n---\nBody", encoding="utf-8")
    return path


@pytest.mark.parametrize("answer", ["true", "1.0"])
def test_bilingual_quiz_rejects_answer_types_equal_only_under_python_coercion(tmp_path, answer):
    from kb.dashboard import _lessons, _Run

    write_quiz_variant(tmp_path, "tr")
    write_quiz_variant(tmp_path, "en", answer=answer)
    with pytest.raises(ValueError, match="example.*quiz"):
        _lessons(_Run(Paths(tmp_path)), {})


@pytest.mark.parametrize("part", ["questions", "choices"])
def test_bilingual_quiz_rejects_different_normalized_source_positions(tmp_path, part):
    from kb.dashboard import _lessons, _Run

    if part == "questions":
        first = "  - q: First\n    choices: [A, B]\n    answer: 0\n"
        turkish, english = "  - null\n" + first, first + "  - null\n"
    else:
        turkish = "  - q: First\n    choices: [A, B, null]\n    answer: 0\n"
        english = "  - q: First\n    choices: [A, null, B]\n    answer: 0\n"
    write_quiz_variant(tmp_path, "tr", quiz=turkish)
    write_quiz_variant(tmp_path, "en", quiz=english)
    with pytest.raises(ValueError, match="example.*quiz"):
        _lessons(_Run(Paths(tmp_path)), {})


@pytest.mark.parametrize(
    "header", ["- invalid\n- metadata", "invalid metadata", "42", "true", "null"]
)
@pytest.mark.parametrize("with_quiz", [True, False])
def test_nonmapping_translation_frontmatter_remains_absent(tmp_path, header, with_quiz):
    from kb.dashboard import _lessons, _Run

    write_quiz_variant(tmp_path, "tr", header=None if with_quiz else "title: Example\nquiz: []")
    write_quiz_variant(tmp_path, "en", header=header)
    run = _Run(Paths(tmp_path))
    lessons = _lessons(run, {})
    assert lessons["example"]["en"] is None
    assert lessons["example"]["tr"]["title"] == "Example"
    assert lessons["example"]["tr"]["html"] == "<p>Body</p>\n"
    assert any("en/example.md" in message and "mapping" in message for message in run.warnings)


def test_one_language_keeps_existing_invalid_quiz_filter_and_headerless_support(tmp_path):
    from kb.dashboard import _lessons, _Run

    path = write_quiz_variant(tmp_path, "en", answer="true")
    run = _Run(Paths(tmp_path))
    lessons = _lessons(run, {})
    assert lessons["example"]["tr"] is None
    assert [question["q"] for question in lessons["example"]["en"]["quiz"]] == ["Second"]
    assert any("question 1" in message for message in run.warnings)
    path.write_text("Headerless legacy lesson", encoding="utf-8")
    lessons = _lessons(_Run(Paths(tmp_path)), {})
    assert lessons["example"]["en"]["html"] == "<p>Headerless legacy lesson</p>\n"


@pytest.mark.parametrize("language", ["en", "tr", "de", "<script>", None, True])
def test_crosswalk_serializer_preserves_only_supported_name_language(paths, language):
    from kb.dashboard import _atlas, _Run

    edit_yaml(
        paths.dashboard_content / "atlas.yaml",
        lambda raw: raw["crosswalk"][0]["us"][0].update(name_lang=language),
    )
    entry = _atlas(_Run(paths), {})["crosswalk"][0]["us"][0]
    if language in ("en", "tr"):
        assert entry["name_lang"] == language
    else:
        assert "name_lang" not in entry
    assert entry["name"] == "da_hrl_lmps"


def test_real_atlas_crosswalk_name_languages_survive_loading():
    from kb.dashboard import _atlas, _Run

    turkish = {
        "Doğrudan kamu eşdeğeri bulunmadı",
        "Aynı piyasa yapısı bulunmadı",
        "Özel kaynak schedules",
        "Kamu kapsamı dışındaki unit schedules",
        "Bütün filoyu kapsayan açık KUDÜP bulunmadı",
        "Tek merkezî destek havuzu eşdeğeri bulunmadı",
        "Aynı fiyatlı PFK ürünü bulunmadı",
        "Energy-only yapı",
        "Kamu fatura eşdeğeri yok",
        "Kaynağa özel Python metotları",
        "Parquet / sürümlü federal tablolar",
    }
    rows = [row for topic in _atlas(_Run(Paths(REPO)), {})["crosswalk"] for row in topic["us"]]
    names = {row["name"] for row in rows}
    assert turkish <= names
    assert {"Day-Ahead LMP CSV", "Statewide DA energy schedule", "da_hrl_lmps"} <= names
    for row in rows:
        assert row["name_lang"] == ("tr" if row["name"] in turkish else "en"), row["name"]


@pytest.mark.parametrize("language", ["en", "tr"])
def test_lesson_preserves_explicit_bibliography_metadata_language(paths, language):
    text = language_lesson(paths, "tr").read_text(encoding="utf-8")
    language_lesson(
        paths, "en", text.replace("---\n", f"---\nsource_metadata_lang: {language}\n", 1)
    )
    _, data = build(paths)
    variants = data["lessons"]["lmp-bilesenleri"]
    assert variants["en"]["source_metadata_lang"] == language
    assert variants["en"]["sources"] == variants["tr"]["sources"]
    assert "source_metadata_lang" not in variants["tr"]


@pytest.mark.parametrize("invalid", ["fr", None, ["tr"], {"lang": "tr"}, True])
def test_invalid_bibliography_language_does_not_change_lesson_contract(paths, invalid):
    text = language_lesson(paths, "tr").read_text(encoding="utf-8")
    field = yaml.safe_dump({"source_metadata_lang": invalid})
    language_lesson(paths, "en", text.replace("---\n", "---\n" + field, 1))
    _, data = build(paths)
    variant = data["lessons"]["lmp-bilesenleri"]["en"]
    assert "source_metadata_lang" not in variant
    assert variant["html"]
