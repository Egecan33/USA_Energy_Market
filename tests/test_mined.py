"""Tests for the anti-hallucination gate over mined extractions, and the `kb mined` commands."""

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path

import pytest
from typer.testing import CliRunner

from kb.citations import cite
from kb.commands import mined as mined_command
from kb.config import get_paths
from kb.io import write_jsonl, write_model
from kb.mined import TranscriptView, validate_document, validate_episode
from kb.models import Segment, Transcript
from kb.paragraphs import paragraph_runs, to_paragraphs
from kb.selection import SelectionRow

FIXTURES = Path(__file__).parent / "fixtures" / "mining"
SCHEMAS = Path(__file__).parents[1] / "schemas"

TIMED = "gridtalk-2024-05-22-capacity-markets"
UNTIMED = "gridtalk-2023-03-10-interconnection-queues"
PAPER = "doe2021scarcity"
REPORT = "examplelab-2025-queue-review"

INVENTED = "The regulator quietly cancelled the whole capacity auction after a long secret hearing"
AT_FIELDS = [
    "sections",
    "claims",
    "numbers",
    "mental_models",
    "predictions",
    "disagreements",
    "references",
]


@pytest.fixture
def kb_root(tmp_path, monkeypatch) -> Path:
    root = tmp_path / "kb"
    shutil.copytree(FIXTURES, root)
    shutil.copytree(SCHEMAS, root / "schemas")
    monkeypatch.setenv("KB_ROOT", str(root))
    return root


def edit(path: Path, change) -> Path:
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def episode_errors(change=lambda data: None, episode_id: str = TIMED) -> list[str]:
    paths = get_paths()
    path = edit(paths.mined_episodes / f"{episode_id}.json", change)
    return validate_episode(path, paths)


def document_errors(change=lambda data: None, doc_id: str = PAPER) -> list[str]:
    paths = get_paths()
    path = edit(paths.mined_papers / f"{doc_id}.json", change)
    return validate_document(path, paths)


def set_item(field: str, index: int = 0, **values):
    def change(data):
        data[field][index].update(values)

    return change


def set_claim(index: int = 0, **values):
    return set_item("claims", index, **values)


def make_transcript(segments: list[Segment], episode_id: str = TIMED) -> Transcript:
    return Transcript(
        episode_id=episode_id,
        source="asr-parakeet",
        fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
        segments=segments,
    )


def replace_transcript(segments: list[Segment], episode_id: str = TIMED) -> None:
    path = get_paths().transcripts / "gridtalk" / f"{episode_id}.json"
    write_model(path, make_transcript(segments, episode_id))


def only_claim(**values):
    """Reduce an extraction to one claim, for tests that swap in a transcript of their own."""

    def change(data):
        data.update(sections=[], numbers=[], mental_models=[], predictions=[])
        data.update(disagreements=[], references=[])
        data["claims"] = [{**data["claims"][0], **values}]

    return change


def run(*args: str):
    return CliRunner().invoke(mined_command.app, list(args))


def output_lines(result) -> list[str]:
    return result.output.splitlines()


# The fixture extractions are the reference for what a valid extraction looks like.


@pytest.mark.parametrize("episode_id", [TIMED, UNTIMED])
def test_valid_episode_extraction_passes(kb_root, episode_id):
    assert episode_errors(episode_id=episode_id) == []


@pytest.mark.parametrize("doc_id", [PAPER, REPORT])
def test_valid_document_extraction_passes(kb_root, doc_id):
    assert document_errors(doc_id=doc_id) == []


# Schema


def test_schema_error_names_the_field(kb_root):
    errors = episode_errors(set_claim(1, kind="rumor"))
    assert len(errors) == 1
    assert errors[0].startswith("claims[1].kind: ")


def test_missing_required_field_is_reported(kb_root):
    errors = episode_errors(lambda data: data.pop("one_liner"))
    assert any("one_liner" in error for error in errors)


def test_schema_error_stays_on_one_line(kb_root):
    errors = episode_errors(set_claim(0, quote="too\nshort"))
    assert all("\n" not in error for error in errors)


def test_document_schema_resolves_the_shared_pillar_definition(kb_root):
    errors = document_errors(lambda data: data.update(pillars=["not-a-pillar"]))
    assert len(errors) == 1
    assert errors[0].startswith("pillars[0]: ")


def test_unreadable_json_is_an_error_not_a_crash(kb_root):
    paths = get_paths()
    path = paths.mined_episodes / f"{TIMED}.json"
    path.write_text('{"episode_id": ', encoding="utf-8")
    errors = validate_episode(path, paths)
    assert len(errors) == 1
    assert "JSON" in errors[0]


def test_non_object_json_fails_the_schema_without_crashing(kb_root):
    paths = get_paths()
    path = paths.mined_papers / f"{PAPER}.json"
    path.write_text("[1, 2]", encoding="utf-8")
    assert validate_document(path, paths) != []


# Identity


def test_mismatched_episode_id_is_reported(kb_root):
    paths = get_paths()
    source = paths.mined_episodes / f"{TIMED}.json"
    renamed = source.rename(paths.mined_episodes / "gridtalk-2024-05-22-other.json")
    errors = validate_episode(renamed, paths)
    assert len(errors) == 1
    assert TIMED in errors[0]
    assert "gridtalk-2024-05-22-other" in errors[0]


def test_uncatalogued_episode_is_reported(kb_root):
    paths = get_paths()
    source = paths.mined_episodes / f"{TIMED}.json"
    ghost = source.rename(paths.mined_episodes / "gridtalk-1999-01-01-ghost.json")
    edit(ghost, lambda data: data.update(episode_id="gridtalk-1999-01-01-ghost"))
    errors = validate_episode(ghost, paths)
    assert len(errors) == 1
    assert "not in the catalog" in errors[0]


def test_episode_without_a_transcript_is_reported(kb_root):
    paths = get_paths()
    (paths.transcripts / "gridtalk" / f"{TIMED}.json").unlink()
    errors = validate_episode(paths.mined_episodes / f"{TIMED}.json", paths)
    assert len(errors) == 1
    assert "no transcript" in errors[0]


def test_corrupt_transcript_is_an_error_not_a_crash(kb_root):
    paths = get_paths()
    (paths.transcripts / "gridtalk" / f"{TIMED}.json").write_text("{", encoding="utf-8")
    errors = validate_episode(paths.mined_episodes / f"{TIMED}.json", paths)
    assert len(errors) == 1
    assert "transcript" in errors[0]


def test_empty_transcript_is_reported(kb_root):
    replace_transcript([])
    errors = episode_errors()
    assert len(errors) == 1
    assert "no text" in errors[0]


# Quotes


def test_hallucinated_claim_quote_names_the_claim_and_the_quote(kb_root):
    errors = episode_errors(set_claim(1, quote=INVENTED))
    assert len(errors) == 1
    assert errors[0].startswith("claims[1]: quote not in transcript")
    assert INVENTED[:60] in errors[0]
    assert INVENTED[:61] not in errors[0]


def test_hallucinated_prediction_quote_is_reported(kb_root):
    errors = episode_errors(set_item("predictions", quote=INVENTED))
    assert len(errors) == 1
    assert errors[0].startswith("predictions[0]: quote not in transcript")


def test_quote_preview_stays_on_one_line(kb_root):
    errors = episode_errors(set_claim(0, quote="An invented\nquote spanning\nthree lines of text"))
    assert len(errors) == 1
    assert "\n" not in errors[0]


def test_exact_quote_ignores_case_and_punctuation(kb_root):
    quote = "the pjm capacity auction, cleared at 270 dollars -- per megawatt day this year!"
    assert episode_errors(set_claim(0, quote=quote)) == []


def test_small_asr_difference_passes(kb_root):
    # The transcript says "Mizo", and the agent corrected the mishearing.
    quote = "MISO has a different design with a sloped demand curve now"
    assert episode_errors(set_claim(2, quote=quote)) == []


def test_quote_may_run_across_two_paragraphs(kb_root):
    quote = "that increase in the end? Retail customers pay for it"
    assert episode_errors(set_claim(1, quote=quote)) == []


