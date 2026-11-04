"""Tests for transcript acquisition, tiers 1 to 3. Nothing here touches the network."""

import base64
import errno
import gzip
import io
import json
import os
import random
import signal
import subprocess
import sys
import threading
import time
import tracemalloc
import zipfile
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import httpx
import pytest
import respx
import yaml
import yt_dlp
from typer.testing import CliRunner

import kb.http
from kb.commands.transcripts import app as transcripts_cli
from kb.config import get_paths
from kb.corrections import Correction, fingerprint, load_corrections
from kb.http import get_text, is_transient, make_client
from kb.io import (
    append_jsonl,
    atomic_write_json,
    atomic_write_text,
    read_jsonl_dicts,
    read_model,
    write_jsonl,
)
from kb.models import Episode, Segment, Show, Transcript, TranscriptRef
from kb.paragraphs import to_paragraphs
from kb.selection import ScoredEpisode, selection_rows
from kb.textutil import format_ts
from kb.transcripts import pipeline, tier_rss, tier_web, tier_youtube
from kb.transcripts.common import Found, TierContext, TierFailed, describe
from kb.transcripts.gate import page_paywall, passes_gate
from kb.transcripts.parsers import (
    parse_any,
    parse_html_transcript,
    parse_plain_text,
    parse_podcast_json,
    parse_srt,
    parse_vtt,
    visible_text,
)
from kb.transcripts.store import has_transcript, save_transcript, transcript_path

FIXTURES = Path(__file__).parent / "fixtures" / "transcripts"
SENTENCE = "we need more transmission because load growth keeps outrunning what the grid can move"


def fixture(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


@pytest.fixture
def paths(tmp_path, monkeypatch):
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    return get_paths()


def speech(words: int, speakers: tuple[str | None, ...] = (None,)) -> list[Segment]:
    """Exactly `words` words of speech in short segments, cycling through `speakers`."""
    vocabulary = SENTENCE.split()
    spoken = [vocabulary[index % len(vocabulary)] for index in range(words)]
    return [
        Segment(speaker=speakers[turn % len(speakers)], text=" ".join(spoken[index : index + 40]))
        for turn, index in enumerate(range(0, words, 40))
    ]


def make_episode(slug: str = "queues", show: str = "volts", **fields) -> Episode:
    defaults = {"title": slug, "date": date(2024, 5, 22), "duration_sec": 600}
    return Episode(
        id=f"{show}-2024-05-22-{slug}", show_id=show, guid=slug, **{**defaults, **fields}
    )


# parse_vtt


def test_vtt_reads_cues_and_skips_header_note_style_and_cue_ids():
    segments = parse_vtt(fixture("voices.vtt"))
    assert segments[0] == Segment(
        start=1.0, end=4.0, speaker="David Roberts", text="Welcome to the show."
    )
    assert not any("note" in segment.text.lower() for segment in segments)
    assert not any("cue" in segment.text and "{" in segment.text for segment in segments)


def test_vtt_accepts_minute_timestamps_voice_classes_and_entities():
    segment = parse_vtt(fixture("voices.vtt"))[1]
    assert (segment.start, segment.end) == (4.0, 7.5)
    assert segment.speaker == "David Roberts"
    assert segment.text == "Today we cover PJM & MISO."


def test_vtt_joins_the_lines_of_one_cue():
    assert parse_vtt(fixture("voices.vtt"))[2].text == "Thanks for having me. Glad to be here."


def test_vtt_cue_without_a_voice_keeps_the_current_speaker():
    segment = parse_vtt(fixture("voices.vtt"))[3]
    assert segment.speaker == "Jesse Jenkins"
    assert segment.text == "The cue with no voice tag carries on."


def test_vtt_cue_with_two_voices_becomes_two_segments():
    david, jesse = parse_vtt(fixture("voices.vtt"))[4:]
    assert (david.speaker, david.text) == ("David Roberts", "Great.")
    assert (jesse.speaker, jesse.text) == ("Jesse Jenkins", "Yes.")
    assert (jesse.start, jesse.end) == (11.0, 12.0)


def test_vtt_name_prefix_sets_the_speaker():
    text = (
        "WEBVTT\n\n00:01.000 --> 00:02.000\nDavid Roberts: Hello.\n\n"
        "00:02.000 --> 00:03.000\nHi.\n"
    )
    assert [(s.speaker, s.text) for s in parse_vtt(text)] == [
        ("David Roberts", "Hello."),
        ("David Roberts", "Hi."),
    ]


def test_vtt_cue_with_one_name_per_line_becomes_two_segments():
    text = "WEBVTT\n\n00:01.000 --> 00:03.000\n- Alice Smith: Hello.\n- Bob Jones: Hi there.\n"
    assert [(s.speaker, s.text) for s in parse_vtt(text)] == [
        ("Alice Smith", "Hello."),
        ("Bob Jones", "Hi there."),
    ]


def test_vtt_drops_caption_speaker_change_arrows():
    text = "WEBVTT\n\n00:01.000 --> 00:02.000\n&gt;&gt; Welcome back.\n"
    assert parse_vtt(text)[0].text == "Welcome back."


def test_vtt_without_cues_is_empty():
    assert parse_vtt("WEBVTT\n\nNOTE nothing here\n") == []


# Rolling captions


def test_rolling_captions_keep_each_word_once():
    text = " ".join(segment.text for segment in parse_vtt(fixture("rolling.vtt")))
    assert text == "welcome to the show today we talk about the grid"


def test_rolling_captions_date_new_words_from_the_cue_that_added_them():
    segments = parse_vtt(fixture("rolling.vtt"))
    assert [(segment.start, segment.text) for segment in segments] == [
        (0.16, "welcome to the show"),
        (2.32, "today we talk about"),
        (4.96, "the grid"),
    ]


def test_captions_that_grow_word_by_word_keep_each_word_once():
    cues = ["hello", "hello everyone", "hello everyone and", "hello everyone and welcome"]
    lines = ["WEBVTT", ""]
    for second, cue in enumerate(cues):
        lines += [f"00:0{second}.000 --> 00:0{second + 1}.000", cue, ""]
    assert " ".join(s.text for s in parse_vtt("\n".join(lines))) == "hello everyone and welcome"


def test_a_word_repeated_across_a_cue_boundary_is_real_speech():
    text = "WEBVTT\n\n00:01.000 --> 00:02.000\nand I\n\n00:02.000 --> 00:03.000\nI think so\n"
    assert " ".join(s.text for s in parse_vtt(text)) == "and I I think so"


def test_the_same_words_from_another_speaker_are_not_a_repeat():
    text = (
        "WEBVTT\n\n00:01.000 --> 00:02.000\n<v Alice>Yes.</v>\n\n"
        "00:02.000 --> 00:03.000\n<v Bob>Yes.</v>\n"
    )
    assert [(s.speaker, s.text) for s in parse_vtt(text)] == [("Alice", "Yes."), ("Bob", "Yes.")]


def test_srt_rolling_captions_are_also_deduplicated():
    text = (
        "1\n00:00:01,000 --> 00:00:02,000\nthe queue is long\n\n"
        "2\n00:00:02,000 --> 00:00:03,000\nthe queue is long\nand getting longer\n"
    )
    assert " ".join(s.text for s in parse_srt(text)) == "the queue is long and getting longer"


# parse_srt


def test_srt_reads_timing_and_name_prefixes():
    segments = parse_srt(fixture("speakers.srt"))
    assert segments[0] == Segment(
        start=1.0, end=3.5, speaker="David Roberts", text="Welcome back."
    )
    assert segments[2].speaker == "Jesse Jenkins"


def test_srt_strips_markup_and_joins_lines_under_the_current_speaker():
    segment = parse_srt(fixture("speakers.srt"))[1]
    assert segment.speaker == "David Roberts"
    assert segment.text == "Queues keep growing across every region."


def test_srt_reads_hour_timestamps_and_font_tags():
    segment = parse_srt(fixture("speakers.srt"))[3]
    assert (segment.start, segment.end) == (3608.0, 3609.25)
    assert segment.text == "And that is the problem."


def test_srt_handles_byte_order_mark_and_crlf():
    text = "\ufeff1\r\n00:00:01,000 --> 00:00:02,000\r\nHello.\r\n\r\n"
    assert parse_srt(text) == [Segment(start=1.0, end=2.0, text="Hello.")]


# parse_podcast_json


def test_podcast_json_reads_speaker_timing_and_body():
    segments = parse_podcast_json(fixture("podcast2.json"))
    assert segments[0] == Segment(
        start=0.5, end=3.25, speaker="Shayle Kann", text="Welcome to the show."
    )
    assert segments[1].text == "Today, transmission."


def test_podcast_json_accepts_numeric_strings():
    segment = parse_podcast_json(fixture("podcast2.json"))[2]
    assert (segment.start, segment.end) == (6.0, 9.5)


def test_podcast_json_tolerates_missing_speaker_and_bad_timing_and_drops_blank_bodies():
    segments = parse_podcast_json(fixture("podcast2.json"))
    assert segments[3].speaker is None
    assert (segments[4].speaker, segments[4].start) == (None, None)
    assert len(segments) == 5


def test_word_level_json_keeps_genuinely_repeated_words():
    text = (
        '{"segments": [{"startTime": 1, "endTime": 2, "body": "no"},'
        '{"startTime": 2, "endTime": 3, "body": "no"}]}'
    )
    assert [segment.text for segment in parse_podcast_json(text)] == ["no", "no"]


def test_podcast_json_rejects_infinite_timing():
    text = '{"segments": [{"startTime": 1e999, "endTime": NaN, "body": "Hi."}]}'
    assert parse_podcast_json(text) == [Segment(text="Hi.")]


def test_podcast_json_drops_half_of_a_split_emoji():
    # A word-level exporter can split an emoji into two segments. Half of one has no UTF-8 form.
    text = '{"segments": [{"speaker": "Alice\\ud83d", "body": "before \\ud83d after"}]}'
    assert parse_podcast_json(text) == [Segment(speaker="Alice", text="before after")]


@pytest.mark.parametrize(
    "text", ['{"error": "not found"}', '{"segments": "none"}', '{"segments": [1, null]}', "[1, 2]"]
)
def test_json_that_is_not_a_transcript_gives_nothing(text):
    assert parse_podcast_json(text) == []


# parse_html_transcript


def test_html_transcript_reads_name_prefixes_from_paragraphs():
    markup = (
        "<div><p><strong>David Roberts:</strong> Hello &amp; welcome.</p>"
        "<p>More from David.</p><p><b>Jesse Jenkins:</b> Thanks.</p></div>"
    )
    assert [(s.speaker, s.text) for s in parse_html_transcript(markup)] == [
        ("David Roberts", "Hello & welcome."),
        ("David Roberts", "More from David."),
        ("Jesse Jenkins", "Thanks."),
    ]


def test_html_transcript_reads_podcasting_cite_and_time_tags():
    segments = parse_html_transcript(fixture("cite_time.html"))
    assert (segments[0].speaker, segments[0].start) == ("Stephen Lacey", 0.0)
    assert (segments[1].speaker, segments[1].start) == ("Katherine Hamilton", 12.0)
    assert segments[2].text == "Let's talk about rate cases."
    assert (segments[3].speaker, segments[3].start) == ("Stephen Lacey", 3785.0)
    assert segments[3].text == "Rates & bills it is."


def test_html_transcript_drops_head_script_and_style():
    text = " ".join(segment.text for segment in parse_html_transcript(fixture("cite_time.html")))
    assert "tracker" not in text
    assert "color" not in text
    assert "Transcript of Episode 12" not in text


@pytest.mark.parametrize("markup", ["", "<!-- nothing -->", "<?xml version='1.0'?>"])
def test_html_with_no_content_gives_nothing(markup):
    assert parse_html_transcript(markup) == []


# parse_plain_text


def test_plain_text_tracks_speakers_across_lines():
    segments = parse_plain_text(fixture("plain.txt"))
    assert [(s.speaker, s.text) for s in segments[:3]] == [
        ("David Roberts", "Hello and welcome."),
        ("David Roberts", "This line wraps from the turn above."),
        ("Jesse Jenkins", "Thanks for having me."),
    ]


def test_plain_text_reads_a_leading_timestamp():
    assert parse_plain_text("[00:01:02] Jesse Jenkins: Thanks.")[0].start == 62.0


def test_a_timestamp_carries_to_the_lines_after_it_so_the_transcript_stays_timed():
    segments = parse_plain_text("[00:10] Alice Smith: One.\nTwo.\n[00:20] Bob Jones: Three.")
    assert [segment.start for segment in segments] == [10.0, 10.0, 20.0]


def monologue(paragraphs: int = 40) -> list[str]:
    return [f"This is paragraph {index} of a talk about the grid." for index in range(paragraphs)]


def as_transcript(segments: list[Segment]) -> Transcript:
    fetched_at = datetime(2026, 11, 1, tzinfo=UTC)
    return Transcript(
        episode_id="e", source="publisher-rss", fetched_at=fetched_at, segments=segments
    )


def test_a_title_above_timed_text_leaves_every_paragraph_citable_by_time():
    stamped = [f"[00:{index:02d}:00] Alice Smith: Sentence {index}." for index in range(30)]
    segments = parse_plain_text("\n".join(["Transcript of Episode 12", *stamped]))
    assert all(segment.start is not None for segment in segments)
    assert segments[0].start == segments[1].start == 0.0
    assert to_paragraphs(as_transcript(segments))[0].block == "t000000"


def test_a_chapter_list_above_untimed_text_is_not_its_timing():
    lines = ["[00:00] Intro", "[12:00] Markets", "[58:00] Outro", *monologue()]
    segments = parse_plain_text("\n".join(lines))
    assert {segment.start for segment in segments} == {None}
    assert to_paragraphs(as_transcript(segments))[0].block == "p0001"


def test_a_chapter_list_below_untimed_text_is_not_its_timing():
    lines = [*monologue(), "[00:00] Intro", "[12:00] Markets", "[58:00] Outro"]
    assert {s.start for s in parse_plain_text("\n".join(lines))} == {None}


def test_one_stamp_above_untimed_text_is_not_its_timing():
    lines = ["(00:00) Intro", *monologue()]
    assert {s.start for s in parse_plain_text("\n".join(lines))} == {None}


def test_stamps_on_a_few_of_the_lines_still_time_the_text_they_run_through():
    lines = [
        line
        for index in range(20)
        for line in (f"[00:{index:02d}:00] Alice Smith: One.", "Two.", "Three.")
    ]
    segments = parse_plain_text("\n".join(lines))
    assert [segment.start for segment in segments[:4]] == [0.0, 0.0, 0.0, 60.0]
    assert segments[-1].start == 19 * 60.0


@pytest.mark.parametrize(
    "line",
    [
        "Note: this line is an editor's aside and not a speaker.",
        "The answer is simple: build more wires.",
        "See https://example.com/grid: it has the data.",
    ],
)
def test_plain_text_keeps_lines_that_only_look_like_speaker_prefixes(line):
    segments = parse_plain_text(fixture("plain.txt"))
    assert line in [segment.text for segment in segments]


def test_clock_time_in_a_sentence_is_not_a_speaker_prefix():
    assert parse_plain_text("Alice 10:30 is when it starts.")[0].speaker is None


def test_a_clock_time_opening_a_sentence_is_not_a_timestamp():
    segment = parse_plain_text("10:30 is when the auction opens.")[0]
    assert (segment.start, segment.text) == (None, "10:30 is when the auction opens.")


def test_plain_text_ignores_a_byte_order_mark():
    assert parse_plain_text("\ufeffDavid Roberts: Hello.")[0].speaker == "David Roberts"


@pytest.mark.parametrize(
    ("line", "speaker", "start"),
    [
        ("David Roberts (00:12): Hello.", "David Roberts", 12.0),
        ("David Roberts [00:00:12]: Hello.", "David Roberts", 12.0),
        ("(00:12) David Roberts: Hello.", "David Roberts", 12.0),
        ("00:12 David Roberts: Hello.", "David Roberts", 12.0),
        ("Speaker 1: Hello.", "Speaker 1", None),
        ("DAVID ROBERTS: Hello.", "DAVID ROBERTS", None),
        ("Dr. Jean-Luc O'Brien: Hello.", "Dr. Jean-Luc O'Brien", None),
        ("Émile Zola: Hello.", "Émile Zola", None),
    ],
)
def test_speaker_prefix_forms(line, speaker, start):
    segment = parse_plain_text(line)[0]
    assert (segment.speaker, segment.start, segment.text) == (speaker, start, "Hello.")


@pytest.mark.parametrize(
    "header", ["Speaker 1 (00:12):", "David Roberts  0:12", "David Roberts [00:12]"]
)
def test_speaker_line_with_a_timestamp_labels_the_text_below_it(header):
    segment = parse_plain_text(f"{header}\nHello there.")[0]
    assert segment.speaker == header.split("  ")[0].split(" (")[0].split(" [")[0]
    assert (segment.start, segment.text) == (12.0, "Hello there.")


def test_bare_name_lines_that_recur_are_speakers():
    text = "David Roberts\nHello.\nJesse Jenkins\nHi.\nDavid Roberts\nGoodbye.\nJesse Jenkins\nBye."
    assert [(s.speaker, s.text) for s in parse_plain_text(text)] == [
        ("David Roberts", "Hello."),
        ("Jesse Jenkins", "Hi."),
        ("David Roberts", "Goodbye."),
        ("Jesse Jenkins", "Bye."),
    ]


def test_a_title_case_line_that_never_recurs_is_text():
    segments = parse_plain_text("Key Takeaways\nAlice Smith: Hello.")
    assert (segments[0].speaker, segments[0].text) == (None, "Key Takeaways")


def test_a_recurring_sentence_in_title_case_is_speech_not_a_speaker():
    segments = parse_plain_text("Thank You.\nThat is right.\nThank You.\nI agree.")
    assert [segment.speaker for segment in segments] == [None, None, None, None]


def test_a_recurring_one_word_line_is_speech_not_a_speaker():
    segments = parse_plain_text("Yes\nThat is right.\nYes\nI agree.")
    assert [segment.speaker for segment in segments] == [None, None, None, None]


# Speaker labels are judged per document


def caption_lines(count: int) -> list[str]:
    return [f"this is plain caption line number {index}" for index in range(count)]


def as_vtt(lines: list[str]) -> str:
    cues = [
        f"{index // 60:02d}:{index % 60:02d}.000 --> {index // 60:02d}:{index % 60:02d}.900\n{line}"
        for index, line in enumerate(lines)
    ]
    return "WEBVTT\n\n" + "\n\n".join(cues) + "\n"


def test_a_stray_label_in_unlabelled_captions_does_not_rename_what_follows():
    # From a real caption track, where this title took half the episode as its "speaker".
    lines = caption_lines(300)
    lines[150] = "Madhouse: A Tragic Tale of Megalomania and Modern Medicine"
    lines[290] = 'Friedrich Nietzsche: "To live is to suffer,'
    segments = parse_vtt(as_vtt(lines))
    assert {segment.speaker for segment in segments} == {None}
    assert lines[150] in [segment.text for segment in segments]


def test_a_stray_label_in_unlabelled_text_does_not_rename_what_follows():
    lines = caption_lines(300)
    lines[150] = "Madhouse: A Tragic Tale of Megalomania and Modern Medicine"
    segments = parse_plain_text("\n".join(lines))
    assert {segment.speaker for segment in segments} == {None}


def test_rolling_captions_cannot_vouch_for_a_stray_label():
    lines = caption_lines(300)
    lines[150:150] = ["Madhouse: A Tragic Tale"] * 3  # each rolling cue repeats the line
    assert {segment.speaker for segment in parse_vtt(as_vtt(lines))} == {None}


@pytest.mark.parametrize(
    "title",
    [
        "Episode 412: The Future of Nuclear",
        "Volts: Why Transmission Stalled",
        "Energy Gang: Grid Talk",
        "Part 2: The Rate Case",
    ],
)
def test_a_title_above_a_transcript_of_few_lines_is_not_a_speaker(title):
    # An hour of plain text can be 40 paragraphs, so one line is well over 2 percent of them.
    segments = parse_plain_text("\n".join([title, *monologue()]))
    assert {segment.speaker for segment in segments} == {None}
    assert segments[0].text == title


def test_headings_in_a_transcript_of_few_lines_do_not_vouch_for_each_other():
    lines = monologue()
    lines[0:0] = ["Part 1: The Rate Case"]
    lines[20:20] = ["Part 2: The Appeal"]
    assert {segment.speaker for segment in parse_plain_text("\n".join(lines))} == {None}


def test_a_title_above_captions_of_few_lines_is_not_a_speaker():
    lines = ["Madhouse: A Tragic Tale of Medicine", *caption_lines(40)]
    assert {segment.speaker for segment in parse_vtt(as_vtt(lines))} == {None}


def test_rolling_captions_cannot_vouch_for_a_title_in_a_transcript_of_few_lines():
    lines = ["Madhouse: A Tragic Tale"] * 3 + caption_lines(40)
    assert {segment.speaker for segment in parse_vtt(as_vtt(lines))} == {None}


def test_a_speaker_who_recurs_is_trusted_in_a_transcript_of_few_lines():
    lines = monologue()
    lines[0] = "Alice Smith: Welcome back."
    lines[30] = "Alice Smith: To sum up."
    assert parse_plain_text("\n".join(lines))[-1].speaker == "Alice Smith"


def test_a_speaker_named_with_a_colon_on_each_turn_recurs():
    names = ["Alice Smith", "Bob Jones"] * 10
    text = "\n".join(f"{name}:\nTurn {index}." for index, name in enumerate(names))
    assert {segment.speaker for segment in parse_plain_text(text)} == set(names)


def test_labels_that_mark_every_turn_are_trusted():
    lines = [
        f"{'Alice Smith' if index % 2 else 'Bob Jones'}: Turn {index}." for index in range(100)
    ]
    assert {s.speaker for s in parse_vtt(as_vtt(lines))} == {"Alice Smith", "Bob Jones"}


def test_a_speaker_who_talks_only_once_keeps_the_label_in_a_labelled_document():
    lines = ["Alice Smith: One.", "Bob Jones: Two.", "Alice Smith: Three.", "Carol Diaz: Four."]
    assert [s.speaker for s in parse_plain_text("\n".join(lines))] == [
        "Alice Smith",
        "Bob Jones",
        "Alice Smith",
        "Carol Diaz",
    ]


def test_blank_lines_do_not_dilute_real_labels():
    text = "\n\n\n\n".join(f"Alice Smith: Paragraph {index}." for index in range(5)) + "\n" * 900
    assert {s.speaker for s in parse_plain_text(text)} == {"Alice Smith"}


def test_a_voice_tag_is_explicit_so_it_needs_no_evidence():
    lines = caption_lines(300)
    lines[150] = "<v Alice Smith>Hello there.</v>"
    speakers = [segment.speaker for segment in parse_vtt(as_vtt(lines))]
    assert speakers[150] == "Alice Smith"


def test_timing_survives_when_labels_are_rejected():
    lines = [f"[00:{index % 60:02d}] plain line {index}" for index in range(100)]
    lines[50] = "[00:50] Madhouse: A Tragic Tale"
    segments = parse_plain_text("\n".join(lines))
    assert (segments[50].start, segments[50].speaker) == (50.0, None)
    assert segments[50].text == "Madhouse: A Tragic Tale"


# parse_any


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        ("\ufeffWEBVTT\n\n00:01.000 --> 00:02.000\nHi.\n", "Hi."),
        ("1\n00:00:01,000 --> 00:00:02,000\nHi.\n", "Hi."),
        ('{"segments": [{"body": "Hi."}]}', "Hi."),
        ("<html><body><p>Hi.</p></body></html>", "Hi."),
        ("  Hi.\n", "Hi."),
    ],
)
def test_parse_any_goes_by_the_body_not_the_label(body, expected):
    assert parse_any(body)[0].text == expected


