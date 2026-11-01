"""Tests for the shared foundations that every pipeline stage depends on."""

import pytest

from kb.io import atomic_write_text, read_jsonl, write_jsonl
from kb.models import Segment
from kb.notes import find_wikilinks, read_note, write_note
from kb.textutil import block_id, format_ts, normalize_for_match, parse_ts, safe_title, slugify


def test_slugify_limits_words_and_strips_accents():
    assert slugify("Café: the Grid's FUTURE, Part 2 of 3 now", max_words=6) == (
        "cafe-the-grid-s-future-part"
    )


def test_slugify_empty_input_is_stable():
    assert slugify("!!!") == "untitled"


def test_safe_title_removes_obsidian_forbidden_characters():
    assert safe_title('PJM: "Capacity" [2026] #1 | a/b?') == "PJM Capacity 2026 1 a b"


def test_safe_title_truncates_on_a_word_boundary():
    title = safe_title("word " * 60)
    assert len(title) <= 120
    assert title.endswith("word")


@pytest.mark.parametrize(
    ("value", "expected"),
    [("01:02:03", 3723.0), ("02:03", 123.0), ("45", 45.0), ("00:00:01,500", 1.5)],
)
def test_parse_ts_accepts_common_forms(value, expected):
    assert parse_ts(value) == expected


def test_parse_ts_rejects_garbage():
    with pytest.raises(ValueError):
        parse_ts("not a time")


def test_timestamps_round_trip_into_block_ids():
    assert format_ts(754.9) == "00:12:34"
    assert block_id(754.9) == "t001234"


def test_normalize_for_match_ignores_case_and_punctuation():
    assert normalize_for_match("It’s  the PJM—auction!") == normalize_for_match(
        "it's the pjm auction"
    )


def test_atomic_write_leaves_no_temp_files(tmp_path):
    target = tmp_path / "nested" / "file.txt"
    atomic_write_text(target, "hello")
    assert target.read_text() == "hello"
    assert [path.name for path in target.parent.iterdir()] == ["file.txt"]


def test_jsonl_round_trip(tmp_path):
    path = tmp_path / "rows.jsonl"
    write_jsonl(path, [Segment(text="a", start=1.0), Segment(text="b")])
    assert [row.text for row in read_jsonl(path, Segment)] == ["a", "b"]


def test_read_jsonl_missing_file_is_empty(tmp_path):
    assert read_jsonl(tmp_path / "missing.jsonl", Segment) == []


def test_note_round_trip_keeps_frontmatter_and_body(tmp_path):
    path = tmp_path / "Note.md"
    write_note(path, {"type": "concept", "aliases": ["LMP"]}, "Body with [[Link]].")
    note = read_note(path)
    assert note.meta["aliases"] == ["LMP"]
    assert "[[Link]]" in note.body
    assert note.title == "Note"


def test_find_wikilinks_parses_anchor_and_alias():
    links = find_wikilinks("See [[Volts 2024#^t001234|Volts 12:34]] and ![[Chart]].")
    assert [(link.target, link.anchor, link.alias) for link in links] == [
        ("Volts 2024", "^t001234", "Volts 12:34"),
        ("Chart", None, None),
    ]