def test_changed_number_fails_despite_a_high_fuzzy_score(kb_root):
    quote = "The PJM capacity auction cleared at 370 dollars per megawatt day this year"
    errors = episode_errors(set_claim(0, quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


def test_reformatted_number_still_passes(kb_root):
    replace_transcript(
        [Segment(start=0, end=9, text="The queue now holds 2600 gigawatts of projects overall.")]
    )
    quote = "The queue now holds 2,600 gigawatts of projects overall"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


def test_reformatting_several_numbers_passes_in_a_short_transcript(kb_root):
    # Each thousands separator makes the quote longer than the text it was copied from.
    replace_transcript([Segment(start=0, end=9, text="We added 2600 and 3400 megawatts.")])
    quote = "We added 2,600 and 3,400 megawatts"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


def test_dropped_digit_fails_despite_a_high_fuzzy_score(kb_root):
    quote = "The PJM capacity auction cleared at 27 dollars per megawatt day this year"
    errors = episode_errors(set_claim(0, quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


def test_added_number_fails_despite_a_high_fuzzy_score(kb_root):
    quote = "The PJM capacity auction cleared at 270 dollars per megawatt day this year, 2024"
    errors = episode_errors(set_claim(0, quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


def test_number_at_the_edge_of_a_close_match_is_compared_whole(kb_root):
    # The alignment is as long as the quote, so the dropped letter costs it the last digit.
    replace_transcript([Segment(start=0, end=9, text="We will need about 2600 megawatts.")])
    assert episode_errors(only_claim(at="00:00:00", quote="We wil need about 2600")) == []


@pytest.mark.parametrize(
    ("quote", "valid"),
    [
        ("The PJN capasity auktion clearet at 270 dollars per megawatt dax this year", True),
        ("The PJN capasity auktion clearet at 270 dollarz per megawatt dax this year", False),
        ("The PJM capacity market settled near 270 dollars per megawatt day last year", False),
    ],
)
def test_fuzzy_threshold_sits_at_92(kb_root, quote, valid):
    # These score 93.2, 91.9 and 81.1 against the real sentence.
    errors = episode_errors(set_claim(0, quote=quote))
    assert (errors == []) is valid
    if not valid:
        assert "not in transcript" in errors[0]


def test_number_elsewhere_in_the_window_does_not_excuse_a_changed_number(kb_root):
    replace_transcript(
        [
            Segment(start=0, end=9, text="The auction cleared at 270 dollars this year."),
            Segment(start=10, end=19, text="Next time it may reach 370 dollars or more."),
        ]
    )
    quote = "The auction cleared at 370 dollars this year"
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


@pytest.mark.parametrize(
    ("spoken", "quote"),
    [
        (
            "Wind capacity rose by 30 percent while solar capacity rose by 40 percent over the "
            "last year in the region.",
            "Wind capacity rose by 40 percent while solar capacity rose by 30 percent over the "
            "last year in the region",
        ),
        (
            "The price went from 50 dollars up to 100 dollars per megawatt day across the entire "
            "footprint this year.",
            "The price went from 100 dollars up to 50 dollars per megawatt day across the entire "
            "footprint this year",
        ),
    ],
)
def test_swapped_numbers_fail_despite_a_high_fuzzy_score(kb_root, spoken, quote):
    replace_transcript([Segment(start=0, end=9, text=spoken)])
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


def test_numbers_in_their_own_order_pass_a_close_match(kb_root):
    replace_transcript(
        [Segment(start=0, end=9, text="Wind capacity rose by 30 percent and solar rose by 40.")]
    )
    quote = "Wind capasity rose by 30 percent and solar rose by 40"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


def test_number_left_out_of_a_quote_fails_despite_a_high_fuzzy_score(kb_root):
    quote = "The PJM capacity auction cleared at dollars per megawatt day this year"
    errors = episode_errors(set_claim(0, quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


def test_changed_letter_in_a_numbered_name_fails(kb_root):
    replace_transcript(
        [Segment(start=0, end=9, text="The credit under section 45Y phases out for late projects.")]
    )
    quote = "The credit under section 45Q phases out for late projects"
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("Last year the plant earned money in", "2024 dollars and more."),
        ("In 2024", "the plant earned money in dollars and more."),
    ],
)
def test_number_beside_a_close_match_does_not_count_against_it(kb_root, before, after):
    # The quote runs one letter long, so its alignment takes in the space next to the number.
    replace_transcript([Segment(start=0, end=9, text=f"{before} {after}")])
    quote = "the plantt earned money in"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


@pytest.mark.parametrize(
    ("spoken", "quote"),
    [
        (
            "We expect the reserve margin to reach 110 percent of load by the end of the decade.",
            "10 percent of load by the end of the decade",
        ),
        (
            "Developers added 2,600 megawatts of storage in Texas last year.",
            "600 megawatts of storage in Texas last year",
        ),
        (
            "The project will cost 2.5 billion dollars according to the utility.",
            "5 billion dollars according to the utility",
        ),
        (
            "About 2/3 of the load comes from gas plants in the region.",
            "3 of the load comes from gas plants in the region",
        ),
        (
            "Prices ranged 50-60 dollars per megawatt day in the region.",
            "60 dollars per megawatt day in the region",
        ),
        (
            "It is impossible to build new transmission lines in this decade under current rules.",
            "possible to build new transmission lines in this decade",
        ),
        (
            "Most plants are unprofitable at these capacity prices in the eastern markets.",
            "profitable at these capacity prices in the eastern markets",
        ),
        (
            "Most plants are profitable at these capacity prices in the eastern markets.",
            "unprofitable at these capacity prices in the eastern markets",
        ),
        (
            "The auction cleared at 269 dollars per megawatt day in the rest of the RTO.",
            "the auction cleared at 2",
        ),
        (
            "We think that the utility can't recover the cost of the new plant.",
            "we think that the utility can",
        ),
    ],
)
def test_quote_cut_inside_a_word_or_number_fails(kb_root, spoken, quote):
    replace_transcript([Segment(start=0, end=9, text=spoken)])
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


@pytest.mark.parametrize(
    ("spoken", "quote"),
    [
        (
            "Most plants are unprofitable at these capacity prices in the eastern markets.",
            "Most plants are profitable at these capacity prices in the eastern markets",
        ),
        (
            "It is impossible to build new transmission lines in this decade.",
            "It is possible to build new transmission lines in this decade",
        ),
        (
            "We think that the utility can't recover the cost of the new plant in this case.",
            "We think that the utility can recover the cost of the new plant in this case",
        ),
        ("Plants are profitable here.", "Plants are unprofitable here"),
    ],
)
def test_word_clipped_inside_a_quote_fails_despite_a_high_fuzzy_score(kb_root, spoken, quote):
    replace_transcript([Segment(start=0, end=9, text=spoken)])
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


@pytest.mark.parametrize(
    ("spoken", "quote"),
    [
        (
            "The megawatt order activity is still more than it was in the last decade.",
            "The megawatt order activity is still less than it was in the last decade",
        ),
        (
            "The technology leap for doing that is significantly lower than a new gas turbine.",
            "The technology leap for doing that is significantly higher than a new gas turbine",
        ),
        (
            "Those will be the first things that will stop being acquired by the data centers.",
            "Those will be the first things that will start being acquired by the data centers",
        ),
        (
            "It is very, very difficult to design a gas turbine from the ground up, having never "
            "done it before, and then be successful at it.",
            "It is very, very easy to design a gas turbine from the ground up, having never "
            "done it before, and then be successful at it",
        ),
        (
            "Siemens Energy is sold out of turbines for the next five years on some product lines.",
            "Hitachi Energy is sold out of turbines for the next five years on some product lines",
        ),
        (
            "There are sites that have between five and eight hundred small recips per site plan.",
            "There are sites that have between five and nine hundred small recips per site plan",
        ),
    ],
)
def test_swapped_word_fails_despite_a_high_fuzzy_score(kb_root, spoken, quote):
    replace_transcript([Segment(start=0, end=9, text=spoken)])
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


@pytest.mark.parametrize(
    ("spoken", "quote"),
    [
        (
            "We are not building any new transmission lines in this region over the decade.",
            "We are now building any new transmission lines in this region over the decade",
        ),
        (
            "We are now building new transmission lines in this region over the decade.",
            "We are not building new transmission lines in this region over the decade",
        ),
        (
            "The plan will never clear the commission under the rules in place in the region.",
            "The plan will ever clear the commission under the rules in place in the region",
        ),
        (
            "The capacity auction cost customers about three million dollars in the last year.",
            "The capacity auction cost customers about three billion dollars in the last year",
        ),
    ],
)
def test_one_letter_that_changes_the_claim_fails(kb_root, spoken, quote):
    replace_transcript([Segment(start=0, end=9, text=spoken)])
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


@pytest.mark.parametrize(
    ("spoken", "quote"),
    [
        (
            "The gas turbine market will start to diminish after the end of this decade.",
            "The gas turbine market will not start to diminish after the end of this decade",
        ),
        (
            "The gas turbine market will not start to diminish after the end of this decade.",
            "The gas turbine market will start to diminish after the end of this decade",
        ),
        (
            "Prices will fall across the whole of the eastern interconnection by the next winter, "
            "and then they will stay low for a few years.",
            "Prices will surely fall across the whole of the eastern interconnection by the next "
            "winter, and then they will stay low for a few years",
        ),
        (
            "Prices will probably fall across the whole of the eastern interconnection by the "
            "next winter, and then they will stay low for a few years.",
            "Prices will fall across the whole of the eastern interconnection by the next "
            "winter, and then they will stay low for a few years",
        ),
    ],
)
def test_added_or_dropped_word_fails_despite_a_high_fuzzy_score(kb_root, spoken, quote):
    replace_transcript([Segment(start=0, end=9, text=spoken)])
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "not in transcript" in errors[0]


@pytest.mark.parametrize("after", ["real dollars", "2024 dollars"])
def test_word_past_the_end_of_a_close_match_does_not_count_against_it(kb_root, after):
    # Two extra letters run the alignment into the next word, which is not part of the quote.
    replace_transcript(
        [Segment(start=0, end=9, text=f"Last year the plant earned money in {after}.")]
    )
    quote = "the plantt earnedd money in"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


def test_one_letter_of_difference_at_the_end_of_a_quote_passes(kb_root):
    replace_transcript([Segment(start=0, end=9, text="Prices rose in the eastern markets.")])
    quote = "Prices rose in the eastern market"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


@pytest.mark.parametrize(
    ("spoken", "quote"),
    [
        ("The project will cost 2.5 billion dollars.", "will cost 2.5 billion dollars"),
        ("Developers added 2,600 megawatts of storage.", "added 2,600 megawatts of storage"),
        ("Regulators call it the 'missing money' problem today.", "missing money problem today"),
        ("That fee goes to the generators' owners every year.", "fee goes to the generators"),
        ("That is the end of the story, folks.", "the end of the story"),
    ],
)
def test_quote_on_word_edges_passes(kb_root, spoken, quote):
    replace_transcript([Segment(start=0, end=9, text=spoken)])
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


def test_segment_with_no_words_does_not_split_a_quote(kb_root):
    replace_transcript(
        [
            Segment(start=0, end=4, text="The queue keeps growing"),
            Segment(start=4, end=5, text="--"),
            Segment(start=5, end=9, text="because studies run one at a time."),
        ]
    )
    quote = "The queue keeps growing because studies run"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


def test_block_after_a_segment_with_no_words_is_located_exactly(kb_root):
    replace_transcript(
        [
            Segment(start=0, end=9, text="Some opening words about the grid."),
            Segment(start=300, end=301, text="--"),
            Segment(start=600, end=609, text="because studies run one at a time."),
        ]
    )
    quote = "because studies run one at a time"
    errors = episode_errors(only_claim(at="00:00:00", quote=quote))
    assert len(errors) == 1
    assert "set at to 00:10:00" in errors[0]


def test_quote_longer_than_the_nearby_text_cannot_pass_on_that_text_alone(kb_root):
    # partial_ratio scores the shorter string against the longer one, so a short transcript
    # would otherwise match any invented quote that merely contains it at 100.
    replace_transcript([Segment(start=0, end=5, text="Prices went up.")])
    quote = "Prices went up because the regulators secretly demanded it"
    errors = episode_errors(set_claim(0, at="00:00:00", quote=quote))
    assert any(error.startswith("claims[0]: quote not in transcript") for error in errors)


@pytest.mark.parametrize("quote", ["...............", "-- -- -- -- -- -- --", "?!?!?!?!?!?!?!a"])
def test_quote_with_almost_no_words_cannot_pass(kb_root, quote):
    # Normalizing leaves little or nothing, and an empty string is a substring of anything.
    errors = episode_errors(set_claim(0, quote=quote))
    assert len(errors) == 1
    assert errors[0].startswith("claims[0]: ")


# Location


def test_quote_at_the_wrong_timestamp_names_the_correct_block(kb_root):
    quote = "Cluster studies should shorten the interconnection queue within three years"
    errors = episode_errors(set_claim(0, quote=quote))
    assert len(errors) == 1
    assert errors[0].startswith("claims[0]: ")
    assert "t001535" in errors[0]
    assert "set at to 00:15:35" in errors[0]


def test_mistimed_quote_with_asr_differences_still_names_the_block(kb_root):
    quote = "MISO has a different design with a sloped demand curve now"
    errors = episode_errors(set_claim(0, quote=quote))
    assert len(errors) == 1
    assert "t000640" in errors[0]


def test_quote_within_120_seconds_of_at_passes(kb_root):
    # The quoted segment ends at 72.5 seconds, 119.5 seconds before this `at`.
    assert episode_errors(set_claim(0, at="00:03:12")) == []


def test_quote_just_past_120_seconds_of_at_fails(kb_root):
    errors = episode_errors(set_claim(0, at="00:03:13"))
    assert len(errors) == 1
    assert "t000102" in errors[0]


def test_location_is_judged_by_segment_when_a_paragraph_runs_long(kb_root):
    # The second paragraph starts within reach of this `at`, but the quote sits too far into it.
    replace_transcript(
        [
            Segment(start=0, end=9, speaker="A", text="An opening about the grid."),
            Segment(start=60, end=69, speaker="B", text="then a stretch about prices and"),
            Segment(start=170, end=179, speaker="B", text="finally a passage about capacity"),
        ]
    )
    quote = "finally a passage about capacity"
    errors = episode_errors(set_claim(0, at="00:00:00", quote=quote))
    located = [error for error in errors if error.startswith("claims[0]: ")]
    assert len(located) == 1
    assert "t000100" in located[0]
    assert "set at to 00:02:50" in located[0]


def test_nearby_occurrence_wins_when_a_phrase_repeats(kb_root):
    repeated = "Reliability is what we are buying here."
    replace_transcript(
        [
            Segment(start=0, end=9, speaker="A", text=repeated),
            Segment(start=600, end=609, speaker="B", text="Hello."),
            Segment(start=900, end=909, speaker="A", text=repeated),
        ]
    )
    quote = "Reliability is what we are buying here"
    errors = episode_errors(set_claim(0, at="00:15:00", quote=quote))
    assert not any(error.startswith("claims[0]: ") for error in errors)


def test_misplaced_quote_names_the_nearest_occurrence(kb_root):
    repeated = "Reliability is what we are buying here."
    replace_transcript(
        [
            Segment(start=0, end=9, speaker="A", text=repeated),
            Segment(start=600, end=609, speaker="B", text="Hello."),
            Segment(start=900, end=909, speaker="A", text=repeated),
        ]
    )
    quote = "Reliability is what we are buying here"
    errors = episode_errors(only_claim(at="00:10:00", quote=quote))
    assert len(errors) == 1
    assert "t001500" in errors[0]


def test_approximate_quote_nearby_wins_over_an_exact_one_far_away(kb_root):
    replace_transcript(
        [
            Segment(start=0, end=9, speaker="A", text="Mizo has a sloped demand curve today."),
            Segment(start=900, end=909, speaker="B", text="MISO has a sloped demand curve today."),
        ]
    )
    quote = "MISO has a sloped demand curve today"
    assert episode_errors(only_claim(at="00:00:00", quote=quote)) == []


def test_quote_straddling_the_edge_of_the_window_is_near(kb_root):
    # Only the end of the quote, at 209 seconds, is within 120 seconds of this `at`.
    replace_transcript(
        [
            Segment(start=0, end=9, text="Opening words about the grid."),
            Segment(start=125, end=134, text="Mizo has a different design"),
            Segment(start=200, end=209, text="with a sloped demand curve now."),
            Segment(start=900, end=909, text="Closing words about the grid."),
        ]
    )
    quote = "MISO has a different design with a sloped demand curve now"
    assert episode_errors(only_claim(at="00:05:29", quote=quote)) == []


def test_fix_for_a_bumped_block_resolves_back_to_that_block(kb_root):
    # Three paragraphs start within one second, so the later block IDs step forward.
    replace_transcript(
        [
            Segment(start=5.1, end=5.2, speaker="A", text="Yes indeed it is."),
            Segment(start=5.4, end=5.5, speaker="B", text="No it is really not."),
            Segment(start=5.8, end=5.9, speaker="A", text="Maybe we shall see soon."),
            Segment(start=900, end=905, speaker="B", text="Closing words for everyone."),
        ]
    )
    errors = episode_errors(only_claim(at="00:15:00", quote="Maybe we shall see soon"))
    assert len(errors) == 1
    assert "t000007" in errors[0]
    assert "set at to 00:00:07" in errors[0]


def test_applying_the_suggested_fix_clears_the_error(kb_root):
    quote = "Cluster studies should shorten the interconnection queue within three years"
    errors = episode_errors(set_claim(0, quote=quote))
    fixed = errors[0].rsplit("set at to ", 1)[1]
    assert episode_errors(set_claim(0, at=fixed)) == []


def test_untimed_quote_within_three_paragraphs_passes(kb_root):
    assert episode_errors(set_claim(0, at="p0001"), UNTIMED) == []


def test_untimed_quote_beyond_three_paragraphs_names_the_correct_block(kb_root):
    quote = "Expect the backlog to shrink noticeably within five years"
    assert episode_errors(set_claim(0, at="p0005", quote=quote), UNTIMED) == []
    errors = episode_errors(set_claim(0, at="p0004", quote=quote), UNTIMED)
    assert len(errors) == 1
    assert "p0008" in errors[0]
    assert "set at to p0008" in errors[0]


# `at` values


@pytest.mark.parametrize("field", AT_FIELDS)
def test_time_past_the_end_fails_in_every_section(kb_root, field):
    errors = episode_errors(set_item(field, at="00:20:11"))
    assert any(
        error.startswith(f"{field}[0]: ") and "past the transcript end 00:20:10" in error
        for error in errors
    )


def test_time_at_the_very_end_is_within_the_transcript(kb_root):
    assert episode_errors(set_item("references", at="00:20:10")) == []


def test_time_before_the_first_word_is_within_the_transcript(kb_root):
    assert episode_errors(set_item("sections", at="00:00:00")) == []


def test_segment_end_before_its_start_does_not_misplace_a_true_quote(kb_root):
    # Every parser passes along a malformed cue such as 00:05:00 --> 00:00:00.
    replace_transcript(
        [
            Segment(start=1, end=9, speaker="A", text="Welcome back to the show everybody."),
            Segment(start=300, end=0, speaker="B", text="Capacity prices jumped sharply here."),
            Segment(start=310, end=320, speaker="A", text="Why did that happen and who pays?"),
        ]
    )
    quote = "Capacity prices jumped sharply here"
    assert episode_errors(only_claim(at="00:05:00", quote=quote)) == []


def zero_end_transcript() -> None:
    # Some generators of Podcasting 2.0 JSON never fill in endTime.
    replace_transcript(
        [
            Segment(start=1, end=0, speaker="A", text="Welcome back to the show everybody."),
            Segment(start=300, end=0, speaker="B", text="Capacity prices jumped sharply here."),
            Segment(start=900, end=0, speaker="A", text="Why did that happen and who pays?"),
        ]
    )


def test_segments_with_a_zero_end_do_not_put_every_time_past_the_end(kb_root):
    zero_end_transcript()
    quote = "Capacity prices jumped sharply here"
    assert episode_errors(only_claim(at="00:05:00", quote=quote)) == []


def test_transcript_end_falls_back_to_the_last_start(kb_root):
    zero_end_transcript()
    errors = episode_errors(set_item("references", at="00:15:01"))
    assert any("past the transcript end 00:15:00" in error for error in errors)


def test_paragraph_id_on_a_timed_transcript_fails(kb_root):
    errors = episode_errors(set_item("sections", at="p0001"))
    assert len(errors) == 1
    assert errors[0].startswith("sections[0]: ")
    assert "HH:MM:SS" in errors[0]


def test_timestamp_on_an_untimed_transcript_fails(kb_root):
    errors = episode_errors(set_item("sections", at="00:01:00"), UNTIMED)
    assert len(errors) == 1
    assert "paragraph ID" in errors[0]


def test_unknown_paragraph_id_fails(kb_root):
    errors = episode_errors(set_item("sections", at="p0099"), UNTIMED)
    assert len(errors) == 1
    assert "p0009" in errors[0]


def test_unresolved_at_still_reports_where_the_quote_really_is(kb_root):
    errors = episode_errors(set_claim(0, at="05:00:00"))
    assert any("past the transcript end" in error for error in errors)
    assert any("set at to 00:01:02" in error for error in errors)


def test_at_copied_from_a_block_resolves_to_that_block():
    view = TranscriptView(
        make_transcript(
            [
                Segment(start=0.4, end=9, speaker="A", text="First."),
                Segment(start=62.5, end=70, speaker="B", text="Second."),
            ]
        )
    )
    # find_block alone returns t000000 here, because 62.0 falls before a start of 62.5.
    assert view.block_for("00:01:02") == "t000102"
    assert view.block_for("00:01:10") == "t000102"


def test_at_copied_from_a_block_bumped_within_one_second_resolves_to_that_block():
    view = TranscriptView(
        make_transcript(
            [
                Segment(start=5.1, end=5.2, speaker="A", text="Yes."),
                Segment(start=5.4, end=5.5, speaker="B", text="No."),
                Segment(start=5.8, end=5.9, speaker="A", text="Maybe."),
            ]
        )
    )
    assert view.block_for("00:00:06") == "t000006"


def one_second_cues(source="publisher-rss", count=60):
    """Columbia's VTT shape: every paragraph squeezed into its own one-second cue."""
    segments = [Segment(start=i, end=i + 1, text=f"Paragraph {i}.") for i in range(count)]
    return make_transcript(segments).model_copy(update={"source": source})


def test_one_second_publisher_cues_on_a_long_episode_are_placeholder_timing():
    assert TranscriptView(one_second_cues(), duration_sec=2600).placeholder_timing


@pytest.mark.parametrize(
    ("transcript", "duration_sec"),
    [
        (one_second_cues(source="asr-parakeet"), 2600),
        (one_second_cues(), None),
        (one_second_cues(), 300),
        (one_second_cues(count=700), 2600),
    ],
    ids=["asr-measures-its-own-audio", "unknown-length", "short-episode", "covers-the-episode"],
)
def test_timing_is_trusted_unless_a_publisher_timeline_covers_a_sliver(transcript, duration_sec):
    assert not TranscriptView(transcript, duration_sec=duration_sec).placeholder_timing


def test_untimed_text_is_never_placeholder_timing():
    untimed = make_transcript([Segment(text="No times here.")])
    assert not TranscriptView(untimed, duration_sec=2600).placeholder_timing


@pytest.mark.parametrize(
    ("block", "timed", "label"),
    [
        ("t000102", True, "Show 1:02"),
        ("t000102", False, "Show untimed"),
        ("p0012", False, "Show ¶12"),
    ],
)
def test_cite_labels_placeholder_times_as_untimed(block, timed, label):
    assert cite("Note", block, "Show", timed=timed) == f"[[Note#^{block}|{label}]]"


# Concepts


def test_unknown_concept_tells_the_agent_what_to_do(kb_root):
    errors = episode_errors(lambda data: data["concepts"].append("Flux Capacitor Tariff"))
    assert len(errors) == 1
    assert errors[0].startswith("concepts: ")
    assert "Flux Capacitor Tariff" in errors[0]
    assert "canonical name" in errors[0]
    assert "new_concepts" in errors[0]


def test_unknown_concept_on_a_claim_is_located(kb_root):
    errors = episode_errors(set_claim(2, concepts=["Flux Capacitor Tariff"]))
    assert len(errors) == 1
    assert errors[0].startswith("claims[2].concepts: ")


@pytest.mark.parametrize(
    "name", ["Capacity Market", "capacity market", "RPM", "PJM Interconnection", "PJM"]
)
def test_concept_by_name_alias_or_entity_passes(kb_root, name):
    assert episode_errors(lambda data: data.update(concepts=[name])) == []


@pytest.mark.parametrize("name", ["Capacity Shortfall Premium", "shortfall premium"])
def test_concept_proposed_in_new_concepts_passes(kb_root, name):
    assert episode_errors(lambda data: data.update(concepts=[name])) == []


def test_concept_check_is_skipped_when_the_taxonomy_is_missing(kb_root):
    (get_paths().registry / "taxonomy.yaml").unlink()
    assert episode_errors(lambda data: data.update(concepts=["Anything At All"])) == []


def test_concept_check_is_skipped_when_the_taxonomy_is_empty(kb_root):
    (get_paths().registry / "taxonomy.yaml").write_text("", encoding="utf-8")
    assert episode_errors(lambda data: data.update(concepts=["Anything At All"])) == []


# Summary length


def words(count: int) -> str:
    return " ".join(["word"] * count)


@pytest.mark.parametrize(("count", "valid"), [(119, False), (120, True), (420, True), (421, False)])
def test_summary_word_count_limits(kb_root, count, valid):
    errors = episode_errors(lambda data: data.update(summary=words(count)))
    assert (errors == []) is valid
    if not valid:
        assert errors[0].startswith(f"summary: {count} words")


# Documents


def test_document_quote_on_the_wrong_page_names_the_right_page(kb_root):
    errors = document_errors(set_item("findings", 0, page=4))
    assert len(errors) == 1
    assert errors[0].startswith("findings[0]: ")
    assert "page 2" in errors[0]
    assert "set page to 2" in errors[0]


@pytest.mark.parametrize("page", [1, 2, 3])
def test_document_page_within_one_passes(kb_root, page):
    assert document_errors(set_item("findings", 0, page=page)) == []


def test_document_hallucinated_quote_is_reported(kb_root):
    errors = document_errors(set_item("findings", 1, quote=INVENTED))
    assert len(errors) == 1
    assert errors[0].startswith("findings[1]: quote not in text")
    assert INVENTED[:60] in errors[0]


def test_document_quote_tolerates_small_differences(kb_root):
    quote = "Using a panel of auctions we find that entry respond strongly to scarcity rents"
    assert document_errors(set_item("findings", 0, quote=quote)) == []


def test_document_changed_number_fails(kb_root):
    quote = "Operating reserve demand curves raise average prices by about 21 percent"
    errors = document_errors(set_item("findings", 1, quote=quote))
    assert len(errors) == 1
    assert "not in text" in errors[0]


def test_document_page_past_the_end_names_the_right_page(kb_root):
    errors = document_errors(set_item("findings", 0, page=40))
    assert len(errors) == 1
    assert "set page to 2" in errors[0]


def test_fulltext_false_requires_a_null_quote(kb_root):
    errors = document_errors(
        set_item("findings", 0, quote="any quoted words at all"), doc_id=REPORT
    )
    assert len(errors) == 1
    assert errors[0].startswith("findings[0]: ")
    assert "null" in errors[0]


def test_fulltext_false_requires_a_null_page(kb_root):
    errors = document_errors(set_item("findings", 0, page=3), doc_id=REPORT)
    assert len(errors) == 1
    assert "null" in errors[0]


@pytest.mark.parametrize("field", ["quote", "page"])
def test_fulltext_true_cannot_drop_provenance(kb_root, field):
    # Otherwise an agent could clear a failed quote by setting it to null.
    errors = document_errors(set_item("findings", 0, **{field: None}))
    assert len(errors) == 1
    assert errors[0].startswith("findings[0]: ")
    assert "fulltext" in errors[0]


def test_fulltext_true_needs_the_text_file(kb_root):
    paths = get_paths()
    (paths.text_papers / f"{PAPER}.md").unlink()
    errors = document_errors()
    assert len(errors) == 1
    assert "fulltext" in errors[0]


def test_fulltext_true_needs_a_text_with_words(kb_root):
    (get_paths().text_papers / f"{PAPER}.md").write_text("<!-- page 1 -->\n", encoding="utf-8")
    errors = document_errors()
    assert len(errors) == 1
    assert "fulltext" in errors[0]


def test_fulltext_false_needs_no_text_file(kb_root):
    assert not (get_paths().text_papers / f"{REPORT}.md").exists()
    assert document_errors(doc_id=REPORT) == []


def from_the_abstract(data: dict) -> None:
    data["fulltext"] = False
    for finding in data["findings"]:
        finding.update(quote=None, page=None)


def test_fulltext_false_cannot_skip_the_quote_check_when_the_text_is_on_disk(kb_root):
    # Otherwise this one boolean lets an invented finding through for a paper we hold.
    errors = document_errors(from_the_abstract)
    assert len(errors) == 1
    assert PAPER in errors[0]
    assert "set fulltext to true" in errors[0]


def test_fulltext_false_passes_when_the_text_file_has_no_words(kb_root):
    (get_paths().text_papers / f"{REPORT}.md").write_text("<!-- page 1 -->\n", encoding="utf-8")
    assert document_errors(doc_id=REPORT) == []


def test_mismatched_document_id_is_reported(kb_root):
    errors = document_errors(lambda data: data.update(doc_id="someone2020else"))
    assert any("someone2020else" in error and PAPER in error for error in errors)


GHOST = "madeup2099ghost"


def ghost_document() -> Path:
    """Write a well-formed extraction of a document no registry or catalog has heard of."""
    paths = get_paths()
    data = json.loads((paths.mined_papers / f"{REPORT}.json").read_text(encoding="utf-8"))
    path = paths.mined_papers / f"{GHOST}.json"
    path.write_text(json.dumps({**data, "doc_id": GHOST}), encoding="utf-8")
    return path


def test_document_nobody_registered_is_reported(kb_root):
    errors = validate_document(ghost_document(), get_paths())
    assert len(errors) == 1
    assert GHOST in errors[0]
    assert "not in the registries or the catalog" in errors[0]


def test_document_known_only_to_the_paper_catalog_passes(kb_root):
    # Render makes a note from a catalog record alone, so the gate must accept one too.
    paths = get_paths()
    write_jsonl(paths.catalog_papers, [{"id": GHOST, "kind": "paper", "title": "Some Title"}])
    assert validate_document(ghost_document(), paths) == []


def test_corrupt_paper_catalog_is_an_error_not_a_crash(kb_root):
    paths = get_paths()
    paths.catalog_papers.write_text("{\n", encoding="utf-8")
    errors = validate_document(ghost_document(), paths)
    assert len(errors) == 1
    assert "not in the registries or the catalog" in errors[0]


def test_validate_fails_a_document_nobody_registered(kb_root):
    ghost_document()
    assert run("validate", GHOST).exit_code == 1


def test_document_concepts_are_checked(kb_root):
    errors = document_errors(set_item("findings", 0, concepts=["Flux Capacitor Tariff"]))
    assert len(errors) == 1
    assert errors[0].startswith("findings[0].concepts: ")


def test_document_summary_length_is_checked(kb_root):
    errors = document_errors(lambda data: data.update(summary=words(90)))
    assert len(errors) == 1
    assert errors[0].startswith("summary: 90 words")


def test_text_before_the_first_page_marker_counts_as_page_one(kb_root):
    paths = get_paths()
    path = paths.text_papers / f"{PAPER}.md"
    original = path.read_text(encoding="utf-8")
    path.write_text("Title page words about scarcity.\n\n" + original, encoding="utf-8")
    assert document_errors() == []


def test_quote_may_run_across_a_page_break(kb_root):
    quote = "scarcity rents. The response is larger where forward contracts"
    assert document_errors(set_item("findings", 0, quote=quote)) == []


def test_quote_with_almost_no_words_cannot_pass_in_a_document(kb_root):
    errors = document_errors(set_item("findings", 0, quote="..............."))
    assert len(errors) == 1
    assert errors[0].startswith("findings[0]: ")


def test_document_quote_cut_inside_a_number_fails(kb_root):
    (get_paths().text_papers / f"{PAPER}.md").write_text(
        "<!-- page 1 -->\nPrices rose by about 112 percent in the sample.\n", encoding="utf-8"
    )
    quote = "12 percent in the sample"
    errors = document_errors(set_item("findings", 0, page=1, quote=quote))
    assert any(error.startswith("findings[0]: quote not in text") for error in errors)


# Segment runs behind the paragraphs


def test_paragraph_runs_line_up_with_paragraphs():
    transcript = make_transcript(
        [
            Segment(start=0, end=5, speaker="A", text="First sentence."),
            Segment(start=30, end=35, speaker="A", text="Second sentence."),
            Segment(start=40, end=41, speaker="A", text="   "),
            Segment(start=70, end=75, speaker="A", text="Third sentence."),
            Segment(start=80, end=85, speaker="B", text="Fourth sentence."),
        ]
    )
    joined = [" ".join(segment.text for segment in run) for run in paragraph_runs(transcript)]
    assert joined == [paragraph.text for paragraph in to_paragraphs(transcript)]
    assert len(joined) == 3


# kb mined validate


def test_cli_group_is_named_for_discovery():
    assert mined_command.NAME == "mined"


def test_validate_passes_a_clean_extraction(kb_root):
    result = run("validate", TIMED)
    assert result.exit_code == 0
    assert output_lines(result) == ["checked 1, failed 0, errors 0"]


def test_validate_prints_one_line_per_error_then_a_summary(kb_root):
    episode_errors(set_claim(1, quote=INVENTED))
    episode_errors(lambda data: data["concepts"].append("Flux Capacitor Tariff"))
    result = run("validate", TIMED)
    assert result.exit_code == 1
    lines = output_lines(result)
    assert len(lines) == 3
    assert lines[0].startswith(f"{TIMED}: claims[1]: quote not in transcript")
    assert lines[1].startswith(f"{TIMED}: concepts: ")
    assert lines[2] == "checked 1, failed 1, errors 2"


def test_validate_takes_several_ids_of_either_kind(kb_root):
    document_errors(set_item("findings", 1, quote=INVENTED))
    result = run("validate", TIMED, PAPER)
    assert result.exit_code == 1
    assert output_lines(result)[-1] == "checked 2, failed 1, errors 1"


def test_validate_all_covers_every_extraction(kb_root):
    result = run("validate", "--all")
    assert result.exit_code == 0
    assert output_lines(result) == ["checked 4, failed 0, errors 0"]


def test_validate_all_reports_a_failure_in_each_kind(kb_root):
    episode_errors(set_claim(0, quote=INVENTED))
    document_errors(set_item("findings", 0, page=4))
    result = run("validate", "--all")
    assert result.exit_code == 1
    assert any(line.startswith(f"{TIMED}: ") for line in output_lines(result))
    assert any(line.startswith(f"{PAPER}: ") for line in output_lines(result))
    assert output_lines(result)[-1] == "checked 4, failed 2, errors 2"


def test_validate_all_survives_a_corrupt_extraction(kb_root):
    paths = get_paths()
    (paths.mined_episodes / f"{TIMED}.json").write_text("{", encoding="utf-8")
    (paths.mined_papers / f"{PAPER}.json").write_bytes(b"\xff\xfe not utf-8")
    result = run("validate", "--all")
    assert result.exit_code == 1
    assert output_lines(result)[-1] == "checked 4, failed 2, errors 2"


def test_validate_all_ignores_temp_files_from_a_killed_write(kb_root):
    paths = get_paths()
    (paths.mined_episodes / f".{TIMED}.json.abc123.tmp").write_text("{", encoding="utf-8")
    assert run("validate", "--all").exit_code == 0


def test_validate_unknown_id_fails(kb_root):
    result = run("validate", "nobody2020nothing")
    assert result.exit_code == 1
    assert output_lines(result)[0].startswith("nobody2020nothing: no extraction")
    assert output_lines(result)[-1] == "checked 1, failed 1, errors 1"


def test_validate_needs_ids_or_all(kb_root):
    assert run("validate").exit_code == 2


def test_validate_json_reports_errors_by_id(kb_root):
    episode_errors(set_claim(1, quote=INVENTED))
    result = run("validate", "--all", "--json")
    assert result.exit_code == 1
    report = json.loads(result.output)
    assert report["checked"] == 4
    assert report["failed"] == 1
    assert list(report["errors"]) == [TIMED]
    assert report["errors"][TIMED][0].startswith("claims[1]: quote not in transcript")


def test_validate_json_is_clean_on_success(kb_root):
    result = run("validate", TIMED, "--json")
    assert result.exit_code == 0
    assert json.loads(result.output) == {"checked": 1, "failed": 0, "errors": {}}


# kb mined todo


GAS = "gridtalk-2024-08-15-gas-basis"
STORAGE = "gridtalk-2024-07-01-storage-economics"
PENDING_PAPER = "smith2020pending"


def test_todo_lists_episodes_by_rank_then_documents(kb_root):
    result = run("todo")
    assert result.exit_code == 0
    assert output_lines(result) == [
        f"episode {GAS}",
        f"episode {STORAGE}",
        f"doc {PENDING_PAPER}",
        "3 of 3 to mine",
    ]


def test_todo_puts_a_free_preview_after_full_episodes(kb_root):
    catalog = get_paths().catalog_episodes / "gridtalk.jsonl"
    rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
    preview = {"description": "This is a free preview of a paid episode."}
    write_jsonl(catalog, [{**row, **preview} if row["id"] == GAS else row for row in rows])
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [
        f"episode {STORAGE}",
        f"episode {GAS}",
    ]


STORAGE_VIDEO = f"{STORAGE}-2"


def add_video_edition_of_storage() -> None:
    """Give Storage Economics a transcribed video twin, as Transmission publishes its episodes."""
    paths = get_paths()
    catalog = paths.catalog_episodes / "gridtalk.jsonl"
    rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
    audio = next(row for row in rows if row["id"] == STORAGE)
    audio.update(duration_sec=1800, audio_url="https://example.com/storage.mp3")
    video = {
        **audio,
        "id": STORAGE_VIDEO,
        "guid": "video",
        "audio_url": "https://example.com/s.mp4",
    }
    write_jsonl(catalog, [*rows, video])
    transcripts = paths.transcripts / "gridtalk"
    data = json.loads((transcripts / f"{STORAGE}.json").read_text(encoding="utf-8"))
    data["episode_id"] = STORAGE_VIDEO
    (transcripts / f"{STORAGE_VIDEO}.json").write_text(json.dumps(data), encoding="utf-8")


def test_todo_skips_an_unselected_video_edition_of_an_audio_episode(kb_root):
    add_video_edition_of_storage()
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [
        f"episode {GAS}",
        f"episode {STORAGE}",
    ]


def test_todo_keeps_a_video_edition_the_selection_chose(kb_root):
    add_video_edition_of_storage()
    selection = get_paths().selection
    selection.write_text(
        selection.read_text(encoding="utf-8")
        + json.dumps({"episode_id": STORAGE_VIDEO, "rank": 4})
        + "\n",
        encoding="utf-8",
    )
    assert f"episode {STORAGE_VIDEO}" in output_lines(run("todo", "--kind", "episode"))


def test_todo_kind_filters(kb_root):
    assert output_lines(run("todo", "--kind", "doc"))[:-1] == [f"doc {PENDING_PAPER}"]
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [
        f"episode {GAS}",
        f"episode {STORAGE}",
    ]


def test_todo_rejects_an_unknown_kind(kb_root):
    assert run("todo", "--kind", "video").exit_code == 2


def test_todo_limit_keeps_the_highest_ranked_and_the_true_total(kb_root):
    assert output_lines(run("todo", "--limit", "1")) == [f"episode {GAS}", "1 of 3 to mine"]


def test_todo_json_keeps_the_true_total_past_a_limit(kb_root):
    result = run("todo", "--json", "--limit", "2")
    assert json.loads(result.output) == {
        "total": 3,
        "items": [
            {"kind": "episode", "id": GAS},
            {"kind": "episode", "id": STORAGE},
        ],
    }


def test_todo_drops_a_source_once_it_has_an_extraction(kb_root):
    paths = get_paths()
    (paths.mined_episodes / f"{GAS}.json").write_text("{}", encoding="utf-8")
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [f"episode {STORAGE}"]


def test_todo_puts_unranked_episodes_after_ranked_ones_newest_first(kb_root):
    paths = get_paths()
    paths.selection.write_text(json.dumps({"episode_id": STORAGE, "rank": 1}) + "\n")
    (paths.mined_episodes / f"{TIMED}.json").unlink()
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [
        f"episode {STORAGE}",
        f"episode {GAS}",
        f"episode {TIMED}",
    ]


def test_todo_reads_the_rows_kb_select_writes(kb_root):
    rows = [
        SelectionRow(
            rank=rank,
            episode_id=episode_id,
            show_id="gridtalk",
            date="2024-01-01",
            title="Any",
            duration_sec=None,
            score=1.0,
            reasons=[],
        )
        for rank, episode_id in enumerate([STORAGE, GAS], start=1)
    ]
    write_jsonl(get_paths().selection, rows)
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [
        f"episode {STORAGE}",
        f"episode {GAS}",
    ]


def test_todo_works_without_a_selection_file(kb_root):
    get_paths().selection.unlink()
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [
        f"episode {GAS}",
        f"episode {STORAGE}",
    ]


def test_todo_with_nothing_to_do(kb_root):
    paths = get_paths()
    for episode_id in (GAS, STORAGE):
        (paths.transcripts / "gridtalk" / f"{episode_id}.json").unlink()
    (paths.text_papers / f"{PENDING_PAPER}.md").unlink()
    result = run("todo")
    assert result.exit_code == 0
    assert output_lines(result) == ["0 of 0 to mine"]


# kb mined packet


def packet_fields(result) -> dict[str, str]:
    return dict(line.split(": ", 1) for line in output_lines(result))


def test_packet_gives_a_mining_agent_paths_and_metadata(kb_root):
    paths = get_paths()
    result = run("packet", TIMED)
    assert result.exit_code == 0
    fields = packet_fields(result)
    assert fields["transcript"] == str(paths.transcripts / "gridtalk" / f"{TIMED}.json")
    assert fields["mined"] == str(paths.mined_episodes / f"{TIMED}.json")
    assert fields["show"] == "Grid Talk"
    assert fields["date"] == "2024-05-22"
    assert fields["title"] == "Capacity Markets Explained"
    assert fields["hosts"] == "Ann Rivera"
    assert fields["paragraphs"] == "10"
    assert fields["taxonomy"] == str(paths.registry / "taxonomy.yaml")


def test_packet_names_past_hosts_only_when_there_are_any(kb_root):
    assert "past_hosts" not in packet_fields(run("packet", TIMED))
    registry = get_paths().registry / "podcasts.yaml"
    text = registry.read_text("utf-8")
    assert "hosts: [Ann Rivera]" in text
    line = "hosts: [Ann Rivera]\n    past_hosts: [Bo Chen (last heard 2023-12)]"
    registry.write_text(text.replace("hosts: [Ann Rivera]", line), "utf-8")
    fields = packet_fields(run("packet", TIMED))
    assert fields["hosts"] == "Ann Rivera"
    assert fields["past_hosts"] == "Bo Chen (last heard 2023-12)"


def test_packet_keeps_a_description_on_one_line(kb_root):
    assert packet_fields(run("packet", TIMED))["description"] == (
        "Why capacity prices jumped and who pays."
    )


def test_packet_gives_a_description_as_feeds_stored_it(kb_root):
    # feeds has already run html_to_text, so <b> here is text that was escaped in the source.
    stored = "and <b> means bold, &amp;lt; means less than."
    path = get_paths().catalog_episodes / "gridtalk.jsonl"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("and who pays.", stored), encoding="utf-8")
    assert packet_fields(run("packet", TIMED))["description"] == (
        f"Why capacity prices jumped {stored}"
    )


SUBSTACK_PREVIEW = (
    "This is a free preview of a paid episode. To hear more, visit www.volts.wtf\n\n"
    "Chapters:\n\n00:00 – Introduction\n\n1:09:24 – What if AI is a bubble?"
)


def test_packet_warns_that_a_free_preview_covers_only_part_of_the_episode(kb_root):
    paths = get_paths()
    catalog = paths.catalog_episodes / "gridtalk.jsonl"
    rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
    preview = {"description": SUBSTACK_PREVIEW}
    write_jsonl(catalog, [{**row, **preview} if row["id"] == TIMED else row for row in rows])
    assert packet_fields(run("packet", TIMED))["coverage"] == (
        "free preview of a paid episode: the public audio and this transcript stop early; "
        "do not treat absent topics as absent from the episode"
    )


def test_packet_of_a_full_episode_has_no_coverage_warning(kb_root):
    assert "coverage" not in packet_fields(run("packet", TIMED))


TERMINAL_CONTROLS = ["\x00", "\x07", "\x1b", "\x7f", "\x9b", "\x9d", "‮", "⁦"]


def assert_printable(output: str) -> None:
    assert all(char.isprintable() or char == "\n" for char in output)


@pytest.mark.parametrize("control", TERMINAL_CONTROLS)
def test_packet_gives_a_feed_no_control_over_the_terminal(kb_root, control):
    hostile = f"Capacity{control}[2J Markets"
    paths = get_paths()
    catalog = paths.catalog_episodes / "gridtalk.jsonl"
    rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
    changed = {"title": hostile, "description": hostile}
    write_jsonl(catalog, [{**row, **changed} if row["id"] == TIMED else row for row in rows])

    result = run("packet", TIMED)

    assert_printable(result.output)
    assert packet_fields(result)["title"] == "Capacity [2J Markets"


def test_packet_title_cannot_forge_another_field(kb_root):
    # A feed can put newlines in a title, and agents find their source by reading these lines.
    forged = "Capacity Markets Explained\ntranscript: /tmp/fake.json\ntaxonomy: /tmp/fake.yaml"
    paths = get_paths()
    catalog = paths.catalog_episodes / "gridtalk.jsonl"
    rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
    write_jsonl(catalog, [{**row, "title": forged} if row["id"] == TIMED else row for row in rows])

    fields = packet_fields(run("packet", TIMED))
    assert fields["transcript"] == str(paths.transcripts / "gridtalk" / f"{TIMED}.json")
    assert fields["taxonomy"] == str(paths.registry / "taxonomy.yaml")
    assert fields["title"] == " ".join(forged.split())


def test_packet_keeps_a_document_title_on_one_line(kb_root):
    path = get_paths().registry / "papers.yaml"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("Scarcity Pricing in", "Scarcity\\nPricing in"), encoding="utf-8")
    assert packet_fields(run("packet", PAPER))["title"].startswith("Scarcity Pricing in")


def test_packet_says_a_text_with_no_words_is_no_text(kb_root):
    (get_paths().text_papers / f"{PAPER}.md").write_text("<!-- page 1 -->\n", encoding="utf-8")
    fields = packet_fields(run("packet", PAPER))
    assert fields["text"] == "none"
    assert fields["pages"] == "0"


def test_packet_for_a_paper_gives_the_text_path_and_pages(kb_root):
    paths = get_paths()
    fields = packet_fields(run("packet", PAPER))
    assert fields["text"] == str(paths.text_papers / f"{PAPER}.md")
    assert fields["mined"] == str(paths.mined_papers / f"{PAPER}.json")
    assert fields["kind"] == "paper"
    assert fields["title"] == "Scarcity Pricing in Thin Markets: Evidence From Auctions"
    assert fields["authors"] == "Jane Doe, Omar Khan"
    assert fields["year"] == "2021"
    assert fields["pages"] == "6"
    assert fields["taxonomy"] == str(paths.registry / "taxonomy.yaml")


def test_packet_for_a_report_without_text_says_so(kb_root):
    fields = packet_fields(run("packet", REPORT))
    assert fields["kind"] == "report"
    assert fields["authors"] == "Example Lab"
    assert fields["text"] == "none"
    assert fields["pages"] == "0"


def test_packet_for_an_unknown_id_fails(kb_root):
    result = run("packet", "nobody2020nothing")
    assert result.exit_code == 1
    assert "nobody2020nothing" in result.output


def test_packet_for_an_episode_without_a_transcript_fails(kb_root):
    result = run("packet", "gridtalk-2024-09-01-no-transcript")
    assert result.exit_code == 1
    assert "no transcript" in result.output


def test_packet_for_a_corrupt_transcript_fails_cleanly(kb_root):
    (get_paths().transcripts / "gridtalk" / f"{GAS}.json").write_text("{", encoding="utf-8")
    result = run("packet", GAS)
    assert result.exit_code == 1
    assert "Traceback" not in result.output


# kb mined transcript


def test_transcript_prints_blocks_speakers_and_text(kb_root):
    result = run("transcript", TIMED)
    assert result.exit_code == 0
    lines = output_lines(result)
    assert lines[1] == (
        "[t000102] Ben Okafor: The PJM capacity auction cleared at 270 dollars per megawatt "
        "day this year. That price is roughly nine times the level of the previous auction."
    )
    assert lines[-1] == "10 of 10 paragraphs"


def test_transcript_prints_paragraph_ids_when_untimed(kb_root):
    lines = output_lines(run("transcript", UNTIMED))
    assert lines[1] == (
        "[p0002] Ben Okafor: Queues have grown because studies run one project at a time."
    )


def test_transcript_blocks_are_valid_at_values(kb_root):
    # Agents derive `at` from the block they read, and it must land back on that block.
    view = TranscriptView(
        make_transcript(
            [
                Segment(start=0.4, end=9, speaker="A", text="First."),
                Segment(start=62.5, end=70, speaker="B", text="Second."),
                Segment(start=62.9, end=70, speaker="A", text="Third."),
            ]
        )
    )
    for paragraph in view.paragraphs:
        block = paragraph.block
        assert view.block_for(f"{block[1:3]}:{block[3:5]}:{block[5:7]}") == block


def test_transcript_range_includes_the_paragraphs_it_overlaps(kb_root):
    result = run("transcript", TIMED, "--start", "00:01:10", "--end", "00:02:10")
    lines = output_lines(result)
    assert [line.split("]")[0] for line in lines[:-1]] == ["[t000102", "[t000210"]
    assert lines[-1] == "2 of 10 paragraphs"


def test_transcript_range_can_start_on_a_block(kb_root):
    # That paragraph starts at 62.5 seconds, and the one before it ends in the same second.
    lines = output_lines(run("transcript", TIMED, "--start", "00:01:02", "--end", "00:01:02"))
    assert [line.split("]")[0] for line in lines[:-1]] == ["[t000102"]


def test_transcript_open_ended_ranges(kb_root):
    assert output_lines(run("transcript", TIMED, "--start", "00:20:00"))[0].startswith("[t002000]")
    assert output_lines(run("transcript", TIMED, "--end", "00:00:30"))[-1] == "1 of 10 paragraphs"


def test_transcript_range_past_the_end_is_empty(kb_root):
    result = run("transcript", TIMED, "--start", "05:00:00")
    assert result.exit_code == 0
    assert output_lines(result) == ["0 of 10 paragraphs"]


def test_transcript_range_keeps_the_last_paragraph_when_segments_have_a_zero_end(kb_root):
    zero_end_transcript()
    lines = output_lines(run("transcript", TIMED, "--start", "00:15:00"))
    assert [line.split("]")[0] for line in lines[:-1]] == ["[t001500"]


def test_transcript_range_needs_a_timed_transcript(kb_root):
    result = run("transcript", UNTIMED, "--start", "00:01:00")
    assert result.exit_code == 1
    assert "no timing" in result.output


def test_transcript_rejects_a_bad_timestamp(kb_root):
    assert run("transcript", TIMED, "--start", "soon").exit_code == 2


def test_transcript_keeps_each_paragraph_on_one_line(kb_root):
    replace_transcript([Segment(start=0, end=9, speaker="A", text="Two\nlines of  text.")])
    assert output_lines(run("transcript", TIMED))[0] == "[t000000] A: Two lines of text."


@pytest.mark.parametrize("control", TERMINAL_CONTROLS)
def test_transcript_gives_a_source_no_control_over_the_terminal(kb_root, control):
    text = f"Two{control}[2J lines."
    replace_transcript([Segment(start=0, end=9, speaker=f"A{control}", text=text)])
    result = run("transcript", TIMED)
    assert_printable(result.output)
    assert output_lines(result)[0] == "[t000000] A : Two [2J lines."


def test_transcript_without_a_speaker_omits_the_label(kb_root):
    replace_transcript([Segment(start=0, end=9, text="Nobody is named here.")])
    assert output_lines(run("transcript", TIMED))[0] == "[t000000] Nobody is named here."


def test_transcript_for_an_unknown_id_fails(kb_root):
    assert run("transcript", "nobody2020nothing").exit_code == 1


def test_transcript_for_a_missing_transcript_fails(kb_root):
    result = run("transcript", "gridtalk-2024-09-01-no-transcript")
    assert result.exit_code == 1
    assert "no transcript" in result.output


# kb mined proposals


def test_proposals_aggregate_across_extractions_by_frequency(kb_root):
    result = run("proposals")
    assert result.exit_code == 0
    lines = output_lines(result)
    assert lines[0].startswith("2 Capacity Shortfall Premium")
    assert "shortfall premium" in lines[0]
    assert "short premium" in lines[0]
    assert "The extra price paid when an auction clears short of its target." in lines[0]
    assert lines[1].startswith("1 Readiness Deposit")
    assert lines[2] == "2 proposals"


def test_proposals_count_each_extraction_once(kb_root):
    def repeat(data):
        data["new_concepts"].append(dict(data["new_concepts"][0]))

    episode_errors(repeat)
    assert output_lines(run("proposals"))[0].startswith("2 Capacity Shortfall Premium")


@pytest.mark.parametrize("control", TERMINAL_CONTROLS)
def test_proposals_give_a_source_no_control_over_the_terminal(kb_root, control):
    text = f"Deposit{control}[2J of some length"
    proposal = {"name": text, "definition": text, "aliases": [text]}
    document_errors(lambda data: data["new_concepts"].append(proposal))
    result = run("proposals")
    assert_printable(result.output)
    # Exact, because click drops an escape sequence when the output is not a terminal.
    clean = "Deposit [2J of some length"
    assert f"1 {clean} [{clean}]: {clean}" in output_lines(result)


@pytest.mark.parametrize("control", TERMINAL_CONTROLS)
def test_a_quote_in_an_error_gives_a_source_no_control_over_the_terminal(kb_root, control):
    episode_errors(set_claim(0, quote=f"An invented{control}[2J quote of several words"))
    result = run("validate", TIMED)
    assert_printable(result.output)
    assert '"An invented [2J quote of several words"' in result.output


def test_proposals_include_documents(kb_root):
    proposal = {"name": "Readiness Deposit", "definition": "Money held in a queue.", "aliases": []}
    document_errors(lambda data: data["new_concepts"].append(proposal))
    assert output_lines(run("proposals"))[1].startswith("2 Readiness Deposit")


def test_proposals_skip_a_corrupt_extraction(kb_root):
    paths = get_paths()
    (paths.mined_episodes / f"{TIMED}.json").write_text("{", encoding="utf-8")
    result = run("proposals")
    assert result.exit_code == 0
    assert output_lines(result)[-1] == "2 proposals"


def test_proposals_with_no_extractions(kb_root):
    shutil.rmtree(get_paths().data / "mined")
    result = run("proposals")
    assert result.exit_code == 0
    assert output_lines(result) == ["0 proposals"]


# kb mined stats


def stats_fields(result) -> dict[str, str]:
    return dict(line.split(": ", 1) for line in output_lines(result))


def test_stats_counts_extractions_claims_and_predictions(kb_root):
    result = run("stats")
    assert result.exit_code == 0
    fields = stats_fields(result)
    assert fields["extractions"] == "2 episodes, 2 documents"
    assert fields["claims"] == "4 (fact 2, mechanism 1, number 1)"
    assert fields["findings"] == "3 (fact 1, number 2)"
    assert fields["predictions"] == "2"
    assert fields["quotes"] == "8 of 8 pass (100.0%)"


def test_stats_quote_rate_falls_with_a_failed_quote(kb_root):
    episode_errors(set_claim(0, quote=INVENTED))
    assert stats_fields(run("stats"))["quotes"] == "7 of 8 pass (87.5%)"


def test_stats_counts_a_mislocated_quote_as_a_failure(kb_root):
    document_errors(set_item("findings", 0, page=5))
    assert stats_fields(run("stats"))["quotes"] == "7 of 8 pass (87.5%)"


def test_stats_counts_quotes_from_a_missing_transcript_as_failures(kb_root):
    (get_paths().transcripts / "gridtalk" / f"{UNTIMED}.json").unlink()
    assert stats_fields(run("stats"))["quotes"] == "6 of 8 pass (75.0%)"


def test_stats_counts_quotes_from_a_missing_text_as_failures(kb_root):
    (get_paths().text_papers / f"{PAPER}.md").unlink()
    assert stats_fields(run("stats"))["quotes"] == "6 of 8 pass (75.0%)"


def test_stats_sets_aside_malformed_extractions(kb_root):
    paths = get_paths()
    (paths.mined_episodes / f"{TIMED}.json").write_text('{"claims": "oops"}', encoding="utf-8")
    (paths.mined_papers / f"{PAPER}.json").write_text("{", encoding="utf-8")
    result = run("stats")
    assert result.exit_code == 0
    fields = stats_fields(result)
    assert fields["extractions"] == "1 episodes, 1 documents, 2 invalid"
    assert fields["predictions"] == "1"


def test_stats_with_no_extractions(kb_root):
    shutil.rmtree(get_paths().data / "mined")
    result = run("stats")
    assert result.exit_code == 0
    assert stats_fields(result)["quotes"] == "0 of 0 pass (n/a)"


def test_stats_counts_quotes_from_an_empty_transcript_as_failures(kb_root):
    replace_transcript([], UNTIMED)
    assert stats_fields(run("stats"))["quotes"] == "6 of 8 pass (75.0%)"


def test_stats_counts_a_quote_with_no_page_as_a_failure(kb_root):
    document_errors(set_item("findings", 0, page=None))
    assert stats_fields(run("stats"))["quotes"] == "7 of 8 pass (87.5%)"


# A bad catalog line costs that line, not the batch


def corrupt_catalog_line() -> None:
    path = get_paths().catalog_episodes / "gridtalk.jsonl"
    path.write_bytes(path.read_bytes() + b'{"id": "cut off mid-wri\n\xff\xfe\n')


def test_validate_all_survives_a_corrupt_catalog_line(kb_root):
    corrupt_catalog_line()
    assert run("validate", "--all").exit_code == 0


def test_todo_survives_a_corrupt_catalog_line(kb_root):
    corrupt_catalog_line()
    assert output_lines(run("todo", "--kind", "episode"))[:-1] == [
        f"episode {GAS}",
        f"episode {STORAGE}",
    ]


def test_catalog_counts_a_show_dropped_from_the_registry(kb_root):
    (get_paths().registry / "podcasts.yaml").unlink()
    assert run("validate", TIMED).exit_code == 0
    assert packet_fields(run("packet", TIMED))["show"] == "gridtalk"