def test_parse_any_refuses_a_pdf():
    with pytest.raises(ValueError, match="PDF"):
        parse_any("%PDF-1.7\n...")


@pytest.mark.parametrize(
    "body", ['[{"speaker": "A", "startTime": 0, "body": "Hi."}]', "[\n1,\n2\n]", "[]"]
)
def test_a_json_array_is_not_read_as_plain_text(body):
    assert parse_any(body) == []


@pytest.mark.parametrize(
    ("body", "text"),
    [("[00:10] Alice Smith: Hi.", "Hi."), ("[Music]\nHi.", "[Music]"), ("[1, 2", "[1, 2")],
)
def test_text_that_opens_with_a_bracket_is_still_text(body, text):
    assert parse_any(body)[0].text == text


# Parsing time. Each body is about 4 MB or far less, under the 50 MB limit on a download. Worse
# than linear, these take tens of seconds, and a regex holds the GIL, so the whole run stops.


CUE = "WEBVTT\n\n00:00:01.000 --> 00:00:02.000\n"
WORDS_IN_A_CUE = "a b " * 80_000


@pytest.mark.parametrize(
    "body",
    [
        pytest.param("x" + "\n" * 64_000, id="blank lines"),
        pytest.param("x\r\n" + "\r\n" * 64_000, id="blank crlf lines"),
        pytest.param("1:00" + " " * 200_000 + "\n", id="spaces after a clock"),
        pytest.param(CUE + "<v " * 27_000 + "\n", id="unclosed voices"),
        pytest.param(CUE + "<v." * 27_000 + "\n", id="unclosed voice classes"),
        pytest.param(CUE + "<v" + " " * 40_000 + "\n", id="spaces in a voice"),
        pytest.param(CUE + "<" * 160_000 + "\n", id="brackets"),
        pytest.param(CUE + "<p " * 54_000 + "\n", id="unclosed block tags"),
        pytest.param(CUE + "</div " * 27_000 + "\n", id="unclosed closing tags"),
        pytest.param(CUE + "<c." * 54_000 + "\n", id="unclosed cue classes"),
        pytest.param(CUE + "<lang " * 27_000 + "\n", id="unclosed language tags"),
        pytest.param(CUE + "<00:00:01.000" * 13_000 + "\n", id="unclosed timestamps"),
        pytest.param(
            f"{CUE}{WORDS_IN_A_CUE}x\n\n00:00:03.000 --> 00:00:04.000\ny {WORDS_IN_A_CUE}\n",
            id="two huge cues",
        ),
        pytest.param(CUE + "word\n" * 400_000, id="a cue of many lines"),
    ],
)
def test_a_hostile_body_parses_quickly(body):
    started = time.perf_counter()
    parse_any(body)
    assert time.perf_counter() - started < 5


def test_blank_lines_take_no_memory_while_parsing():
    # At the download limit, a body of newlines cost 4.5 GB in each worker.
    body = "\n" * 2_000_000
    tracemalloc.start()
    parse_plain_text(body)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert peak < 50_000_000


def test_a_stray_bracket_in_a_caption_is_kept_as_text():
    assert parse_vtt(f"{CUE}prices < 5 dollars\n")[0].text == "prices < 5 dollars"


def test_a_comparison_in_a_caption_is_kept_as_text():
    text = "reserves fell <2,300 MW as prices hit >$1000"
    assert parse_vtt(f"{CUE}{text}\n")[0].text == text


def test_webvtt_markup_is_not_speech():
    line = (
        "<00:00:01.280><c> reserves</c><00:01.600><c.colorE5E5E5> fell</c> <lang en-GB>hard</lang>"
        " <i.loud>today</i> <b>now</b> <u.a.b>and</u> <ruby>then<rt>again</rt></ruby>"
    )
    assert parse_vtt(f"{CUE}{line}\n")[0].text == "reserves fell hard today now and thenagain"


def test_markup_in_a_subrip_caption_is_not_speech():
    body = '1\n00:00:01,000 --> 00:00:02,000\n<font color="#FF0000">Hello</font> <i>there</i>\n'
    assert parse_srt(body)[0].text == "Hello there"


def test_a_page_keeps_no_scrap_of_a_tag_with_valueless_attributes():
    page = (
        '<html><body><div data-v-1a2b class="t" hidden="">'
        '<details open><summary title="a&lt;b&gt;c">Summary</summary>Body text.</details>'
        "<p data-block-key>Second &lt;2,300 MW line, &gt;$5.</p></div></body></html>"
    )
    assert visible_text(page) == "SummaryBody text.\nSecond <2,300 MW line, >$5."


@pytest.mark.parametrize("seed", range(5))
def test_rolling_captions_drop_exactly_the_longest_repeat(seed):
    rng = random.Random(seed)
    for _ in range(300):
        first = rng.choices("ab", k=rng.randint(1, 8))
        second = rng.choices("ab", k=rng.randint(1, 8))
        repeat = next(
            (
                size
                for size in range(min(len(first), len(second)), 0, -1)
                if first[-size:] == second[:size]
            ),
            0,
        )
        if repeat == 1 and 1 not in (len(first), len(second)):
            repeat = 0  # one word repeated across a boundary is ordinary speech
        cues = f"{CUE}{' '.join(first)}\n\n00:00:02.000 --> 00:00:03.000\n{' '.join(second)}\n"
        words = " ".join(segment.text for segment in parse_vtt(cues)).split()
        assert words == first + second[repeat:]


# passes_gate


def test_gate_passes_at_exactly_half_a_word_per_second():
    assert passes_gate(speech(300), 600)[0]


def test_gate_fails_just_under_half_a_word_per_second():
    passed, reason = passes_gate(speech(299), 600)
    assert not passed
    assert "too short" in reason


def test_gate_needs_500_words_when_the_duration_is_unknown():
    assert passes_gate(speech(500), None)[0]
    passed, reason = passes_gate(speech(499), None)
    assert not passed
    assert "too short" in reason


def test_gate_treats_a_zero_duration_as_unknown():
    assert not passes_gate(speech(499), 0)[0]
    assert passes_gate(speech(500), 0)[0]


def test_gate_rejects_nothing_at_all():
    assert passes_gate([], 600) == (False, "empty")
    assert passes_gate([Segment(text="   ")], None) == (False, "empty")


def test_gate_rejects_an_html_error_page():
    segments = parse_html_transcript(fixture("error_404.html"))
    passed, reason = passes_gate(segments, 10)
    assert not passed
    assert "error page" in reason


def test_gate_rejects_an_error_page_long_enough_to_pass_on_words():
    boilerplate = Segment(text="404 Not Found. The page you requested was removed.")
    passed, reason = passes_gate([boilerplate, *speech(600)], None)
    assert not passed
    assert "error page" in reason


def test_gate_rejects_markup_that_reached_the_text():
    segments = parse_plain_text("<!DOCTYPE html><html><body>" + "word " * 600)
    passed, reason = passes_gate(segments, None)
    assert not passed
    assert "markup" in reason


@pytest.mark.parametrize(
    "line",
    [
        "Listen to this episode with a 7-day free trial",
        "Subscribe to Volts to listen to this post and get 7 days of free access.",
    ],
)
def test_page_paywall_knows_the_wording_of_an_audio_paywall(line):
    assert page_paywall(f"<html><body><p>Teaser.</p><p>{line}</p></body></html>")


