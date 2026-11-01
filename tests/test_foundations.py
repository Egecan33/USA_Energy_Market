"""Tests for the shared foundations that every pipeline stage depends on."""

import time

import pytest

from kb.io import atomic_write_text, read_jsonl, write_jsonl
from kb.models import Segment
from kb.notes import find_wikilinks, read_note, write_note
from kb.textutil import (
    block_id,
    decode_references,
    format_ts,
    html_to_text,
    normalize_for_match,
    parse_ts,
    printable_line,
    safe_title,
    slugify,
)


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


LONG_REFERENCES = [f"&#{'9' * 5000};", f"&#{'9' * 5000}", f"&#x{'f' * 5000};"]


@pytest.mark.parametrize("reference", LONG_REFERENCES)
def test_safe_title_survives_a_reference_too_long_for_int(reference):
    assert safe_title(f"Grid {reference} news").startswith("Grid")


def test_safe_title_leaves_a_bare_ampersand_word_alone():
    assert safe_title("Rates &not costs") == "Rates &not costs"


# Terminal output


@pytest.mark.parametrize(
    "control",
    ["\x00", "\x07", "\x1b", "\x7f", "\x9b", "\x9d", "‏", "‮", "⁦", " "],
)
def test_printable_line_leaves_nothing_a_terminal_would_act_on(control):
    assert printable_line(f"Grid{control}[2J news") == "Grid [2J news"


def test_printable_line_keeps_text_on_one_line():
    assert printable_line(" one\n two\t\r\n  three ") == "one two three"


def test_printable_line_keeps_other_scripts_and_symbols():
    assert printable_line("Café 東京 ¶ €5 ⚡") == "Café 東京 ¶ €5 ⚡"


# Character references


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("AT&amp;T", "AT&T"),
        ("Foo&nbsp;Bar", "Foo\xa0Bar"),
        ("&#8217;", "’"),
        ("&#x2019;", "’"),
        ("&#xD83D;", "�"),
        ("&amp;lt;", "&lt;"),  # One level at a time, so the text it hides stays hidden.
        ("Q&A and R&D", "Q&A and R&D"),
        ("Rates &not costs", "Rates &not costs"),
        ("&nosuchname;", "&nosuchname;"),
    ],
)
def test_decode_references_decodes_complete_references_only(text, expected):
    assert decode_references(text) == expected


@pytest.mark.parametrize("reference", LONG_REFERENCES)
def test_decode_references_leaves_a_reference_too_long_for_int(reference):
    assert decode_references(reference) == reference


# html_to_text


@pytest.mark.parametrize(
    "text",
    [
        "When reserves fall <2,300 MW prices hit >$1000/MWh.",
        "reserves < 2,300 MW and prices > $1000",
        "p<0.05 and q>0.1",
        "load <$5 and >$3",
        "gas<coal and power>gas",
        "a<b and c>d",
        "reserves <LOLE target and prices >cap",
        "if a <b then c=d and e> f",
        "load<cap required by FERC>x",
        "a<b open-source c>d",
        "see <https://example.com/a> for more",
        "Ann Lee <ann@example.com> wrote",
        "visit <www.example.com> now",
        "I <3 PJM >:)",
        "tail <",
        "<<<<<",
        "an unclosed <p comment",
        "an unclosed <!-- comment",
        "an unclosed <a href='x' tag",
    ],
)
def test_html_to_text_keeps_brackets_that_are_not_markup(text):
    assert html_to_text(text) == text


@pytest.mark.parametrize(
    ("markup", "expected"),
    [
        ("<b>bold</b> text", "bold text"),
        ("<p>one</p><p>two</p>", "one\n\ntwo"),
        ("one<br>two<BR/>three<br />four", "one\ntwo\nthree\nfour"),
        ("<div>one</div>two<li>three", "one\ntwo\nthree"),
        ("<p class='intro'>one</p>", "one"),
        ('<a href="https://x.example/?a=1&amp;b=2">link</a>', "link"),
        ("<a href='x' target=_blank>link</a>", "link"),
        ('<a\n  href="x"\n>link</a>', "link"),
        ('<a href = "x">link</a>', "link"),
        ('<a href="x"class="y">link</a>', "link"),
        ('<img src="a.png"/>after', "after"),
        ('<a title="a > b" href="x">link</a>', "link"),
        ('<a title="a < b" href="x">link</a>', "link"),
        ('<div data-json=\'{"a": "<b>"}\'>text</div>', "text"),
        ("<td nowrap>cell</td>", "cell"),
        ("<details open>more</details>", "more"),
        ('<td nowrap class="x">cell</td>', "cell"),
        ('<video controls src="a.mp4"></video>after', "after"),
        ("<video controls autoplay muted></video>after", "after"),
        ("<video controls ></video>after", "after"),
        ("<img ismap src=a.png>after", "after"),
        ("<input disabled>after", "after"),
        ("<input disabled/>after", "after"),
        ("<o:p>word</o:p>", "word"),
        ('<mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML">x</mml:math>', "x"),
        ("</p >after", "after"),
        ("<!-- note -->after", "after"),
        ("<!-- a <b> c > d -->after", "after"),
        ("<!--[if mso]><xml>x</xml><![endif]-->after", "after"),
        ("<!-- one --> kept <!-- two -->", "kept"),
        ("<!DOCTYPE html><p>after</p>", "after"),
        ('<?xml version="1.0"?>after', "after"),
    ],
)
def test_html_to_text_strips_real_markup(markup, expected):
    assert html_to_text(markup) == expected


def test_html_to_text_reads_escaped_markup_as_text():
    assert html_to_text("&lt;b&gt; marks bold &amp;lt;") == "<b> marks bold &lt;"


def test_html_to_text_keeps_text_around_a_stray_bracket_and_real_tags():
    assert html_to_text("<p>load < 5 <b>GW</b></p><p>Prices >$30</p>") == (
        "load < 5 GW\n\nPrices >$30"
    )


@pytest.mark.parametrize("reference", LONG_REFERENCES)
def test_html_to_text_survives_a_reference_too_long_for_int(reference):
    assert html_to_text(f"<p>a {reference} b</p>") == f"a {reference} b"


HOSTILE_UNITS = [
    "<",
    "< ",
    "<p",
    "<p ",
    "</",
    "</div ",
    "<a b",
    "<a b=",
    '<a b="',
    "<a b='",
    "<a b=\"'",
    "<a b='\"",
    '<a b="c" ',
    "<a b=\" c=' d=\" e='",
    "<a open ",
    "open ",
    "<!",
    "<!-",
    "<!--",
    "<!-- x ",
    "<?",
    "<?x ",
    "<!x ",
]


@pytest.mark.parametrize("unit", HOSTILE_UNITS)
@pytest.mark.parametrize("ending", ["", ">", "<p>", '">', "'>", "-->"], ids=repr)
def test_html_to_text_is_linear_in_what_never_closes(unit, ending):
    markup = unit * (200_000 // len(unit)) + ending

    started = time.perf_counter()
    html_to_text(markup)

    assert time.perf_counter() - started < 2


@pytest.mark.parametrize(
    "markup",
    [
        "<a" + " " * 200_000 + "<b" + " " * 200_000 + "x=",
        "<a " + "open " * 100_000,
        ("<a " + "open " * 100) * 1000,
    ],
    ids=["spaces", "one-long-run-of-attributes", "many-runs-of-attributes"],
)
def test_html_to_text_is_linear_inside_a_tag(markup):
    started = time.perf_counter()
    html_to_text(markup)
    assert time.perf_counter() - started < 2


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
