"""Tests for paragraphs, stable titles and citations, which must stay mutually consistent."""

from datetime import UTC, date, datetime

from kb.citations import cite, short_timestamp
from kb.models import Segment, Transcript
from kb.paragraphs import find_block, to_paragraphs
from kb.titles import TitleRegistry, episode_title, transcript_title


def make_transcript(segments: list[Segment]) -> Transcript:
    return Transcript(
        episode_id="show-2024-01-01-x",
        source="asr-parakeet",
        fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
        segments=segments,
    )


def timed(start: float, text: str, speaker: str | None = None) -> Segment:
    return Segment(start=start, end=start + 5, text=text, speaker=speaker)


def test_paragraph_breaks_at_a_sentence_end_after_the_target_length():
    segments = [
        timed(0, "First sentence."),
        timed(30, "Second."),
        timed(61, "Third."),
        timed(70, "End."),
    ]
    paragraphs = to_paragraphs(make_transcript(segments))
    assert [paragraph.block for paragraph in paragraphs] == ["t000000", "t000101"]
    assert paragraphs[0].text == "First sentence. Second."


def test_paragraph_does_not_break_mid_sentence():
    paragraphs = to_paragraphs(
        make_transcript([timed(0, "An unfinished thought and"), timed(90, "its ending.")])
    )
    assert len(paragraphs) == 1


def test_unpunctuated_captions_break_at_twice_the_target_length():
    # YouTube's automatic captions have no sentence ends at all, and an hour must not be one block.
    captions = [timed(second, "some words with no punctuation") for second in range(0, 600, 5)]
    paragraphs = to_paragraphs(make_transcript(captions))
    assert [paragraph.block for paragraph in paragraphs] == [
        "t000000",
        "t000200",
        "t000400",
        "t000600",
        "t000800",
    ]


def test_unpunctuated_untimed_text_breaks_at_twice_the_target_length():
    lines = [Segment(text=" ".join(["word"] * 100)) for _ in range(12)]
    paragraphs = to_paragraphs(make_transcript(lines))
    assert [len(paragraph.text.split()) for paragraph in paragraphs] == [500, 500, 200]


def test_speaker_change_always_breaks():
    paragraphs = to_paragraphs(
        make_transcript([timed(0, "Hello", "Ann"), timed(1, "Hi there", "Bob")])
    )
    assert [paragraph.speaker for paragraph in paragraphs] == ["Ann", "Bob"]


def test_block_ids_stay_unique_within_one_second():
    paragraphs = to_paragraphs(
        make_transcript(
            [timed(5.1, "Yes.", "Ann"), timed(5.4, "No.", "Bob"), timed(5.8, "Maybe.", "Ann")]
        )
    )
    blocks = [paragraph.block for paragraph in paragraphs]
    assert blocks == ["t000005", "t000006", "t000007"]


def test_untimed_transcripts_use_paragraph_ids():
    paragraphs = to_paragraphs(
        make_transcript([Segment(text="One.", speaker="Ann"), Segment(text="Two.", speaker="Bob")])
    )
    assert [paragraph.block for paragraph in paragraphs] == ["p0001", "p0002"]
    assert paragraphs[0].start is None


def monologue(sentences: int) -> str:
    return " ".join(f"Sentence {index} has eight plain words in it." for index in range(sentences))


def test_long_untimed_turn_breaks_at_sentence_ends_near_the_target_length():
    # Publishers can write a whole turn on one line, which is minutes of speech to cite.
    turn = monologue(100)
    paragraphs = to_paragraphs(make_transcript([Segment(text=turn, speaker="Ann")]))
    assert [paragraph.block for paragraph in paragraphs] == ["p0001", "p0002", "p0003", "p0004"]
    assert {paragraph.speaker for paragraph in paragraphs} == {"Ann"}
    assert all(paragraph.text.endswith(".") for paragraph in paragraphs)
    assert " ".join(paragraph.text for paragraph in paragraphs) == turn


def test_short_untimed_turn_stays_whole():
    paragraphs = to_paragraphs(make_transcript([Segment(text=monologue(20), speaker="Ann")]))
    assert len(paragraphs) == 1


def test_long_timed_segment_stays_whole_because_its_sentences_have_no_times():
    paragraphs = to_paragraphs(make_transcript([timed(0, monologue(100))]))
    assert len(paragraphs) == 1


def test_blank_segments_are_dropped():
    assert to_paragraphs(make_transcript([timed(0, "   ")])) == []


def test_find_block_returns_the_paragraph_containing_a_timestamp():
    paragraphs = to_paragraphs(
        make_transcript([timed(0, "A.", "Ann"), timed(100, "B.", "Bob"), timed(200, "C.", "Ann")])
    )
    assert find_block(paragraphs, "00:02:30") == "t000140"
    assert find_block(paragraphs, "00:00:00") == "t000000"


def test_find_block_handles_paragraph_ids_and_unusable_input():
    untimed = to_paragraphs(make_transcript([Segment(text="One.")]))
    assert find_block(untimed, "p0001") == "p0001"
    assert find_block(untimed, "p0009") is None
    assert find_block(untimed, "00:01:00") is None
    assert find_block([], "00:01:00") is None


def test_title_registry_is_stable_after_reload(tmp_path):
    path = tmp_path / "titles.json"
    registry = TitleRegistry(path)
    assert registry.assign("ep-1", "Volts 2024 Title") == "Volts 2024 Title"
    registry.save()
    assert TitleRegistry(path).assign("ep-1", "A Different Title") == "Volts 2024 Title"


def test_title_collisions_get_a_counter_and_ignore_case(tmp_path):
    registry = TitleRegistry(tmp_path / "titles.json")
    registry.assign("a", "Same Title")
    assert registry.assign("b", "same title") == "same title 2"


def test_reserved_titles_are_not_reused(tmp_path):
    registry = TitleRegistry(tmp_path / "titles.json")
    registry.reserve("Capacity Market")
    assert registry.assign("paper", "Capacity Market") == "Capacity Market 2"


def test_episode_titles_leave_room_for_the_transcript_suffix():
    title = episode_title("Volts", date(2024, 5, 22), "x " * 200)
    assert title.startswith("Volts 2024-05-22")
    assert len(transcript_title(title)) <= 120


def test_citation_format_matches_the_architecture():
    assert cite("Volts 2024", "t001234", "Volts") == "[[Volts 2024#^t001234|Volts 12:34]]"
    assert short_timestamp("t010203") == "1:02:03"
    assert short_timestamp("p0012") == "¶12"