def test_page_paywall_believes_a_page_that_declares_itself_free():
    # From a real free post whose author added an "Upgrade to paid" button to it.
    flag = '<script type="application/ld+json">{"isAccessibleForFree":true}</script>'
    assert page_paywall(f"<html><head>{flag}</head><body>Upgrade to paid.</body></html>") is None


@pytest.mark.parametrize("value", ["false", '"False"'])
def test_page_paywall_believes_a_page_that_declares_itself_paid(value):
    flag = f'<script type="application/ld+json">{{"isAccessibleForFree": {value}}}</script>'
    assert page_paywall(f"<html><head>{flag}</head><body>Full text.</body></html>")


def test_page_paywall_treats_any_paid_part_as_a_paywall():
    # The markup Google asks for on a partial paywall, with the free flag first.
    flag = (
        '<script type="application/ld+json">{"isAccessibleForFree": true, "hasPart": '
        '{"isAccessibleForFree": false, "cssSelector": ".paywall"}}</script>'
    )
    assert page_paywall(f"<html><head>{flag}</head><body>Full text.</body></html>")


def test_page_paywall_reads_the_wording_of_a_page_that_declares_nothing():
    assert page_paywall("<html><body>Upgrade to paid.</body></html>")


def spoken_page(line: str, before: str = "") -> str:
    """A long free transcript with no paywall flag and `line` in the middle of it."""
    paragraphs = "".join(f"<p>{SENTENCE} {SENTENCE} {SENTENCE}.</p>" for _ in range(60))
    return f"<html><body>{before}<article>{paragraphs}{line}{paragraphs}</article></body></html>"


@pytest.mark.parametrize(
    "line",
    [
        "<p>and if you are already a subscriber thanks for that</p>",
        "<p>David Roberts: Thanks if you are already a subscriber.</p>",
        f"<p>{SENTENCE}. Already a subscriber? Thank you. {SENTENCE}. {SENTENCE}.</p>",
    ],
)
def test_page_paywall_ignores_a_phrase_said_in_passing(line):
    assert page_paywall(spoken_page(line)) is None


@pytest.mark.parametrize("bar", ["header", "nav", "footer"])
def test_page_paywall_ignores_a_link_in_the_site_bars(bar):
    link = f"<{bar}><a>Already a subscriber? Sign in</a></{bar}>"
    assert page_paywall(spoken_page("", before=link)) is None


@pytest.mark.parametrize("wrapper", ["aside", "form", "section", "div"])
def test_page_paywall_finds_a_notice_in_any_part_of_the_content(wrapper):
    notice = f"<{wrapper}><h2>This post is for paid subscribers</h2></{wrapper}>"
    assert page_paywall(spoken_page(notice)) == "paywall: this post is for paid subscribers"


@pytest.mark.parametrize(
    "notice",
    [
        "This post is for paying subscribers only",
        "This post is only available to paying subscribers.",
        "This article is for subscribers only",
        "This content is available to paid members",
        "Sorry, this episode is for members only.",
        "You have reached the end of this preview. Subscribe to continue reading.",
        "Already a member? Log in",
        "Subscribe now to read the rest of this post",
        "For paying subscribers only",
        "Subscribe to The Grid Report to keep reading this post.",
    ],
)
def test_page_paywall_knows_a_notice_however_it_is_worded(notice):
    assert page_paywall(f"<html><body><p>Teaser.</p><p>{notice}</p></body></html>")


def test_gate_rejects_a_paywall_stub():
    segments = parse_html_transcript(fixture("paywall_stub.html"))
    passed, reason = passes_gate(segments, 3600)
    assert not passed
    assert "paywall" in reason


def test_gate_rejects_a_paywall_stub_that_clears_the_rate_of_a_very_short_episode():
    segments = parse_html_transcript(fixture("paywall_stub.html"))
    passed, reason = passes_gate(segments, 10)
    assert not passed
    assert "paywall" in reason


def test_gate_rejects_a_long_preview_that_ends_at_a_paywall():
    stub = Segment(text="This post is for paid subscribers. Subscribe to continue reading.")
    passed, reason = passes_gate([*speech(2500), stub], 3600)
    assert not passed
    assert "paywall" in reason


@pytest.mark.parametrize(
    "line",
    [
        "Sign in to read this page.",
        "Please log in to continue.",
        "You must be logged in to view this content.",
    ],
)
def test_gate_rejects_login_stubs(line):
    passed, reason = passes_gate([Segment(text=line), *speech(600)], None)
    assert not passed
    assert "login" in reason


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("David talks with Jesse about transmission, permitting and costs.", "too short"),
        ("In this episode, David talks with Jesse about transmission.", "summary"),
    ],
)
def test_gate_rejects_a_too_short_summary(text, expected):
    passed, reason = passes_gate([Segment(text=text)], 3600)
    assert not passed
    assert expected in reason


def test_gate_rejects_a_summary_long_enough_to_pass_on_words():
    summary = Segment(text="In this episode, David talks with Jesse about transmission.")
    passed, reason = passes_gate([summary, *speech(1400)], 1800)
    assert not passed
    assert "summary" in reason


@pytest.mark.parametrize(
    "opening",
    [
        Segment(start=0.0, end=4.0, text="In this episode we talk to Jesse."),
        Segment(speaker="Alice Smith", text="In this episode we talk to Jesse."),
    ],
)
def test_summary_wording_in_real_speech_is_not_a_summary(opening):
    if opening.start is None:
        rest = speech(1400, ("Alice Smith", "Bob Jones"))
    else:
        rest = [s.model_copy(update={"start": 5.0 + i}) for i, s in enumerate(speech(1400))]
    assert passes_gate([opening, *rest], 1800)[0]


def show_notes(*opening: str) -> str:
    return "\n".join([*opening, *(f"{SENTENCE} and more about it all." for _ in range(30))])


@pytest.mark.parametrize(
    "opening",
    [
        ("Host: Jane Doe", "Guest: John Smith", "In this episode, we talk about capacity."),
        ("In this episode, we talk about capacity.", "(00:00) Intro"),
        ("(00:00) Intro", "(12:00) Markets", "(58:00) Outro", "Episode summary"),
    ],
)
def test_gate_rejects_show_notes_that_look_a_little_like_speech(opening):
    passed, reason = passes_gate(parse_plain_text(show_notes(*opening)), None)
    assert not passed
    assert "summary" in reason


def test_two_named_people_are_not_a_dialogue():
    opening = [
        Segment(speaker="Host", text="Jane Doe"),
        Segment(speaker="Guest", text="John Smith"),
        Segment(speaker="Guest", text="In this episode, we talk about capacity."),
    ]
    assert "summary" in passes_gate([*opening, *speech(600, ("Guest",))], None)[1]


def test_one_stamp_is_not_timing():
    opening = [Segment(start=0.0, text="In this episode, we talk about capacity.")]
    assert "summary" in passes_gate([*opening, *speech(600)], None)[1]


def timed_captions(opening: str = "", closing: str = "") -> str:
    """An hour of WebVTT at 2.5 words a second, 20 words to the cue.

    The words are shuffled, since `speech` repeats itself, which reads as rolling captions.
    """
    spoken = random.Random(0).choices(SENTENCE.split(), k=9000)
    words = [*opening.split(), *spoken, *closing.split()]
    cues = ["WEBVTT", ""]
    for index in range(0, len(words), 20):
        start, end = index // 20 * 8, index // 20 * 8 + 8
        cues += [f"{format_ts(start)}.000 --> {format_ts(end)}.000"]
        cues += [" ".join(words[index : index + 20]), ""]
    return "\n".join(cues)


@pytest.mark.parametrize("duration", [3600, None])
@pytest.mark.parametrize(
    ("opening", "closing"),
    [
        ("", "and if you are not already a subscriber please hit the button"),
        ("this episode is brought to you by acme just sign in to your account", ""),
        ("that was the first warning sign. In 2021 Texas lost power for days", ""),
        ("the utility says it has simply had too many requests for interconnection", ""),
        ("for years these generators had their grid access denied by the incumbent", ""),
        ("", "to get the show notes just log in to our member site"),
    ],
)
def test_a_full_length_transcript_can_say_anything_at_its_edges(opening, closing, duration):
    assert passes_gate(parse_vtt(timed_captions(opening, closing)), duration)[0]


def test_a_rate_nobody_speaks_at_is_a_wrong_duration_not_a_full_transcript():
    # A feed can give minutes where seconds belong, which would make any text look complete.
    stub = Segment(text="This post is for paid subscribers. Subscribe to continue reading.")
    passed, reason = passes_gate([*speech(2500), stub], 60)
    assert not passed
    assert "paywall" in reason


def test_a_full_length_transcript_needs_no_timing_to_prove_it():
    opening = Segment(text="This episode is brought to you by Acme. Just sign in to your account.")
    assert passes_gate([opening, *speech(9000)], 3600)[0]


def test_a_summary_cannot_be_as_long_as_the_episode():
    opening = Segment(text="In this episode, we talk about capacity markets.")
    assert passes_gate([opening, *speech(9000)], 3600)[0]


def test_words_either_side_of_a_sentence_end_are_no_phrase():
    opening = Segment(text="That was the first warning sign. In 2021 Texas lost power for days.")
    assert passes_gate([opening, *speech(1400)], 1800)[0]


def test_gate_ignores_stub_wording_in_the_middle_of_a_long_transcript():
    middle = Segment(text="the 404 not found page said subscribe to continue or sign in")
    assert passes_gate([*speech(800), middle, *speech(800)], 3000)[0]


def test_gate_keeps_a_transcript_that_ends_with_an_ordinary_membership_pitch():
    outro = Segment(
        text="Become a member for bonus episodes for paid subscribers and start your free trial."
    )
    assert passes_gate([*speech(1500), outro], 3000)[0]


def test_gate_reports_why_a_transcript_passed():
    passed, reason = passes_gate(speech(600), 600)
    assert passed
    assert reason == "600 words"


def caption_srt() -> str:
    return "\n".join(
        f"{index + 1}\n00:00:{index % 60:02d},000 --> 00:00:{index % 60:02d},900\n"
        f"this is caption number {index} of a real show\n"
        for index in range(1200)
    )


def zip_archive() -> bytes:
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_STORED) as bundle:
        bundle.writestr("word/document.xml", random.Random(2).randbytes(100_000))
    return archive.getvalue()


UNREADABLE_BODIES = {
    "random bytes": random.Random(1).randbytes(200_000),
    "a zip archive": zip_archive(),
    "utf-16 srt": caption_srt().encode("utf-16"),
    "utf-16 vtt": f"WEBVTT\n\n{caption_srt()}".encode("utf-16"),
    "base64": b"\n".join(
        base64.b64encode(random.Random(3).randbytes(57)) for _ in range(3000)
    ),
}


@pytest.mark.parametrize("name", UNREADABLE_BODIES)
def test_gate_rejects_bytes_that_were_never_text(name):
    segments = parse_any(UNREADABLE_BODIES[name].decode("utf-8", "replace"))
    passed, reason = passes_gate(segments, 600)
    assert not passed
    assert "unreadable" in reason


def test_gate_rejects_bytes_a_server_called_latin_1():
    segments = parse_any(UNREADABLE_BODIES["random bytes"].decode("latin-1"))
    assert "unreadable" in passes_gate(segments, 600)[1]


def test_gate_keeps_a_transcript_with_a_few_damaged_characters():
    # One apostrophe in a Latin-1 file comes out of a UTF-8 decode as a replacement character.
    damaged = [Segment(text=f"{segment.text} don�t") for segment in speech(600)]
    assert passes_gate(damaged, 600)[0]


def test_gate_counts_words_with_digits_and_numbers_as_readable():
    terms = "45Q 2024 5G $5 FERC's U.S. co-op 3.5% 12:30 (laughs)," * 100
    assert passes_gate([Segment(text=terms)], 600)[0]


# store


def test_transcript_path_is_show_then_episode(paths):
    episode = make_episode()
    assert transcript_path(paths, episode) == (
        paths.transcripts / "volts" / "volts-2024-05-22-queues.json"
    )


def test_save_transcript_round_trips_through_the_model(paths):
    episode = make_episode()
    assert not has_transcript(paths, episode)
    transcript = Transcript(
        episode_id=episode.id,
        source="publisher-rss",
        source_url="https://example.com/t.vtt",
        fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
        segments=[Segment(start=1.0, end=2.0, speaker="Alice", text="Hello.")],
    )
    save_transcript(paths, episode, transcript)
    assert has_transcript(paths, episode)
    stored = Transcript.model_validate_json(transcript_path(paths, episode).read_text("utf-8"))
    assert stored == transcript


def test_a_crash_during_save_leaves_no_transcript(paths, monkeypatch):
    episode = make_episode()
    transcript = Transcript(
        episode_id=episode.id,
        source="publisher-rss",
        fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
        segments=[Segment(text="Hello.")],
    )

    def die(*_args):
        raise OSError("killed")

    monkeypatch.setattr("kb.io.os.replace", die)
    with pytest.raises(OSError, match="killed"):
        save_transcript(paths, episode, transcript)
    assert not has_transcript(paths, episode)
    assert list(transcript_path(paths, episode).parent.iterdir()) == []


# Shared fixtures for the tiers


CDN = "https://cdn.example.com"
PAGE_URL = "https://volts.example/p/queues"
TURN_TEXT = (
    "covers transmission planning, cost allocation, permitting reform and what regulators "
    "should do next about the queue"
)


@pytest.fixture
def router():
    with respx.mock(assert_all_called=False) as mock:
        yield mock


@pytest.fixture
def context(paths, monkeypatch):
    monkeypatch.setattr("kb.http.MIN_HOST_INTERVAL_SEC", 0)
    monkeypatch.setattr(kb.http.get_bounded.retry, "sleep", lambda _seconds: None)
    with make_client() as client:
        yield TierContext(client=client, paths=paths)


def make_show(show_id: str = "volts", **fields) -> Show:
    return Show(id=show_id, name=show_id.title(), **fields)


def ref(name: str, mime: str | None = None, language: str | None = "en") -> TranscriptRef:
    return TranscriptRef(url=f"{CDN}/{name}", mime=mime, language=language)


def vtt_body(words: int) -> str:
    """A WebVTT file with `words` words of speech, 40 words to the cue."""
    lines = ["WEBVTT", ""]
    for index, segment in enumerate(speech(words)):
        lines += [f"{index:02d}:00.000 --> {index:02d}:59.000", f"{segment.text} {index}", ""]
    return "\n".join(lines)


def turns(count: int = 60, bare_names: bool = False) -> str:
    """HTML paragraphs holding `count` alternating speaker turns."""
    names = ("David Roberts", "Jesse Jenkins")
    paragraphs = []
    for index in range(count):
        name = names[index % 2]
        if bare_names:
            paragraphs.append(f"<p><strong>{name}</strong></p><p>Turn {index} {TURN_TEXT}.</p>")
        else:
            paragraphs.append(f"<p><strong>{name}:</strong> Turn {index} {TURN_TEXT}.</p>")
    return "".join(paragraphs)


def prose(paragraphs: int = 40) -> str:
    return "".join(
        f"<p>Paragraph {index} {TURN_TEXT} in plain prose.</p>" for index in range(paragraphs)
    )


def page(body: str) -> str:
    return fixture("page.html").replace("{body}", body)


def serve_page(router, html: str) -> respx.Route:
    return router.get(PAGE_URL).mock(httpx.Response(200, text=html))


