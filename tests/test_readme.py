"""Tests for the self-updating parts of the README."""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from xml.etree import ElementTree

import pytest
import yaml

from kb.config import Paths
from kb.readme import (
    README_END,
    README_START,
    THEMES,
    Numbers,
    board_svg,
    build_readme,
    collect,
    hero_svg,
    region,
)

TODAY = date(2026, 11, 2)
PAGE = f"# Title\n\nBefore.\n\n{README_START}\nold\n{README_END}\n\nAfter.\n"


def write_yaml(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(value), encoding="utf-8")


@pytest.fixture
def paths(tmp_path: Path) -> Paths:
    paths = Paths(tmp_path)
    (tmp_path / "README.md").write_text(PAGE, encoding="utf-8")
    write_yaml(
        paths.registry / "podcasts.yaml",
        {"shows": [{"id": "a", "rss": "https://x", "pillars": ["p1"]}, {"id": "b"}]},
    )
    write_yaml(paths.registry / "papers.yaml", {"papers": [{"id": "x", "pillars": ["p1"]}]})
    write_yaml(paths.registry / "reports.yaml", {"reports": [{"id": "y", "pillars": ["p2"]}]})
    write_yaml(paths.registry / "books.yaml", {"books": [{"id": "z", "pillars": []}]})
    write_yaml(paths.registry / "data_sources.yaml", {"datasets": [{"id": "d"}]})
    write_yaml(
        paths.registry / "taxonomy.yaml",
        {
            "pillars": [{"id": "p1", "name": "Pillar | One"}, {"id": "p2", "name": "Two"}],
            "concepts": [{"name": "LMP", "pillars": ["p1", "p2"]}],
            "entities": [{"name": "PJM"}, {"name": "MISO"}],
        },
    )
    paths.catalog_episodes.mkdir(parents=True)
    (paths.catalog_episodes / "a.jsonl").write_bytes(b"{}\n{}\n{}\n")
    paths.selection.write_text(
        '{"duration_sec":3600}\n{"duration_sec":7200}\n{"duration_sec":null}\n', encoding="utf-8"
    )
    for name, source in (("one", "publisher-rss"), ("two", "asr-parakeet"), ("three", "asr-x")):
        file = paths.transcripts / "a" / f"{name}.json"
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps({"episode_id": name, "source": source}), encoding="utf-8")
    write_yaml(
        paths.dashboard_content / "tracks.yaml",
        {"tracks": [{"lessons": [{"id": "lmp"}, {"id": "ftr"}]}]},
    )
    write_yaml(paths.dashboard_content / "labs.yaml", {"labs": [{"id": "one"}, {"id": "two"}]})
    (paths.dashboard_content / "lessons").mkdir()
    (paths.dashboard_content / "lessons" / "lmp.md").write_text("x", encoding="utf-8")
    (paths.dashboard_content / "lessons" / "stray.md").write_text("x", encoding="utf-8")
    paths.dashboard_labs.mkdir()
    (paths.dashboard_labs / "one.js").write_text("x", encoding="utf-8")
    paths.field_guides.mkdir(parents=True)
    (paths.field_guides / "Guide.md").write_text("x", encoding="utf-8")
    paths.system.mkdir(parents=True)
    (paths.system / "Log.md").write_text("x", encoding="utf-8")
    return paths


def test_collect_counts_what_the_repo_holds(paths):
    numbers = collect(paths, TODAY)
    assert (numbers.shows, numbers.feeds, numbers.episodes) == (2, 1, 3)
    assert (numbers.selected, numbers.selected_hours) == (3, 3)
    assert numbers.transcripts == 3
    assert numbers.sources == {"publisher-rss": 1, "asr-parakeet": 1, "asr-x": 1}
    assert numbers.documents == 3
    assert numbers.fetchable == 2
    assert (numbers.concepts, numbers.entities, numbers.datasets) == (1, 2, 1)
    assert numbers.notes == 1, "system notes do not count"


def test_only_planned_lessons_and_labs_count(paths):
    numbers = collect(paths, TODAY)
    assert (numbers.lessons_written, numbers.lessons_planned) == (1, 2)
    assert (numbers.labs_built, numbers.labs_planned) == (1, 2)