def web_episode(**fields) -> Episode:
    return make_episode(link=PAGE_URL, **{"duration_sec": 600, **fields})


WEB_SHOW = make_show(web_transcripts=True)


# get_text


def test_get_text_decodes_by_the_declared_charset(context, router):
    body = "café".encode("latin-1")
    headers = {"content-type": "text/plain; charset=latin-1"}
    router.get(f"{CDN}/a").mock(httpx.Response(200, content=body, headers=headers))
    assert get_text(context.client, f"{CDN}/a", 100) == "café"


def test_get_text_refuses_a_body_over_the_limit(context, router):
    router.get(f"{CDN}/a").mock(httpx.Response(200, content=b"x" * 101))
    with pytest.raises(ValueError, match="exceeds 100 bytes"):
        get_text(context.client, f"{CDN}/a", 100)


def test_get_text_retries_a_server_error(context, router):
    route = router.get(f"{CDN}/a").mock(
        side_effect=[httpx.Response(503), httpx.Response(200, text="ok")]
    )
    assert get_text(context.client, f"{CDN}/a", 100) == "ok"
    assert route.call_count == 2


def test_get_text_does_not_retry_a_404(context, router):
    route = router.get(f"{CDN}/a").mock(httpx.Response(404))
    with pytest.raises(httpx.HTTPStatusError):
        get_text(context.client, f"{CDN}/a", 100)
    assert route.call_count == 1


INFLATED_BYTES = 32 * 1024 * 1024


def stacked_gzip_response() -> httpx.Response:
    """A few kilobytes of nested gzip that expand past any limit within a single chunk."""
    nested = gzip.compress(gzip.compress(bytes(INFLATED_BYTES)))
    assert len(nested) < 16 * 1024
    return httpx.Response(200, headers={"Content-Encoding": "gzip, gzip"}, content=iter([nested]))


def test_get_text_refuses_stacked_compression_before_expanding_it(context, router):
    router.get(f"{CDN}/a").mock(stacked_gzip_response())

    tracemalloc.start()
    try:
        with pytest.raises(ValueError, match="encodings"):
            get_text(context.client, f"{CDN}/a", 100)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    assert peak < INFLATED_BYTES / 4


def test_rss_refuses_stacked_compression(context, router):
    router.get(f"{CDN}/a.vtt").mock(stacked_gzip_response())
    episode = make_episode(transcript_refs=[ref("a.vtt", "text/vtt")])
    with pytest.raises(TierFailed, match="encodings"):
        tier_rss.fetch(context, episode, make_show())


def test_get_text_stops_a_body_that_keeps_arriving(context, router, monkeypatch):
    monkeypatch.setattr("kb.http.MAX_TEXT_SEC", 0.02)
    pulled = []

    def body():
        for number in range(100):
            pulled.append(number)
            time.sleep(0.01)
            yield b"x"

    router.get(f"{CDN}/a").mock(httpx.Response(200, content=body()))

    with pytest.raises(ValueError, match="deadline"):
        get_text(context.client, f"{CDN}/a", 1000)
    assert len(pulled) < 100


def test_get_text_never_reads_the_body_of_a_redirect(context, router):
    pulled = []

    def body():
        pulled.append(1)
        yield b"x"

    moved = httpx.Response(302, headers={"location": f"{CDN}/b"}, content=body())
    router.get(f"{CDN}/a").mock(moved)
    router.get(f"{CDN}/b").mock(httpx.Response(200, text="final"))

    assert get_text(context.client, f"{CDN}/a", 100) == "final"
    assert pulled == []


@pytest.mark.parametrize(
    ("status", "transient"), [(503, True), (429, True), (404, False), (403, False)]
)
def test_is_transient_splits_statuses(status, transient):
    request = httpx.Request("GET", CDN)
    response = httpx.Response(status, request=request)
    error = httpx.HTTPStatusError("nope", request=request, response=response)
    assert is_transient(error) is transient


def test_is_transient_counts_a_dropped_connection():
    assert is_transient(httpx.ConnectError("offline"))
    assert not is_transient(ValueError("bad"))


# Tier 1: feed transcripts


def test_rss_order_is_json_vtt_srt_text_html():
    refs = [
        ref("a.html", "text/html"),
        ref("a.txt", "text/plain"),
        ref("a.srt", "application/x-subrip"),
        ref("a.vtt", "text/vtt"),
        ref("a.json", "application/json"),
    ]
    assert [item.mime for item in tier_rss.ordered_refs(refs)] == [
        "application/json",
        "text/vtt",
        "application/x-subrip",
        "text/plain",
        "text/html",
    ]


def test_rss_order_falls_back_on_the_file_extension():
    refs = [ref(name) for name in ("a.htm", "a.txt", "a.srt", "a.vtt", "a.json")]
    names = [item.url.rsplit("/", 1)[1] for item in tier_rss.ordered_refs(refs)]
    assert names == ["a.json", "a.vtt", "a.srt", "a.txt", "a.htm"]


def test_rss_order_puts_an_unrecognised_format_last():
    refs = [ref("a.bin", "application/octet-stream"), ref("a.html", "text/html")]
    assert [item.mime for item in tier_rss.ordered_refs(refs)] == [
        "text/html",
        "application/octet-stream",
    ]


def test_rss_order_prefers_english_and_drops_other_languages():
    refs = [
        ref("es.json", "application/json", "es"),
        ref("untagged.json", "application/json", None),
        ref("us.srt", "text/srt", "en-US"),
    ]
    assert [item.url.rsplit("/", 1)[1] for item in tier_rss.ordered_refs(refs)] == [
        "us.srt",
        "untagged.json",
    ]


def test_rss_applies_only_to_a_usable_ref():
    assert tier_rss.applies(make_episode(transcript_refs=[ref("a.vtt")]), make_show())
    assert not tier_rss.applies(make_episode(), make_show())
    foreign = make_episode(transcript_refs=[ref("a.vtt", language="de")])
    assert not tier_rss.applies(foreign, make_show())
    local = TranscriptRef(url="file:///etc/passwd", mime="text/plain")
    assert not tier_rss.applies(make_episode(transcript_refs=[local]), make_show())


def test_rss_takes_the_json_and_never_downloads_the_vtt(context, router):
    body = '{"segments": [' + ",".join(
        f'{{"speaker": "A", "startTime": {index}, "endTime": {index + 1}, "body": "{SENTENCE}"}}'
        for index in range(30)
    ) + "]}"
    json_route = router.get(f"{CDN}/a.json").mock(httpx.Response(200, text=body))
    vtt_route = router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text=vtt_body(600)))
    episode = make_episode(
        transcript_refs=[ref("a.vtt", "text/vtt"), ref("a.json", "application/json")]
    )
    found = tier_rss.fetch(context, episode, make_show())
    assert found.source_url == f"{CDN}/a.json"
    assert found.segments[0].speaker == "A"
    assert json_route.called
    assert not vtt_route.called


def test_rss_moves_to_the_next_ref_when_one_fails_the_gate(context, router):
    router.get(f"{CDN}/a.json").mock(httpx.Response(200, text='{"segments": []}'))
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text=vtt_body(600)))
    episode = make_episode(
        transcript_refs=[ref("a.json", "application/json"), ref("a.vtt", "text/vtt")]
    )
    assert tier_rss.fetch(context, episode, make_show()).source_url == f"{CDN}/a.vtt"


def test_rss_moves_to_the_next_ref_when_one_is_missing(context, router):
    router.get(f"{CDN}/a.json").mock(httpx.Response(404))
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text=vtt_body(600)))
    episode = make_episode(
        transcript_refs=[ref("a.json", "application/json"), ref("a.vtt", "text/vtt")]
    )
    assert tier_rss.fetch(context, episode, make_show()).source_url == f"{CDN}/a.vtt"


def test_rss_failure_names_what_went_wrong_with_every_ref(context, router):
    router.get(f"{CDN}/a.json").mock(httpx.Response(404))
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text="WEBVTT\n"))
    episode = make_episode(
        transcript_refs=[ref("a.json", "application/json"), ref("a.vtt", "text/vtt")]
    )
    with pytest.raises(TierFailed) as failure:
        tier_rss.fetch(context, episode, make_show())
    assert failure.value.reason == "http 404; empty"
    assert not failure.value.transient


def test_rss_failure_is_transient_when_any_ref_might_recover(context, router):
    router.get(f"{CDN}/a.json").mock(httpx.Response(503))
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(404))
    episode = make_episode(
        transcript_refs=[ref("a.json", "application/json"), ref("a.vtt", "text/vtt")]
    )
    with pytest.raises(TierFailed) as failure:
        tier_rss.fetch(context, episode, make_show())
    assert failure.value.transient


def test_rss_parses_a_mislabelled_file_by_its_content(context, router):
    router.get(f"{CDN}/a.txt").mock(httpx.Response(200, text=vtt_body(600)))
    episode = make_episode(transcript_refs=[ref("a.txt", "text/plain")])
    found = tier_rss.fetch(context, episode, make_show())
    assert found.segments[0].start == 0.0
    assert not any("-->" in segment.text for segment in found.segments)


def test_rss_rejects_an_html_error_page_served_with_status_200_as_vtt(context, router):
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text=fixture("error_404.html")))
    episode = make_episode(transcript_refs=[ref("a.vtt", "text/vtt")])
    with pytest.raises(TierFailed, match="error page"):
        tier_rss.fetch(context, episode, make_show())


def test_rss_rejects_a_summary_behind_a_transcript_link(context, router):
    text = "In this episode, David talks with Jesse about the queue."
    router.get(f"{CDN}/a.txt").mock(httpx.Response(200, text=text))
    episode = make_episode(transcript_refs=[ref("a.txt", "text/plain")])
    with pytest.raises(TierFailed, match="summary"):
        tier_rss.fetch(context, episode, make_show())


@pytest.mark.parametrize("name", UNREADABLE_BODIES)
def test_rss_will_not_save_a_body_that_is_not_text(context, router, name):
    router.get(f"{CDN}/a.srt").mock(httpx.Response(200, content=UNREADABLE_BODIES[name]))
    episode = make_episode(transcript_refs=[ref("a.srt", "application/x-subrip")])
    with pytest.raises(TierFailed, match="unreadable"):
        tier_rss.fetch(context, episode, make_show())


def test_rss_will_not_save_a_json_array(context, router):
    body = json.dumps([{"speaker": "A", "body": f"word{i} says hello"} for i in range(800)])
    router.get(f"{CDN}/a.json").mock(httpx.Response(200, text=body))
    episode = make_episode(transcript_refs=[ref("a.json", "application/json")])
    with pytest.raises(TierFailed, match="empty"):
        tier_rss.fetch(context, episode, make_show())


def test_rss_gives_up_on_an_oversized_file(context, router, monkeypatch):
    monkeypatch.setattr(tier_rss, "MAX_BODY_BYTES", 10)
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text=vtt_body(600)))
    episode = make_episode(transcript_refs=[ref("a.vtt", "text/vtt")])
    with pytest.raises(TierFailed, match="exceeds"):
        tier_rss.fetch(context, episode, make_show())


def test_rss_skips_a_ref_that_is_not_http():
    local = TranscriptRef(url="ftp://example.com/a.vtt", mime="text/vtt")
    assert tier_rss.ordered_refs([local]) == []


def test_rss_rejects_an_html_ref_with_a_paywall_away_from_the_edges(context, router):
    teasers = prose(30)  # more than the gate's window of closing words
    html = page(turns(40) + PAYWALL_BLOCK + teasers)
    router.get(f"{CDN}/a.html").mock(httpx.Response(200, text=html))
    episode = make_episode(transcript_refs=[ref("a.html", "text/html")], duration_sec=None)
    with pytest.raises(TierFailed, match="paywall"):
        tier_rss.fetch(context, episode, make_show())


def test_rss_keeps_a_free_html_transcript_that_mentions_subscribers(context, router):
    html = spoken_page("<p>and if you are already a subscriber thanks for that</p>")
    router.get(f"{CDN}/a.html").mock(httpx.Response(200, text=html))
    episode = make_episode(transcript_refs=[ref("a.html", "text/html")], duration_sec=3600)
    assert tier_rss.fetch(context, episode, make_show()).source_url == f"{CDN}/a.html"


def test_rss_leaves_paywall_wording_in_a_caption_file_to_the_gate(context, router):
    spoken = "WEBVTT\n\n50:00.000 --> 50:05.000\nthis post is for paid subscribers\n\n"
    body = vtt_body(300) + "\n" + spoken + vtt_body(300).removeprefix("WEBVTT\n\n")
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text=body))
    episode = make_episode(transcript_refs=[ref("a.vtt", "text/vtt")])
    assert tier_rss.fetch(context, episode, make_show()).segments


def test_html_transcript_on_a_site_page_is_not_a_login_page(context, router):
    router.get(f"{CDN}/a.html").mock(httpx.Response(200, text=page(turns())))
    episode = make_episode(transcript_refs=[ref("a.html", "text/html")])
    found = tier_rss.fetch(context, episode, make_show())
    assert "Sign in" not in " ".join(segment.text for segment in found.segments)


# Tier 2: publisher pages


def test_web_applies_only_to_flagged_shows_with_a_link():
    assert tier_web.applies(web_episode(), WEB_SHOW)
    assert not tier_web.applies(web_episode(), make_show())
    assert not tier_web.applies(make_episode(), WEB_SHOW)


def test_web_does_not_apply_to_a_link_that_is_not_http():
    assert not tier_web.applies(make_episode(link="ftp://example.com/page"), WEB_SHOW)


def test_web_takes_the_text_after_a_transcript_heading(context, router):
    serve_page(router, page(prose(3) + "<h2>Transcript</h2>" + turns()))
    found = tier_web.fetch(context, web_episode(), WEB_SHOW)
    assert found.source_url == PAGE_URL
    assert (found.segments[0].speaker, found.segments[1].speaker) == (
        "David Roberts",
        "Jesse Jenkins",
    )
    assert found.segments[0].text.startswith("Turn 0 ")
    assert not any("Paragraph" in segment.text for segment in found.segments)


@pytest.mark.parametrize(
    "marker",
    [
        "<h3>Full Transcript</h3>",
        "<p><strong>TRANSCRIPT:</strong></p>",
        "<p>Episode transcript</p>",
    ],
)
def test_web_recognises_transcript_markers(context, router, marker):
    serve_page(router, page(prose(3) + marker + turns()))
    found = tier_web.fetch(context, web_episode(), WEB_SHOW)
    assert found.segments[0].text.startswith("Turn 0 ")


def test_web_reads_speakers_on_lines_of_their_own(context, router):
    serve_page(router, page("<h2>Transcript</h2>" + turns(bare_names=True)))
    found = tier_web.fetch(context, web_episode(), WEB_SHOW)
    assert [(s.speaker, s.text.split()[1]) for s in found.segments[:2]] == [
        ("David Roberts", "0"),
        ("Jesse Jenkins", "1"),
    ]


def test_web_accepts_a_long_body_with_dense_speaker_turns(context, router):
    serve_page(router, page(turns()))
    found = tier_web.fetch(context, web_episode(), WEB_SHOW)
    assert {segment.speaker for segment in found.segments} >= {"David Roberts", "Jesse Jenkins"}


def test_web_rejects_a_long_article_with_no_transcript(context, router):
    serve_page(router, page(prose(60)))
    with pytest.raises(TierFailed, match="no transcript"):
        tier_web.fetch(context, web_episode(), WEB_SHOW)


def test_web_rejects_an_article_quoting_two_people_once_each(context, router):
    body = "<p>Jane Smith: Prices rose.</p>" + prose(40) + "<p>Bob Jones: They fell.</p>"
    serve_page(router, page(body))
    with pytest.raises(TierFailed, match="no transcript"):
        tier_web.fetch(context, web_episode(), WEB_SHOW)


def test_web_reports_the_gate_when_a_marker_leads_to_too_little(context, router):
    serve_page(router, page(prose(40) + "<h2>Transcript</h2><p>Coming soon.</p>"))
    with pytest.raises(TierFailed, match="too short"):
        tier_web.fetch(context, web_episode(), WEB_SHOW)


def test_web_rejects_a_page_with_nothing_extractable(context, router):
    serve_page(router, "<html><body></body></html>")
    with pytest.raises(TierFailed, match="no text"):
        tier_web.fetch(context, web_episode(), WEB_SHOW)


PAYWALL_BLOCK = (
    '<div class="paywall"><h2>This post is for paid subscribers</h2>'
    "<p>Subscribe to continue reading.</p>"
    '<a href="/signin">Already a paid subscriber? Sign in</a></div>'
)


def test_web_rejects_a_paywall_block_that_extraction_strips(context, router):
    # Trafilatura removes this block as boilerplate, leaving a clean 800-word preview.
    html = page("<h2>Transcript</h2>" + turns(40) + PAYWALL_BLOCK)
    assert "paid subscribers" not in (tier_web.extract_main_text(html) or "")
    serve_page(router, html)
    with pytest.raises(TierFailed, match="paywall"):
        tier_web.fetch(context, web_episode(duration_sec=None), WEB_SHOW)


def test_web_rejects_a_preview_behind_a_paywall_in_other_words(context, router):
    block = (
        "<aside><h2>This post is for paying subscribers only</h2><a>Subscribe now</a>"
        "<p>Already have an account? <a>Sign in</a></p></aside>"
    )
    serve_page(router, page("<h2>Transcript</h2>" + turns(40) + block))
    with pytest.raises(TierFailed, match="paywall"):
        tier_web.fetch(context, web_episode(duration_sec=1200), WEB_SHOW)


@pytest.mark.parametrize(
    "aside",
    [
        "<p><strong>David Roberts:</strong> I read the earnings call transcript.</p>",
        "<p><strong>Jesse Jenkins:</strong> Did you see the transcript?</p>",
        "<p>we read the transcript</p>",
    ],
)
def test_web_keeps_the_turns_before_a_spoken_mention_of_a_transcript(context, router, aside):
    serve_page(router, page(turns(40) + aside + turns(20)))
    found = tier_web.fetch(context, web_episode(), WEB_SHOW)
    assert len(found.segments) > 60


def test_web_takes_the_heading_after_credits_in_the_show_notes(context, router):
    credits = "<p>Host: David Roberts</p><p>Guest: Jesse Jenkins</p>"
    serve_page(router, page(credits + "<h2>Transcript</h2>" + turns()))
    found = tier_web.fetch(context, web_episode(), WEB_SHOW)
    assert found.segments[0].text.startswith("Turn 0 ")


def test_web_honours_a_page_that_declares_itself_not_free(context, router):
    # A soft paywall ships the full text and hides it with a script. Taking it would be a bypass.
    flag = '<script type="application/ld+json">{"isAccessibleForFree": false}</script>'
    serve_page(router, page(flag + "<h2>Transcript</h2>" + turns()))
    with pytest.raises(TierFailed, match="paywall"):
        tier_web.fetch(context, web_episode(), WEB_SHOW)


def test_web_is_not_fooled_by_paywall_wording_in_a_script(context, router):
    script = '<script>var label = "this post is for paid subscribers";</script>'
    serve_page(router, page(script + "<h2>Transcript</h2>" + turns()))
    assert tier_web.fetch(context, web_episode(), WEB_SHOW).segments


def test_web_caches_the_page(context, router):
    route = serve_page(router, page("<h2>Transcript</h2>" + turns()))
    episode = web_episode()
    tier_web.fetch(context, episode, WEB_SHOW)
    tier_web.fetch(context, episode, WEB_SHOW)
    assert route.call_count == 1
    cached = context.paths.cache_html / f"{episode.id}.html"
    assert "How the queue got so long" in cached.read_text(encoding="utf-8")


def test_web_refresh_replaces_the_cached_page(context, router):
    stale = page("<p>Coming soon.</p>")
    fresh = page("<h2>Transcript</h2>" + turns())
    route = router.get(PAGE_URL).mock(
        side_effect=[httpx.Response(200, text=stale), httpx.Response(200, text=fresh)]
    )
    episode = web_episode()
    with pytest.raises(TierFailed):
        tier_web.fetch(context, episode, WEB_SHOW)
    context.refresh = True
    assert tier_web.fetch(context, episode, WEB_SHOW).segments
    assert route.call_count == 2


def test_web_does_not_cache_an_error_response(context, router):
    router.get(PAGE_URL).mock(httpx.Response(404))
    episode = web_episode()
    with pytest.raises(httpx.HTTPStatusError):
        tier_web.fetch(context, episode, WEB_SHOW)
    assert not (context.paths.cache_html / f"{episode.id}.html").exists()


def test_web_gives_up_on_an_oversized_page(context, router, monkeypatch):
    monkeypatch.setattr(tier_web, "MAX_PAGE_BYTES", 10)
    serve_page(router, page(turns()))
    with pytest.raises(ValueError, match="exceeds"):
        tier_web.fetch(context, web_episode(), WEB_SHOW)


def test_web_refuses_stacked_compression(context, router):
    router.get(PAGE_URL).mock(stacked_gzip_response())
    with pytest.raises(ValueError, match="encodings"):
        tier_web.fetch(context, web_episode(), WEB_SHOW)


# Tier 3: YouTube captions


CHANNEL = "https://www.youtube.com/@volts"
VIDEO_TITLE = "How the interconnection queue got so long"
YOUTUBE_SHOW = make_show(youtube=CHANNEL)


def video(title: str = VIDEO_TITLE, duration: float | None = 600.0, video_id: str = "abc") -> dict:
    return {"id": video_id, "title": title, "duration": duration}


class FakeYoutube:
    """Stands in for yt_dlp.YoutubeDL. Serves listings, and writes subtitles as yt-dlp would."""

    def __init__(self):
        self.entries: list[dict | None] = [video()]
        self.manual: dict[str, str] = {"en": fixture("voices.vtt")}
        self.automatic: dict[str, str] = {}
        self.list_error: Exception | None = None
        self.subtitle_error: Exception | None = None
        self.subtitle_warnings: list[str] = []
        self.listed: list[dict] = []
        self.downloaded: list[dict] = []

    def __call__(self, options: dict) -> "FakeYoutube":
        self.options = options
        return self

    def __enter__(self) -> "FakeYoutube":
        return self

    def __exit__(self, *_exc) -> None:
        return None

    def extract_info(self, url: str, download: bool = False) -> dict:
        if self.options.get("extract_flat"):
            self.listed.append({"url": url, "options": self.options})
            if self.list_error:
                raise self.list_error
            return {"entries": self.entries}
        self.downloaded.append({"url": url, "options": self.options, "download": download})
        if self.subtitle_error:
            raise self.subtitle_error
        for warning in self.subtitle_warnings:
            self.options["logger"].warning(warning)
        return self._write_subtitles()

    def _write_subtitles(self) -> dict:
        # The same pick process_subtitles makes when no language list is passed.
        available = {**self.automatic, **self.manual}
        order = [*sorted(self.manual), *sorted(self.automatic)]
        english = [language for language in order if language.startswith("en")]
        language = next(iter(english or order), None)
        info = {"subtitles": self.manual, "automatic_captions": self.automatic}
        if language is None:
            return {**info, "requested_subtitles": None}
        target = self.options["outtmpl"].replace("%(id)s.%(ext)s", f"abc.{language}.vtt")
        Path(target).write_text(available[language], encoding="utf-8")
        return {**info, "requested_subtitles": {language: {"ext": "vtt"}}}


@pytest.fixture
def youtube(monkeypatch):
    fake = FakeYoutube()
    monkeypatch.setattr(yt_dlp, "YoutubeDL", fake)
    return fake


def youtube_episode(**fields) -> Episode:
    return make_episode(**{"title": VIDEO_TITLE, "duration_sec": 600, **fields})


def listing_path(context, show_id: str = "volts") -> Path:
    return context.paths.cache / "youtube" / f"{show_id}.json"


def test_youtube_applies_only_to_a_show_with_a_channel():
    assert tier_youtube.applies(make_episode(), YOUTUBE_SHOW)
    assert not tier_youtube.applies(make_episode(), make_show())


def test_listing_is_flat_and_keeps_id_title_and_duration(youtube):
    youtube.entries = [
        {**video(), "view_count": 10},
        None,
        {"id": "no-title"},
        {"title": "no id"},
    ]
    assert tier_youtube.list_channel(CHANNEL) == [video()]
    assert youtube.listed[0]["options"]["extract_flat"] is True


@pytest.mark.parametrize(
    ("given", "listed"),
    [
        (CHANNEL, f"{CHANNEL}/videos"),
        (f"{CHANNEL}/", f"{CHANNEL}/videos"),
        (f"{CHANNEL}/videos", f"{CHANNEL}/videos"),
        (f"{CHANNEL}/streams", f"{CHANNEL}/streams"),
        ("https://www.youtube.com/playlist?list=PL1", "https://www.youtube.com/playlist?list=PL1"),
    ],
)
def test_a_bare_channel_url_lists_the_uploads_tab(youtube, given, listed):
    tier_youtube.list_channel(given)
    assert youtube.listed[0]["url"] == listed


def test_title_match_needs_a_token_set_ratio_of_85():
    episode = youtube_episode()
    above = video("How interconnection queues got so long and slow")  # scores 86.4
    below = video("What the interconnection queue did so wrong")  # scores 83.3
    assert tier_youtube.match_video(episode, [below, above]) == above
    assert tier_youtube.match_video(episode, [below]) is None


def test_title_match_ignores_case_and_punctuation():
    episode = youtube_episode(title="Ep. 12: WHY PJM'S PRICES SPIKED!")
    same = video("ep 12 - why pjm's prices spiked")
    assert tier_youtube.match_video(episode, [same]) == same


def test_title_match_ignores_a_show_prefix_in_the_video_title():
    candidate = video(f"Volts Podcast | {VIDEO_TITLE}")
    assert tier_youtube.match_video(youtube_episode(), [candidate]) == candidate


@pytest.mark.parametrize(
    ("seconds", "matches"), [(570, True), (630, True), (569, False), (631, False)]
)
def test_duration_must_fall_within_five_percent(seconds, matches):
    candidate = video(duration=seconds)
    found = tier_youtube.match_video(youtube_episode(), [candidate])
    assert (found == candidate) is matches


def test_an_unknown_duration_on_either_side_skips_the_check():
    assert tier_youtube.match_video(youtube_episode(), [video(duration=None)])
    assert tier_youtube.match_video(youtube_episode(duration_sec=None), [video(duration=60)])


@pytest.mark.parametrize(
    ("ours", "theirs"),
    [
        ("Episode 101: Grid Weekly", "Episode 102: Grid Weekly"),
        ("Grid Weekly Oct 12 Update", "Grid Weekly Oct 19 Update"),
        ("S3E12: Why the grid matters to everyone", "S3E13: Why the grid matters to everyone"),
        ("The 2023 Outlook for Capacity Markets", "The 2024 Outlook for Capacity Markets"),
    ],
)
def test_a_title_that_differs_by_a_number_is_another_episode(ours, theirs):
    assert tier_youtube.match_video(youtube_episode(title=ours), [video(theirs)]) is None


@pytest.mark.parametrize(
    ("ours", "theirs"),
    [
        ("How the interconnection queue works", "Ep. 12 How the interconnection queue works"),
        ("Ep 7: Why PJM prices spiked in 2024", "Why PJM prices spiked in 2024"),
        ("Episode 012: How the queue got long", "Episode 12: How the queue got long"),
    ],
)
def test_a_number_on_one_side_only_does_not_rule_a_video_out(ours, theirs):
    candidate = video(theirs)
    assert tier_youtube.match_video(youtube_episode(title=ours), [candidate]) == candidate


@pytest.mark.parametrize("title", ["Podcast", "Grid Weekly", "The Energy Gang"])
def test_a_short_title_does_not_match_every_video_that_holds_it(title):
    episode = youtube_episode(title=title, duration_sec=None)
    candidate = video(f"{title}: special guests on what comes next for the grid", duration=3550)
    assert tier_youtube.match_video(episode, [candidate]) is None


def test_a_short_title_still_matches_itself():
    candidate = video("Grid Weekly!")
    assert tier_youtube.match_video(youtube_episode(title="Grid Weekly"), [candidate]) == candidate


def test_a_video_belongs_to_the_episode_it_fits_best():
    march = youtube_episode(title="Why power prices spiked in March", slug="march")
    april = youtube_episode(title="Why power prices spiked in April", slug="april")
    only_video = video(april.title)
    assert tier_youtube.match_video(march, [only_video]) == only_video  # alike, on title alone
    assert tier_youtube.match_video(march, [only_video], [march, april]) is None
    assert tier_youtube.match_video(april, [only_video], [march, april]) == only_video


def test_an_episode_with_a_taken_video_can_still_have_its_next_best():
    march = youtube_episode(title="Why power prices spiked in March", slug="march")
    april = youtube_episode(title="Why power prices spiked in April", slug="april")
    reupload = video("Why power prices spiked in March, again", video_id="reupload")
    found = tier_youtube.match_video(march, [video(april.title), reupload], [march, april])
    assert found == reupload


def test_episodes_with_the_same_title_do_not_share_a_video():
    near = youtube_episode(slug="near", duration_sec=600)
    far = youtube_episode(slug="far", duration_sec=620)
    only_video = video(duration=600)
    assert tier_youtube.match_video(near, [only_video], [near, far]) == only_video
    assert tier_youtube.match_video(far, [only_video], [near, far]) is None


def test_exact_ties_give_a_video_to_one_episode_whatever_the_order():
    first, second = youtube_episode(slug="one"), youtube_episode(slug="two")
    catalog = [first, second]
    owners = [
        episode.id
        for episode in catalog
        if tier_youtube.match_video(episode, [video()], list(reversed(catalog)))
    ]
    assert len(owners) == 1


def test_a_clip_with_the_same_title_loses_to_the_full_episode():
    clip = video(duration=90, video_id="clip")
    full = video(f"{VIDEO_TITLE} with Jesse", duration=600, video_id="full")
    assert tier_youtube.match_video(youtube_episode(), [clip, full]) == full


def test_the_closest_full_title_wins_a_tie_between_subset_titles():
    # Each title holds every word of the episode's, so both score 100 on token_set_ratio.
    longer = video(f"{VIDEO_TITLE}: a very long look at the rules", video_id="longer")
    closer = video(f"{VIDEO_TITLE}!", video_id="closer")
    assert tier_youtube.match_video(youtube_episode(), [longer, closer]) == closer


def test_subtitles_are_requested_without_media_and_with_both_kinds_enabled(context, youtube):
    youtube.manual = {"en": vtt_body(600)}
    tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    call = youtube.downloaded[0]
    assert call["url"] == "https://www.youtube.com/watch?v=abc"
    assert call["download"] is True
    options = call["options"]
    assert options["skip_download"] is True
    assert options["writesubtitles"] is True
    assert options["writeautomaticsub"] is True
    assert options["subtitlesformat"] == "vtt"
    # A language list would download every match. Unset, yt-dlp picks one track, manual first.
    assert "subtitleslangs" not in options


LONG_VTT = vtt_body(600)