def test_language_variants_count_unique_planned_lessons(paths):
    lessons = paths.dashboard_content / "lessons"
    for language in ("en", "tr"):
        (lessons / language).mkdir()
        (lessons / language / "lmp.md").write_text("body", encoding="utf-8")
    (lessons / "en" / "ftr.md").write_text("body", encoding="utf-8")
    (lessons / "tr" / "stray.md").write_text("body", encoding="utf-8")
    numbers = collect(paths, TODAY)
    assert (numbers.lessons_written, numbers.lessons_planned) == (2, 2)


def test_pillar_rows_count_each_kind(paths):
    first, second = collect(paths, TODAY).pillars
    assert (first.shows, first.documents, first.concepts) == (1, 1, 1)
    assert (second.shows, second.documents, second.concepts) == (0, 1, 1)


def test_build_rewrites_only_the_marked_region(paths):
    report = build_readme(paths, today=TODAY)
    text = (paths.root / "README.md").read_text(encoding="utf-8")
    assert report.readme == "updated"
    assert text.startswith("# Title\n\nBefore.\n\n")
    assert text.endswith("\n\nAfter.\n")
    assert "old" not in text
    assert "2026-11-02" in text


def test_a_second_build_changes_nothing(paths):
    build_readme(paths, today=TODAY)
    before = {file: file.read_bytes() for file in paths.root.rglob("*") if file.is_file()}
    assert build_readme(paths, today=TODAY).readme == "unchanged"
    after = {file: file.read_bytes() for file in paths.root.rglob("*") if file.is_file()}
    assert before == after


def test_an_empty_repo_still_builds(tmp_path):
    (tmp_path / "README.md").write_text(PAGE, encoding="utf-8")
    report = build_readme(Paths(tmp_path), today=TODAY)
    assert report.readme == "updated"
    assert report.numbers.shows == 0


@pytest.mark.parametrize("state", ["missing", "no markers"])
def test_a_page_without_markers_is_left_alone(paths, state):
    page = paths.root / "README.md"
    if state == "missing":
        page.unlink()
    else:
        page.write_text("# Plain\n", encoding="utf-8")
    assert build_readme(paths, today=TODAY).readme == state
    assert not page.exists() or page.read_text(encoding="utf-8") == "# Plain\n"


@pytest.mark.parametrize("theme", sorted(THEMES))
def test_images_are_valid_and_self_contained(paths, theme):
    build_readme(paths, today=TODAY)
    for name in ("hero", "board"):
        text = (paths.root / "docs" / "assets" / f"{name}-{theme}.svg").read_text(encoding="utf-8")
        root = ElementTree.fromstring(text)
        assert root.tag.endswith("svg")
        assert "<script" not in text
        addresses = re.findall(r"https?://[^\s\"')]+", text)
        assert set(addresses) == {"http://www.w3.org/2000/svg"}


def test_a_breaker_closes_when_its_feeder_has_content():
    empty = hero_svg(Numbers(as_of="2026-11-02", notes=3), "dark", "")
    assert empty.count('class="closed"') == 1
    assert empty.count('class="open"') == 2
    numbers = Numbers(
        as_of="2026-11-02", notes=3, lessons_written=1, lessons_planned=2, mined_episodes=1
    )
    full = hero_svg(numbers, "dark", "")
    assert full.count('class="closed"') == 3
    assert full.count('class="open"') == 0


def test_a_board_row_closes_only_at_its_goal():
    pillars = ()
    done = Numbers(as_of="x", shows=2, feeds=2, pillars=pillars)
    part = Numbers(as_of="x", shows=2, feeds=1, pillars=pillars)
    assert board_svg(done, "light", "").count('class="closed"') == 1
    assert board_svg(part, "light", "").count('class="closed"') == 0


def test_a_goal_of_zero_draws_no_bar():
    svg = board_svg(Numbers(as_of="x"), "light", "")
    assert 'class="fill"' not in svg
    ElementTree.fromstring(svg)


def test_more_done_than_the_goal_stays_inside_the_track():
    svg = board_svg(Numbers(as_of="x", selected=2, transcripts=9), "light", "")
    assert re.search(r'class="fill"[^>]*width="420"', svg)
    assert "9 of 2" in svg


def test_the_region_merges_local_speech_engines_and_escapes_table_cells(paths):
    text = region(collect(paths, TODAY))
    assert '"Local speech-to-text" : 2' in text
    assert '"Publisher feeds" : 1' in text
    assert "| Pillar   One | 1 | 1 | 1 |" in text


def test_no_transcripts_means_no_pie():
    assert "mermaid" not in region(Numbers(as_of="x"))