def test_youtube_prefers_manual_subtitles(context, youtube):
    youtube.manual = {"en": LONG_VTT}
    youtube.automatic = {"en": fixture("rolling.vtt")}
    found = tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert found.engine == "youtube-manual"
    assert found.source_url == "https://www.youtube.com/watch?v=abc"
    assert found.segments[0].text.endswith(" 0")


def test_youtube_falls_back_on_automatic_captions_and_collapses_them(context, youtube):
    youtube.manual = {}
    youtube.automatic = {"en": fixture("rolling.vtt")}
    youtube.entries = [video(duration=10)]
    found = tier_youtube.fetch(context, youtube_episode(duration_sec=10), YOUTUBE_SHOW)
    assert found.engine == "youtube-auto"
    assert " ".join(s.text for s in found.segments) == (
        "welcome to the show today we talk about the grid"
    )


def test_youtube_uses_the_video_duration_when_the_feed_has_none(context, youtube):
    youtube.manual = {"en": fixture("voices.vtt")}
    with pytest.raises(TierFailed, match="for 600s"):
        tier_youtube.fetch(context, youtube_episode(duration_sec=None), YOUTUBE_SHOW)


def test_youtube_refuses_a_video_with_only_foreign_subtitles(context, youtube):
    youtube.manual = {"es": LONG_VTT}
    with pytest.raises(TierFailed, match="no English subtitles") as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert not failure.value.transient


def test_youtube_fails_when_a_video_has_no_subtitles(context, youtube):
    youtube.manual = {}
    with pytest.raises(TierFailed, match="no English subtitles"):
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)


def test_youtube_fails_when_no_video_matches(context, youtube):
    youtube.entries = [video("Something else entirely")]
    with pytest.raises(TierFailed, match="no matching video") as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert not failure.value.transient
    assert youtube.downloaded == []


def test_youtube_runs_captions_through_the_gate(context, youtube):
    youtube.manual = {"en": fixture("voices.vtt")}
    with pytest.raises(TierFailed, match="too short"):
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)


def test_a_subtitle_download_error_is_transient(context, youtube):
    youtube.subtitle_error = yt_dlp.utils.DownloadError("HTTP Error 429")
    with pytest.raises(TierFailed, match="429") as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert failure.value.transient


def test_a_bot_check_is_transient(context, youtube):
    message = "ERROR: [youtube] abc: Sign in to confirm you're not a bot"
    youtube.subtitle_error = yt_dlp.utils.DownloadError(message)
    with pytest.raises(TierFailed) as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert failure.value.transient


@pytest.mark.parametrize(
    "message",
    [
        "Private video. Sign in if you've been granted access to this video",
        "Video unavailable",
        "This video is unavailable",
        "This video has been removed by the uploader",
        "Join this channel to get access to members-only content like this video",
        "This video is no longer available because the account has been terminated",
        "Sign in to confirm your age. This video may be inappropriate for some users.",
        "This video is not available in your country",
    ],
)
def test_a_video_that_is_gone_fails_for_good(context, youtube, message):
    youtube.subtitle_error = yt_dlp.utils.DownloadError(f"ERROR: [youtube] abc: {message}")
    with pytest.raises(TierFailed) as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert not failure.value.transient


@pytest.mark.parametrize(
    "warning",
    [
        "[youtube] abc: This content isn't available, try again later. The current session "
        "has been rate-limited by YouTube for up to an hour.",
        "[youtube] abc: Sign in to confirm you're not a bot.",
        "[youtube] abc: Playback failed. YouTube is requiring a captcha challenge before playback",
        "[youtube] abc: HTTP Error 429: Too Many Requests",
    ],
)
def test_a_refusal_that_comes_as_a_warning_is_not_a_video_without_subtitles(
    context, youtube, warning
):
    # Formats go unused, so yt-dlp is told not to mind their absence, and then reports why a
    # video will not play as a warning. From the outside this is a video with no subtitles.
    youtube.manual = {}
    youtube.subtitle_warnings = [warning, "No video formats found!"]
    with pytest.raises(TierFailed) as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert failure.value.transient


def test_an_unavailable_video_that_comes_as_a_warning_fails_for_good(context, youtube):
    # What real yt-dlp 2026.10.26 reported for a video that does not exist, with these options.
    youtube.manual = {}
    youtube.subtitle_warnings = [
        "[youtube] This video is unavailable",
        "No video formats found!",
        "Requested format is not available",
    ]
    with pytest.raises(TierFailed, match="no English subtitles") as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert not failure.value.transient


def test_the_channel_listing_is_cached_on_disk(context, youtube):
    youtube.manual = {"en": LONG_VTT}
    tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    context.listed_channels.clear()  # a later run
    tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert len(youtube.listed) == 1
    assert listing_path(context).exists()


def test_an_episode_newer_than_the_listing_refreshes_it(context, youtube):
    youtube.manual = {"en": LONG_VTT}
    atomic_write_json(listing_path(context), [video("An older upload", video_id="old")])
    fresh = youtube_episode(date=date.today() + timedelta(days=1))
    tier_youtube.fetch(context, fresh, YOUTUBE_SHOW)
    assert len(youtube.listed) == 1


def test_a_listing_is_refreshed_at_most_once_a_run(context, youtube):
    youtube.manual = {"en": LONG_VTT}
    fresh = youtube_episode(date=date.today() + timedelta(days=1))
    tier_youtube.fetch(context, fresh, YOUTUBE_SHOW)
    tier_youtube.fetch(context, fresh, YOUTUBE_SHOW)
    assert len(youtube.listed) == 1


def test_refresh_lists_the_channel_again(context, youtube):
    youtube.manual = {"en": LONG_VTT}
    atomic_write_json(listing_path(context), [video("An older upload", video_id="old")])
    context.refresh = True
    assert tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert len(youtube.listed) == 1


def test_a_failed_listing_is_transient_and_not_repeated_within_a_run(context, youtube):
    youtube.list_error = yt_dlp.utils.DownloadError("channel gone")
    for _ in range(2):
        with pytest.raises(TierFailed, match="listing failed") as failure:
            tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
        assert failure.value.transient
    assert len(youtube.listed) == 1


def test_a_failed_refresh_falls_back_on_the_old_listing(context, youtube):
    youtube.manual = {"en": LONG_VTT}
    atomic_write_json(listing_path(context), [video()])
    youtube.list_error = yt_dlp.utils.DownloadError("rate limited")
    fresh = youtube_episode(date=date.today() + timedelta(days=1))
    assert tier_youtube.fetch(context, fresh, YOUTUBE_SHOW).segments


def test_no_match_in_a_listing_that_could_not_be_refreshed_says_nothing(context, youtube):
    atomic_write_json(listing_path(context), [video("An older upload", video_id="old")])
    youtube.list_error = yt_dlp.utils.DownloadError("HTTP Error 429")
    fresh = youtube_episode(date=date.today() + timedelta(days=1))
    for _ in range(2):  # the second episode of a run does not list again, and is no surer
        with pytest.raises(TierFailed, match="no matching video") as failure:
            tier_youtube.fetch(context, fresh, YOUTUBE_SHOW)
        assert failure.value.transient
    assert len(youtube.listed) == 1


def test_no_match_in_a_listing_newer_than_the_episode_is_lasting(context, youtube):
    atomic_write_json(listing_path(context), [video("An older upload", video_id="old")])
    youtube.list_error = yt_dlp.utils.DownloadError("HTTP Error 429")
    new = youtube_episode(title="A brand new upload", date=date.today() + timedelta(days=1))
    with pytest.raises(TierFailed):
        tier_youtube.fetch(context, new, YOUTUBE_SHOW)
    with pytest.raises(TierFailed, match="no matching video") as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert not failure.value.transient


def test_no_match_after_a_refresh_this_run_is_lasting(context, youtube):
    youtube.entries = [video("Something else entirely")]
    context.refresh = True
    for _ in range(2):
        with pytest.raises(TierFailed, match="no matching video") as failure:
            tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
        assert not failure.value.transient
    assert len(youtube.listed) == 1


def test_an_empty_refresh_keeps_the_cached_listing(context, youtube):
    youtube.manual = {"en": LONG_VTT}
    atomic_write_json(listing_path(context), [video()])
    youtube.entries = []
    fresh = youtube_episode(date=date.today() + timedelta(days=1))
    assert tier_youtube.fetch(context, fresh, YOUTUBE_SHOW).segments
    assert json.loads(listing_path(context).read_text(encoding="utf-8")) == [video()]


def test_an_empty_refresh_says_nothing_about_a_video_it_did_not_list(context, youtube):
    atomic_write_json(listing_path(context), [video("An older upload", video_id="old")])
    youtube.entries = []
    fresh = youtube_episode(date=date.today() + timedelta(days=1))
    with pytest.raises(TierFailed, match="no matching video") as failure:
        tier_youtube.fetch(context, fresh, YOUTUBE_SHOW)
    assert failure.value.transient


def test_an_empty_first_listing_is_transient_and_not_cached(context, youtube):
    youtube.entries = []
    with pytest.raises(TierFailed, match="listing failed") as failure:
        tier_youtube.fetch(context, youtube_episode(), YOUTUBE_SHOW)
    assert failure.value.transient
    assert not listing_path(context).exists()


# describe


def test_describe_shows_a_status_code_for_an_http_error():
    request = httpx.Request("GET", CDN)
    response = httpx.Response(404, request=request)
    error = httpx.HTTPStatusError("nope", request=request, response=response)
    assert describe(error) == "http 404"


def test_describe_keeps_a_reason_on_one_short_line():
    reason = describe(ValueError("line one\nline two " + "x" * 500))
    assert "\n" not in reason
    assert reason.startswith("ValueError: line one line two ")
    assert len(reason) <= 300


# The batch: tiers in order, resume and the failure log


FULL_SHOW = make_show(web_transcripts=True, youtube=CHANNEL)


def full_episode(slug: str = "queues", show: str = "volts", **fields) -> Episode:
    """An episode that all three tiers apply to."""
    return make_episode(slug, show, transcript_refs=[ref("a.vtt")], link=PAGE_URL, **fields)


class ScriptedTiers:
    """Replaces each tier's fetch. A tier succeeds unless `outcomes` holds an error for it."""

    def __init__(self):
        self.outcomes: dict[str | tuple[str, str], BaseException] = {}
        self.calls: list[tuple[str, str]] = []
        self.refresh_seen: list[bool] = []

    def fetcher(self, name: str):
        def fetch(context: TierContext, episode: Episode, show: Show) -> Found:
            self.calls.append((episode.id, name))
            self.refresh_seen.append(context.refresh)
            outcome = self.outcomes.get((episode.id, name), self.outcomes.get(name))
            if outcome is not None:
                raise outcome
            return Found(speech(600), f"https://{name}.example/t", engine=f"{name}-engine")

        return fetch


@pytest.fixture
def tiers(monkeypatch):
    script = ScriptedTiers()
    for name, module in pipeline.TIERS.items():
        monkeypatch.setattr(module, "fetch", script.fetcher(name))
    return script


def run_batch(
    paths,
    episodes: list[Episode],
    shows: tuple[Show, ...] = (FULL_SHOW,),
    tier_names: tuple[str, ...] = ("rss", "web", "youtube"),
    retry: bool = False,
    limit: int | None = None,
    workers: int = 2,
) -> tuple[pipeline.Plan, list[pipeline.Result]]:
    by_id = {show.id: show for show in shows}
    plan = pipeline.plan_fetch(paths, episodes, by_id, list(tier_names), retry, limit)
    results: list[pipeline.Result] = []
    with make_client() as client:
        pipeline.run_jobs(client, paths, plan.jobs, workers, results.append, retry)
    return plan, results


def manifest(paths) -> list[dict]:
    return read_jsonl_dicts(paths.manifests / "transcripts.jsonl")


def attempts(paths) -> list[tuple[str, str, str, str]]:
    return [
        (row["episode"], row["tier"], row["outcome"], row["reason"]) for row in manifest(paths)
    ]


def stored(paths, episode: Episode) -> Transcript:
    return read_model(transcript_path(paths, episode), Transcript)


def test_the_first_tier_to_pass_ends_the_search(paths, tiers):
    episode = full_episode()
    run_batch(paths, [episode])
    assert tiers.calls == [(episode.id, "rss")]
    assert stored(paths, episode).source == "publisher-rss"


def test_tiers_run_in_order_until_one_passes(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("nothing usable")
    _, results = run_batch(paths, [episode])
    assert tiers.calls == [(episode.id, "rss"), (episode.id, "web")]
    assert stored(paths, episode).source == "publisher-web"
    assert results[0].source == "publisher-web"


def test_the_last_tier_is_reached_when_the_others_fail(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("nothing usable")
    tiers.outcomes["web"] = TierFailed("paywall: subscribe to continue")
    run_batch(paths, [episode])
    assert [name for _, name in tiers.calls] == ["rss", "web", "youtube"]
    assert stored(paths, episode).source == "youtube-captions"


def test_the_tier_list_chooses_the_tiers_and_their_order(paths, tiers):
    episode = full_episode()
    run_batch(paths, [episode], tier_names=("youtube", "rss"))
    assert tiers.calls == [(episode.id, "youtube")]


def test_a_tier_that_does_not_apply_is_neither_tried_nor_logged(paths, tiers):
    episode = make_episode(link=PAGE_URL)
    tiers.outcomes["web"] = TierFailed("nothing usable")
    plan, _ = run_batch(paths, [episode], shows=(make_show(web_transcripts=True),))
    assert [name for _, name in tiers.calls] == ["web"]
    assert [row["tier"] for row in manifest(paths)] == ["web"]
    assert plan.jobs[0].tiers == ["web"]


def test_an_episode_no_tier_applies_to_is_counted_not_tried(paths, tiers):
    plan, results = run_batch(paths, [make_episode()], shows=(make_show(),))
    assert (plan.no_tier, results, tiers.calls) == (1, [], [])
    assert manifest(paths) == []


def test_the_saved_transcript_carries_its_provenance(paths, tiers):
    episode = full_episode()
    before = datetime.now(UTC)
    run_batch(paths, [episode])
    transcript = stored(paths, episode)
    assert transcript.episode_id == episode.id
    assert transcript.source_url == "https://rss.example/t"
    assert transcript.engine == "rss-engine"
    assert transcript.language == "en"
    assert transcript.word_count == 600
    assert before <= transcript.fetched_at <= datetime.now(UTC)


def test_a_transcript_written_after_planning_is_kept(paths, tiers):
    # ASR runs beside fetch, so a transcript can land between the plan and the save.
    episode = full_episode()
    plan = pipeline.plan_fetch(paths, [episode], {FULL_SHOW.id: FULL_SHOW}, ["rss"], False, None)
    asr = Transcript(
        episode_id=episode.id,
        source="asr-parakeet",
        fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
        segments=[Segment(start=0.0, end=1.0, text="Words the engine heard.")],
    )
    save_transcript(paths, episode, asr)
    results: list[pipeline.Result] = []
    with make_client() as client:
        pipeline.run_jobs(client, paths, plan.jobs, 1, results.append)

    assert stored(paths, episode).source == "asr-parakeet"
    assert (results[0].source, results[0].kept) == (None, True)
    assert manifest(paths)[-1]["outcome"] == "skipped"


TIER_SOURCES = [
    ("rss", "publisher-rss"),
    ("web", "publisher-web"),
    ("youtube", "youtube-captions"),
]


def write_spelling_rules(paths) -> list[Correction]:
    paths.registry.mkdir(exist_ok=True)
    (paths.registry / "asr_corrections.yaml").write_text(
        '- {from: "Kaiso", to: "CAISO", ignore_case: true}\n- {from: "Er cot", to: "ERCOT"}\n',
        encoding="utf-8",
    )
    return load_corrections(paths)


def tier_finds(monkeypatch, tier: str, *segments: Segment) -> None:
    found = Found(list(segments), f"https://{tier}.example/t")
    monkeypatch.setattr(pipeline.TIERS[tier], "fetch", lambda *_: found)


@pytest.mark.parametrize(("tier", "source"), TIER_SOURCES)
def test_every_tier_stores_the_corrected_text_and_records_the_rules(
    paths, monkeypatch, tier, source
):
    rules = write_spelling_rules(paths)
    tier_finds(monkeypatch, tier, Segment(text="We saw Kaiso clear high."))
    episode = full_episode()

    run_batch(paths, [episode], tier_names=(tier,))

    transcript = stored(paths, episode)
    assert transcript.source == source
    assert transcript.segments[0].text == "We saw CAISO clear high."
    assert transcript.corrections == fingerprint(rules)


@pytest.mark.parametrize(("tier", "source"), TIER_SOURCES)
def test_no_tier_lets_a_rule_fire_inside_another_word(paths, monkeypatch, tier, source):
    write_spelling_rules(paths)
    tier_finds(monkeypatch, tier, Segment(text="Kaisoville, MyKaiso and Kaiso2, then Kaiso."))
    episode = full_episode()

    run_batch(paths, [episode], tier_names=(tier,))

    assert stored(paths, episode).segments[0].text == "Kaisoville, MyKaiso and Kaiso2, then CAISO."


@pytest.mark.parametrize(("tier", "source"), TIER_SOURCES)
def test_no_tier_lets_a_rule_touch_speakers_timing_or_blocks(paths, monkeypatch, tier, source):
    write_spelling_rules(paths)
    found = [
        Segment(start=0.0, end=30.0, speaker="Kaiso", text="Er cot and Kaiso cleared."),
        Segment(start=30.0, end=90.0, speaker="Er cot", text="Kaiso again."),
        Segment(start=90.0, end=170.0, speaker="Er cot", text="Plain words."),
    ]
    tier_finds(monkeypatch, tier, *found)
    episode = full_episode()

    run_batch(paths, [episode], tier_names=(tier,))

    transcript = stored(paths, episode)
    assert [(s.start, s.end, s.speaker) for s in transcript.segments] == [
        (s.start, s.end, s.speaker) for s in found
    ]
    assert [(p.block, p.start, p.speaker) for p in to_paragraphs(transcript)] == [
        (p.block, p.start, p.speaker) for p in to_paragraphs(as_transcript(found))
    ]


def test_the_log_and_the_result_count_the_words_that_were_stored(paths, monkeypatch):
    write_spelling_rules(paths)
    tier_finds(monkeypatch, "rss", Segment(text="Er cot"))
    episode = full_episode()

    _, results = run_batch(paths, [episode], tier_names=("rss",))

    assert results[0].words == 1
    assert attempts(paths)[0][3] == "1 words"


def test_with_no_rules_a_tier_stores_the_text_it_found(paths, monkeypatch):
    tier_finds(monkeypatch, "rss", Segment(text="We saw Kaiso clear high."))
    episode = full_episode()

    run_batch(paths, [episode], tier_names=("rss",))

    transcript = stored(paths, episode)
    assert transcript.segments[0].text == "We saw Kaiso clear high."
    assert transcript.corrections is None


def test_a_real_feed_transcript_is_corrected_and_keeps_its_speaker_label(paths, router):
    write_spelling_rules(paths)
    cue = "00:00.000 --> 00:00.900\n<v Kaiso>Kaiso cleared high\n\n"
    body = LONG_VTT.replace("WEBVTT\n\n", f"WEBVTT\n\n{cue}", 1)
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(200, text=body))
    episode = full_episode()

    run_batch(paths, [episode], tier_names=("rss",))

    first = stored(paths, episode).segments[0]
    assert (first.speaker, first.text) == ("Kaiso", "CAISO cleared high")


def test_an_episode_with_a_transcript_is_skipped(paths, tiers):
    episode = full_episode()
    run_batch(paths, [episode])
    tiers.calls.clear()
    plan, results = run_batch(paths, [episode])
    assert (plan.have, results, tiers.calls) == (1, [], [])


def test_any_transcript_counts_even_one_from_another_stage(paths, tiers):
    episode = full_episode()
    save_transcript(
        paths,
        episode,
        Transcript(
            episode_id=episode.id,
            source="asr-parakeet",
            fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
            segments=[Segment(text="Hello.")],
        ),
    )
    plan, _ = run_batch(paths, [episode])
    assert (plan.have, tiers.calls) == (1, [])
    assert stored(paths, episode).source == "asr-parakeet"


def test_every_attempt_is_logged_with_its_outcome_and_reason(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("too short: 12 words for 600s")
    run_batch(paths, [episode])
    assert attempts(paths) == [
        (episode.id, "rss", "failed", "too short: 12 words for 600s"),
        (episode.id, "web", "ok", "600 words"),
    ]
    assert datetime.fromisoformat(manifest(paths)[0]["at"]).tzinfo is not None


def test_a_full_failure_is_logged_and_reported_tier_by_tier(paths, tiers):
    episode = full_episode()
    for name in pipeline.TIERS:
        tiers.outcomes[name] = TierFailed(f"{name} empty")
    _, results = run_batch(paths, [episode])
    assert [row[1:3] for row in attempts(paths)] == [
        ("rss", "failed"),
        ("web", "failed"),
        ("youtube", "failed"),
    ]
    assert results[0].source is None
    assert results[0].failures == ["rss: rss empty", "web: web empty", "youtube: youtube empty"]
    assert not has_transcript(paths, episode)


def test_a_known_failure_is_skipped(paths, tiers):
    episode = full_episode()
    for name in pipeline.TIERS:
        tiers.outcomes[name] = TierFailed("nothing usable")
    run_batch(paths, [episode])
    tiers.calls.clear()
    plan, results = run_batch(paths, [episode])
    assert (plan.known_failures, results, tiers.calls) == (1, [], [])


def test_retry_tries_a_known_failure_again_and_refreshes_caches(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("nothing usable")
    tiers.outcomes["web"] = TierFailed("nothing usable")
    tiers.outcomes["youtube"] = TierFailed("nothing usable")
    run_batch(paths, [episode])
    tiers.outcomes.clear()
    tiers.calls.clear()
    tiers.refresh_seen.clear()
    run_batch(paths, [episode], retry=True)
    assert tiers.calls == [(episode.id, "rss")]
    assert tiers.refresh_seen == [True]
    assert stored(paths, episode).source == "publisher-rss"


def test_a_failure_in_one_tier_leaves_the_untried_tiers_open(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("nothing usable")
    run_batch(paths, [episode], tier_names=("rss",))
    tiers.calls.clear()
    run_batch(paths, [episode], tier_names=("rss", "web"))
    assert tiers.calls == [(episode.id, "web")]


def test_a_transient_failure_is_tried_again_without_retry(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("timed out", transient=True)
    run_batch(paths, [episode], tier_names=("rss",))
    assert attempts(paths)[0][2] == "error"
    tiers.outcomes.clear()
    run_batch(paths, [episode], tier_names=("rss",))
    assert has_transcript(paths, episode)


def test_only_the_latest_attempt_at_a_tier_decides_whether_it_is_known(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("nothing usable")
    run_batch(paths, [episode], tier_names=("rss",))
    tiers.outcomes["rss"] = TierFailed("timed out", transient=True)
    run_batch(paths, [episode], tier_names=("rss",), retry=True)
    tiers.calls.clear()
    run_batch(paths, [episode], tier_names=("rss",))
    assert tiers.calls == [(episode.id, "rss")]


def test_a_deleted_transcript_is_fetched_again(paths, tiers):
    episode = full_episode()
    run_batch(paths, [episode])
    transcript_path(paths, episode).unlink()
    tiers.calls.clear()
    run_batch(paths, [episode])
    assert has_transcript(paths, episode)


@pytest.mark.parametrize(
    ("error", "outcome", "reason"),
    [
        (ValueError("bad bytes"), "failed", "ValueError: bad bytes"),
        (httpx.ConnectError("offline"), "error", "ConnectError: offline"),
    ],
)
def test_an_unexpected_error_costs_only_that_tier(paths, tiers, error, outcome, reason):
    bad, good = full_episode("bad"), full_episode("good")
    tiers.outcomes[(bad.id, "rss")] = error
    run_batch(paths, [bad, good])
    assert (bad.id, "rss", outcome, reason) in attempts(paths)
    assert stored(paths, bad).source == "publisher-web"
    assert stored(paths, good).source == "publisher-rss"


def test_a_failed_save_costs_only_that_tier(paths, tiers, monkeypatch):
    bad, good = full_episode("bad"), full_episode("good")
    real_save = pipeline.save_new_transcript

    def save(paths, episode, transcript):
        if episode.id == bad.id and transcript.source == "publisher-rss":
            raise ValueError("cannot serialize")
        return real_save(paths, episode, transcript)

    monkeypatch.setattr(pipeline, "save_new_transcript", save)
    _, results = run_batch(paths, [bad, good], workers=1)
    assert len(results) == 2
    assert (bad.id, "rss", "failed", "ValueError: cannot serialize") in attempts(paths)
    assert stored(paths, bad).source == "publisher-web"
    assert stored(paths, good).source == "publisher-rss"


def test_a_full_disk_is_not_remembered_against_the_episode(paths, tiers, monkeypatch):
    episode = full_episode()

    def full_disk(*_args):
        raise OSError(errno.ENOSPC, "No space left on device")

    monkeypatch.setattr(pipeline, "save_new_transcript", full_disk)
    run_batch(paths, [episode], tier_names=("rss",))
    assert attempts(paths)[0][2] == "error"
    plan, _ = run_batch(paths, [episode], tier_names=("rss",))
    assert (plan.known_failures, len(plan.jobs)) == (0, 1)


def test_a_split_emoji_costs_one_character_and_nothing_else(paths, router):
    body = json.dumps({"segments": [{"body": f"{SENTENCE} \ud83d"} for _ in range(30)]})
    episodes = [
        make_episode(slug, transcript_refs=[ref("a.json", "application/json")])
        for slug in ("one", "two")
    ]
    router.get(f"{CDN}/a.json").mock(httpx.Response(200, text=body))
    _, results = run_batch(paths, episodes, shows=(make_show(),), tier_names=("rss",), workers=1)
    assert [result.source for result in results] == ["publisher-rss"] * 2
    assert stored(paths, episodes[0]).segments[0].text == SENTENCE


@pytest.mark.parametrize(("status", "outcome"), [(404, "failed"), (503, "error")])
def test_http_errors_are_sorted_into_lasting_and_transient(paths, tiers, status, outcome):
    request = httpx.Request("GET", CDN)
    response = httpx.Response(status, request=request)
    episode = full_episode()
    tiers.outcomes["web"] = httpx.HTTPStatusError("nope", request=request, response=response)
    run_batch(paths, [episode], tier_names=("web",))
    assert attempts(paths)[0][2:] == (outcome, f"http {status}")


def log_attempts(paths, episode: Episode, outcome: str, *days: str) -> None:
    for day in days:
        row = {
            "episode": episode.id,
            "tier": "rss",
            "outcome": outcome,
            "reason": "ConnectError: refused",
            "at": f"{day}T12:00:00+00:00",
        }
        append_jsonl(paths.manifests / "transcripts.jsonl", row)


def test_an_error_on_three_separate_days_becomes_a_known_failure(paths, tiers):
    episode = full_episode()
    log_attempts(paths, episode, "error", "2026-10-01", "2026-10-02", "2026-10-09")
    plan, results = run_batch(paths, [episode], tier_names=("rss",))
    assert (plan.known_failures, results, tiers.calls) == (1, [], [])


def test_errors_in_one_day_are_an_outage_and_prove_nothing(paths, tiers):
    episode = full_episode()
    log_attempts(paths, episode, "error", *["2026-10-01"] * 9)
    assert run_batch(paths, [episode], tier_names=("rss",))[0].known_failures == 0


def test_an_attempt_that_got_through_ends_a_run_of_errors(paths, tiers):
    episode = full_episode()
    log_attempts(paths, episode, "error", "2026-10-01", "2026-10-02")
    log_attempts(paths, episode, "failed", "2026-10-03")
    log_attempts(paths, episode, "error", "2026-10-04")
    assert run_batch(paths, [episode], tier_names=("rss",))[0].known_failures == 0


def test_retry_reaches_an_error_that_was_given_up_on(paths, tiers):
    episode = full_episode()
    log_attempts(paths, episode, "error", "2026-10-01", "2026-10-02", "2026-10-03")
    assert run_batch(paths, [episode], tier_names=("rss",), retry=True)[1]


def test_limit_moves_on_past_episodes_that_hit_an_error(paths, tiers):
    episodes = [full_episode(f"ep{index}") for index in range(5)]
    for episode in episodes[:2]:
        tiers.outcomes[(episode.id, "rss")] = TierFailed("timed out", transient=True)
    runs = []
    for _ in range(3):
        tiers.calls.clear()
        run_batch(paths, episodes, tier_names=("rss",), limit=2, workers=1)
        runs.append([episode_id[-3:] for episode_id, _ in tiers.calls])
    assert runs == [["ep0", "ep1"], ["ep2", "ep3"], ["ep4", "ep0"]]


def test_episodes_that_hit_an_error_take_turns_under_a_limit(paths, tiers):
    episodes = [full_episode(f"ep{index}") for index in range(3)]
    log_attempts(paths, episodes[0], "error", "2026-10-03")
    log_attempts(paths, episodes[1], "error", "2026-10-01")
    log_attempts(paths, episodes[2], "error", "2026-10-02")
    plan = pipeline.plan_fetch(paths, episodes, {"volts": FULL_SHOW}, ["rss"], limit=2)
    assert [job.episode.id[-3:] for job in plan.jobs] == ["ep1", "ep2"]


def test_a_video_serves_one_episode_across_a_batch(paths, youtube):
    first = make_episode("march", title="Why power prices spiked in March")
    second = make_episode("april", title="Why power prices spiked in April")
    youtube.entries = [video(second.title, video_id="april-video")]
    youtube.manual = {"en": vtt_body(600)}
    write_catalog(paths, first, second)
    run_batch(paths, [first, second], shows=(YOUTUBE_SHOW,), tier_names=("youtube",), workers=1)
    assert not has_transcript(paths, first)
    assert stored(paths, second).source_url.endswith("april-video")


def test_a_rate_limit_on_a_refresh_leaves_a_new_episode_for_the_next_run(paths, youtube):
    youtube.manual = {"en": vtt_body(600)}
    listing = paths.cache / "youtube" / "volts.json"
    atomic_write_json(listing, [video("An older upload", video_id="old")])
    episode = youtube_episode(date=date.today() + timedelta(days=1))

    youtube.list_error = yt_dlp.utils.DownloadError("HTTP Error 429")
    run_batch(paths, [episode], shows=(YOUTUBE_SHOW,), tier_names=("youtube",))
    assert attempts(paths)[0][2] == "error"

    youtube.list_error = None
    plan, _ = run_batch(paths, [episode], shows=(YOUTUBE_SHOW,), tier_names=("youtube",))
    assert plan.known_failures == 0
    assert has_transcript(paths, episode)


def test_limit_counts_only_work_still_to_do(paths, tiers):
    first, second, third = (full_episode(slug) for slug in ("one", "two", "three"))
    run_batch(paths, [first])
    tiers.calls.clear()
    run_batch(paths, [first, second, third], limit=1)
    assert tiers.calls == [(second.id, "rss")]


def test_a_batch_keeps_its_order_when_it_is_limited(paths, tiers):
    episodes = [full_episode(f"ep{index}") for index in range(5)]
    plan, _ = run_batch(paths, episodes, limit=2)
    assert [job.episode for job in plan.jobs] == episodes[:2]


def test_workers_share_the_batch_without_losing_or_repeating_work(paths, tiers):
    episodes = [full_episode(f"ep{index}") for index in range(20)]
    _, results = run_batch(paths, episodes, workers=6)
    assert sorted(result.episode.id for result in results) == sorted(e.id for e in episodes)
    assert sorted(tiers.calls) == sorted((e.id, "rss") for e in episodes)
    assert all(has_transcript(paths, episode) for episode in episodes)
    assert len(manifest(paths)) == 20


def test_an_interrupted_run_resumes_without_repeating_finished_work(paths, tiers):
    first, second, third = (full_episode(slug) for slug in ("one", "two", "three"))
    tiers.outcomes[(second.id, "rss")] = KeyboardInterrupt()
    with pytest.raises(KeyboardInterrupt):
        run_batch(paths, [first, second, third], workers=1)
    assert has_transcript(paths, first)
    assert not has_transcript(paths, second)

    tiers.outcomes.clear()
    tiers.calls.clear()
    run_batch(paths, [first, second, third])
    assert (first.id, "rss") not in tiers.calls
    assert all(has_transcript(paths, episode) for episode in (first, second, third))


def test_a_run_killed_mid_write_of_the_log_still_resumes(paths, tiers):
    episode = full_episode()
    tiers.outcomes["rss"] = TierFailed("nothing usable")
    run_batch(paths, [episode], tier_names=("rss",))
    with (paths.manifests / "transcripts.jsonl").open("a", encoding="utf-8") as log:
        log.write('{"episode": "torn-li')
    tiers.calls.clear()
    plan, _ = run_batch(paths, [episode], tier_names=("rss",))
    assert (plan.known_failures, tiers.calls) == (1, [])


def test_undecodable_bytes_in_the_log_do_not_stop_a_resume(paths, tiers):
    log = paths.manifests / "transcripts.jsonl"
    log.parent.mkdir(parents=True)
    log.write_bytes(b'{"episode": "\xff\xfe\n')
    assert run_batch(paths, [full_episode()])[1]


KILLED_RUN = """
import os, signal, time

from kb.config import get_paths
from kb.http import make_client
from kb.models import Episode, Segment, Show, TranscriptRef
from kb.transcripts import pipeline, tier_rss
from kb.transcripts.common import Found

segments = [Segment(text="word " * 40) for _ in range(20)]


def fetch(context, episode, show):
    if episode.guid == "ep3":
        os.kill(os.getpid(), signal.SIGKILL)
        time.sleep(30)  # kill() can return before a multi-threaded process has stopped
    return Found(segments, "https://rss.example/t")


tier_rss.fetch = fetch
paths = get_paths()
episodes = [
    Episode(
        id=f"volts-2024-05-22-ep{index}",
        show_id="volts",
        guid=f"ep{index}",
        title="t",
        date="2024-05-22",
        duration_sec=600,
        transcript_refs=[TranscriptRef(url="https://cdn.example.com/a.vtt", language="en")],
    )
    for index in range(6)
]
show = Show(id="volts", name="Volts")
plan = pipeline.plan_fetch(paths, episodes, {"volts": show}, ["rss"], False, None)
with make_client() as client:
    pipeline.run_jobs(client, paths, plan.jobs, 1, lambda _result: None)
"""


def test_a_real_sigkill_mid_batch_leaves_a_state_that_resumes(paths, tiers):
    environment = {**os.environ, "KB_ROOT": str(paths.root)}
    killed = subprocess.run([sys.executable, "-c", KILLED_RUN], env=environment, timeout=60)
    assert killed.returncode == -signal.SIGKILL

    episodes = [make_episode(f"ep{index}", transcript_refs=[ref("a.vtt")]) for index in range(6)]
    done = [episode for episode in episodes if has_transcript(paths, episode)]
    assert [episode.guid for episode in done] == ["ep0", "ep1", "ep2"]
    assert all(stored(paths, episode).word_count for episode in done)

    run_batch(paths, episodes)
    assert sorted(tiers.calls) == sorted((episode.id, "rss") for episode in episodes[3:])
    assert all(has_transcript(paths, episode) for episode in episodes)


# Choosing the episodes


def write_registry(paths, *shows: Show) -> None:
    entries = [show.model_dump(exclude_defaults=True) for show in shows]
    atomic_write_text(paths.registry / "podcasts.yaml", yaml.safe_dump({"shows": entries}))


def write_catalog(paths, *episodes: Episode) -> None:
    for show_id in {episode.show_id for episode in episodes}:
        rows = [episode for episode in episodes if episode.show_id == show_id]
        write_jsonl(paths.catalog_episodes / f"{show_id}.jsonl", rows)


def write_selection(paths, *episodes: Episode) -> None:
    scored = [
        ScoredEpisode(episode, score=1.0, keyword_score=0.0, keyword_total=0.0, reasons=[])
        for episode in episodes
    ]
    write_jsonl(paths.selection, selection_rows(scored))


def test_episodes_come_from_the_selection_in_rank_order(paths):
    first, second, unselected = (full_episode(slug) for slug in ("one", "two", "three"))
    write_catalog(paths, first, second, unselected)
    write_selection(paths, second, first)
    episodes, _ = pipeline.load_episodes(paths, [FULL_SHOW], use_selection=True)
    assert [episode.id for episode in episodes] == [second.id, first.id]


def test_all_means_every_catalogued_episode(paths):
    first, second = full_episode("one"), full_episode("two")
    write_catalog(paths, first, second)
    write_selection(paths, first)
    episodes, _ = pipeline.load_episodes(paths, [FULL_SHOW], use_selection=False)
    assert {episode.id for episode in episodes} == {first.id, second.id}


def test_a_selection_row_with_no_catalog_entry_is_dropped(paths):
    kept, gone = full_episode("kept"), full_episode("gone")
    write_catalog(paths, kept)
    write_selection(paths, gone, kept)
    assert pipeline.load_episodes(paths, [FULL_SHOW], use_selection=True)[0] == [kept]


def test_only_the_given_shows_are_read(paths):
    volts, other = full_episode("a"), full_episode("b", "other")
    write_catalog(paths, volts, other)
    write_selection(paths, volts, other)
    assert pipeline.load_episodes(paths, [FULL_SHOW], use_selection=True)[0] == [volts]


def test_an_unreadable_catalog_line_costs_only_that_line(paths):
    episode = full_episode()
    write_catalog(paths, episode)
    with (paths.catalog_episodes / "volts.jsonl").open("a", encoding="utf-8") as catalog:
        catalog.write("{not json\n")
    assert pipeline.load_episodes(paths, [FULL_SHOW], use_selection=False) == ([episode], 1)


# The commands


runner = CliRunner()


@pytest.fixture
def world(paths):
    """A registry, a catalog and a selection of two episodes from one show."""
    first, second = full_episode("one"), full_episode("two")
    write_registry(paths, FULL_SHOW)
    write_catalog(paths, first, second)
    write_selection(paths, first, second)
    return first, second


def cli(*arguments: str):
    return runner.invoke(transcripts_cli, list(arguments))


def test_fetch_prints_a_line_per_episode_and_a_summary(world, tiers):
    first, second = world
    tiers.outcomes[(second.id, "rss")] = TierFailed("nothing\nusable")
    tiers.outcomes[(second.id, "web")] = TierFailed("no text")
    tiers.outcomes[(second.id, "youtube")] = TierFailed("no matching video")
    result = cli("fetch")
    assert result.exit_code == 0
    lines = result.output.splitlines()
    assert sorted(lines[:2]) == [
        f"failed {second.id} rss: nothing usable; web: no text; youtube: no matching video",
        f"saved {first.id} publisher-rss 600 words",
    ]
    assert lines[2:] == ["saved=1 failed=1 have=0 known_failures=0 no_tier=0"]


def test_fetch_summary_counts_what_it_skipped(world, tiers):
    first, second = world
    tiers.outcomes[(second.id, "rss")] = TierFailed("nothing usable")
    tiers.outcomes[(second.id, "web")] = TierFailed("nothing usable")
    tiers.outcomes[(second.id, "youtube")] = TierFailed("nothing usable")
    cli("fetch")
    assert cli("fetch").output == "saved=0 failed=0 have=1 known_failures=1 no_tier=0\n"


def test_fetch_retry_flag_reaches_known_failures(world, tiers):
    _, second = world
    tiers.outcomes[(second.id, "rss")] = TierFailed("nothing usable")
    cli("fetch", "--tiers", "rss")
    tiers.outcomes.clear()
    assert "saved=1" in cli("fetch", "--tiers", "rss", "--retry").output


def test_fetch_tiers_flag_limits_the_tiers(world, tiers):
    cli("fetch", "--tiers", "web,youtube", "--limit", "1")
    assert [name for _, name in tiers.calls] == ["web"]


def test_fetch_limit_and_workers_flags(world, tiers):
    result = cli("fetch", "--limit", "1", "--workers", "1")
    assert result.exit_code == 0
    assert tiers.calls == [(world[0].id, "rss")]


def test_fetch_all_reaches_episodes_outside_the_selection(world, paths, tiers):
    extra = full_episode("extra")
    write_catalog(paths, *world, extra)
    cli("fetch")
    assert (extra.id, "rss") not in tiers.calls
    assert "saved=1" in cli("fetch", "--all").output
    assert (extra.id, "rss") in tiers.calls


def test_fetch_all_works_with_no_selection_file(paths, tiers):
    write_registry(paths, FULL_SHOW)
    write_catalog(paths, full_episode())
    assert "saved=1" in cli("fetch", "--all").output


def test_fetch_show_flag_is_repeatable_and_filters(paths, tiers):
    shows = [make_show(name, youtube=CHANNEL) for name in ("a", "b", "c")]
    episodes = [make_episode("e", show.id, transcript_refs=[ref("v.vtt")]) for show in shows]
    write_registry(paths, *shows)
    write_catalog(paths, *episodes)
    write_selection(paths, *episodes)
    assert cli("fetch", "--show", "a", "--show", "c").exit_code == 0
    assert sorted(episode_id for episode_id, _ in tiers.calls) == [episodes[0].id, episodes[2].id]


def test_fetch_refuses_an_unknown_show(world, tiers):
    result = cli("fetch", "--show", "nope")
    assert result.exit_code == 2
    assert tiers.calls == []


@pytest.mark.parametrize("value", ["bogus", "rss,bogus", ""])
def test_fetch_refuses_an_unknown_tier(world, tiers, value):
    result = cli("fetch", "--tiers", value)
    assert result.exit_code == 2
    assert tiers.calls == []


def test_fetch_without_a_selection_says_what_to_do(paths, tiers):
    write_registry(paths, FULL_SHOW)
    write_catalog(paths, full_episode())
    result = cli("fetch")
    assert result.exit_code == 1
    assert "kb select run" in result.output
    assert "--all" in result.output


def test_fetch_reports_unreadable_catalog_lines(world, paths, tiers):
    with (paths.catalog_episodes / "volts.jsonl").open("a", encoding="utf-8") as catalog:
        catalog.write("{not json\n")
    assert "skipped 1 unreadable catalog lines" in cli("fetch").output


def test_an_interrupted_fetch_exits_130_with_a_summary(world, tiers):
    tiers.outcomes["rss"] = KeyboardInterrupt()
    result = cli("fetch", "--workers", "1")
    assert result.exit_code == 130
    assert result.output.splitlines()[-1].endswith(" interrupted")


def test_an_interrupted_fetch_counts_jobs_that_finish_on_the_way_out(world, monkeypatch):
    first, second = world
    both_running = threading.Barrier(2)

    def fetch(_context: TierContext, episode: Episode, _show: Show) -> Found:
        both_running.wait(timeout=5)
        if episode.id == second.id:
            raise KeyboardInterrupt
        time.sleep(0.2)  # still running when the interrupt reaches the main thread
        return Found(speech(600), "https://rss.example/t")

    monkeypatch.setattr(tier_rss, "fetch", fetch)
    result = cli("fetch", "--workers", "2")
    assert result.exit_code == 130
    assert f"saved {first.id} publisher-rss 600 words" in result.output
    assert result.output.splitlines()[-1].startswith("saved=1 ")


def test_status_counts_by_source_and_show_and_says_what_remains(paths):
    done_a, done_b, left = full_episode("a"), full_episode("b"), full_episode("c")
    other, other_left = full_episode("d", "other"), full_episode("e", "other")
    write_registry(paths, FULL_SHOW, make_show("other"))
    write_catalog(paths, done_a, done_b, left, other, other_left)
    write_selection(paths, done_a, done_b, left, other, other_left)
    for episode, source in (
        (done_a, "publisher-rss"),
        (done_b, "youtube-captions"),
        (other, "publisher-rss"),
    ):
        transcript = Transcript(
            episode_id=episode.id,
            source=source,
            fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
            segments=[Segment(text="Hello.")],
        )
        save_transcript(paths, episode, transcript)

    result = cli("status")
    assert result.exit_code == 0
    assert result.output.splitlines() == [
        "source publisher-rss 2",
        "source youtube-captions 1",
        "show other have=1 remaining=1",
        "show volts have=2 remaining=1",
        "total=3 remaining=2 of=selection",
    ]


def test_status_without_a_selection_measures_against_the_catalog(paths):
    write_registry(paths, FULL_SHOW)
    write_catalog(paths, full_episode())
    assert cli("status").output.splitlines() == [
        "show volts have=0 remaining=1",
        "total=0 remaining=1 of=catalog",
    ]


def test_status_on_an_empty_repo_is_all_zeroes(paths):
    assert cli("status").output.splitlines() == ["total=0 remaining=0 of=catalog"]


def test_status_counts_a_damaged_transcript_without_stopping(paths):
    write_registry(paths, FULL_SHOW)
    episode = full_episode()
    write_catalog(paths, episode)
    path = transcript_path(paths, episode)
    path.parent.mkdir(parents=True)
    path.write_text("{", encoding="utf-8")
    assert "source unreadable 1" in cli("status").output


def test_fetch_through_every_real_tier(context, paths, router, youtube):
    """The feed link is dead and the page is paywalled, so the captions win."""
    router.get(f"{CDN}/a.vtt").mock(httpx.Response(404))
    html = page("<h2>Transcript</h2>" + turns(40) + PAYWALL_BLOCK)
    router.get(PAGE_URL).mock(httpx.Response(200, text=html))
    youtube.manual = {"en": vtt_body(600)}
    episode = full_episode(title=VIDEO_TITLE)
    write_registry(paths, FULL_SHOW)
    write_catalog(paths, episode)
    write_selection(paths, episode)

    result = cli("fetch")

    assert result.exit_code == 0, result.output
    assert f"saved {episode.id} youtube-captions" in result.output
    transcript = stored(paths, episode)
    assert transcript.source == "youtube-captions"
    assert transcript.engine == "youtube-manual"
    assert [row[1:3] for row in attempts(paths)] == [
        ("rss", "failed"),
        ("web", "failed"),
        ("youtube", "ok"),
    ]
    assert attempts(paths)[1][3] == "paywall: this post is for paid subscribers"
    assert (paths.cache / "youtube" / "volts.json").exists()
    assert to_paragraphs(transcript)[0].block == "t000000"
