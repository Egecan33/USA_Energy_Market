"""Tests for the spelling rules every transcript passes through on its way to disk."""

import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import pytest
from typer.testing import CliRunner

from kb.commands.transcripts import app as transcripts_cli
from kb.config import Paths, get_paths
from kb.corrections import (
    Correction,
    apply_corrections,
    correct_segments,
    correct_transcript,
    fingerprint,
    load_corrections,
)
from kb.io import read_model, write_model
from kb.models import Segment, Transcript
from kb.transcripts.recorrect import recorrect_stored

REPO_ROOT = Path(__file__).resolve().parents[1]
RULES_YAML = '- {from: "Kaiso", to: "CAISO", ignore_case: true}\n- {from: "Er cot", to: "ERCOT"}\n'


@pytest.fixture
def paths(tmp_path, monkeypatch):
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    return get_paths()


def rule(source: str, to: str, ignore_case: bool = False) -> Correction:
    return Correction.model_validate({"from": source, "to": to, "ignore_case": ignore_case})


def write_rules(paths, text: str = RULES_YAML) -> list[Correction]:
    paths.registry.mkdir(exist_ok=True)
    (paths.registry / "asr_corrections.yaml").write_text(text, encoding="utf-8")
    return load_corrections(paths)


# Applying a rule


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Erkot runs Texas.", "ERCOT runs Texas."),
        ("the Erkot's market", "the ERCOT's market"),
        ("non-Erkot load", "non-ERCOT load"),
        ("(Erkot), Erkot; Erkot: Erkot? Erkot!", "(ERCOT), ERCOT; ERCOT: ERCOT? ERCOT!"),
        ("Erkotville and MyErkot", "Erkotville and MyErkot"),
        ("Erkot2 and Erkot_x", "Erkot2 and Erkot_x"),
        ("éErkot and Erkoté", "éErkot and Erkoté"),
    ],
)
def test_corrections_apply_on_word_boundaries_only(text, expected):
    assert apply_corrections(text, [rule("Erkot", "ERCOT")]) == expected


def test_corrections_respect_case_unless_told_to_ignore_it():
    assert apply_corrections("erkot", [rule("Erkot", "ERCOT")]) == "erkot"
    assert apply_corrections("erkot", [rule("Erkot", "ERCOT", ignore_case=True)]) == "ERCOT"


def test_correction_source_is_matched_literally():
    corrections = [rule("P.J.M.", "PJM")]
    assert apply_corrections("PxJxMx and P.J.M. here", corrections) == "PxJxMx and PJM here"


def test_correction_target_is_inserted_literally():
    assert apply_corrections("old", [rule("old", r"new\1")]) == r"new\1"


def test_corrections_run_in_file_order_so_rules_can_build_on_each_other():
    corrections = [rule("mega watt", "megawatt"), rule("megawatt hour", "megawatt-hour")]
    assert apply_corrections("a mega watt hour", corrections) == "a megawatt-hour"


def test_correction_rejects_an_empty_source():
    with pytest.raises(ValueError):
        rule("", "anything")


@pytest.mark.parametrize(
    "text",
    [
        "Read ferc.gov today",
        "See www.ferc.gov/media for it",
        "See https://example.com/ferc/orders?id=ferc for it",
        "see http://www.utilitydive.com/news/nipsco-ferc-miso-settlement/703888/ too",
    ],
)
def test_a_rule_leaves_links_alone_because_a_changed_path_is_a_broken_link(text):
    assert apply_corrections(text, [rule("Ferc", "FERC", ignore_case=True)]) == text


def test_a_rule_still_fires_beside_a_link():
    text = "Ferc said so at https://www.ferc.gov/x and Ferc."
    fixed = "FERC said so at https://www.ferc.gov/x and FERC."
    assert apply_corrections(text, [rule("Ferc", "FERC", ignore_case=True)]) == fixed


def test_load_corrections_reads_the_registry_file(paths):
    loaded = write_rules(paths)
    assert apply_corrections("kaiso and Er cot", loaded) == "CAISO and ERCOT"


def test_load_corrections_without_a_file_is_empty(paths):
    assert load_corrections(paths) == []


# Whole segments and transcripts


def test_segments_keep_their_speaker_timing_and_number():
    segments = [
        Segment(start=1.5, end=2.5, speaker="Kaiso", text="Kaiso cleared high"),
        Segment(start=None, end=None, speaker=None, text="  nothing to fix  "),
        Segment(start=3.0, end=4.0, speaker="Tim", text="Er cot too"),
    ]

    corrected = correct_segments(segments, [rule("Kaiso", "CAISO"), rule("Er cot", "ERCOT")])

    assert [segment.text for segment in corrected] == [
        "CAISO cleared high",
        "  nothing to fix  ",
        "ERCOT too",
    ]
    keep = {"start", "end", "speaker"}
    assert [s.model_dump(include=keep) for s in corrected] == [
        s.model_dump(include=keep) for s in segments
    ]


def test_a_rule_that_empties_a_segment_leaves_the_segment_in_place():
    segments = [Segment(text="filler"), Segment(text="words")]
    assert [s.text for s in correct_segments(segments, [rule("filler", "")])] == ["", "words"]


def test_the_fingerprint_names_the_rule_set():
    rules = [rule("Kaiso", "CAISO"), rule("Er cot", "ERCOT")]
    assert fingerprint(rules) == fingerprint([rule("Kaiso", "CAISO"), rule("Er cot", "ERCOT")])
    assert fingerprint(rules) != fingerprint(rules[:1])
    assert fingerprint(rules) != fingerprint(rules[::-1])
    assert fingerprint([rule("Kaiso", "CAISO")]) != fingerprint([rule("Kaiso", "KAISO")])
    assert fingerprint([rule("a", "b")]) != fingerprint([rule("a", "b", ignore_case=True)])


def test_no_rules_have_no_fingerprint():
    assert fingerprint([]) is None


def stored_transcript(*texts: str, source: str = "publisher-rss", stamp: str | None = None):
    return Transcript(
        episode_id="volts-2024-05-22-queues",
        source=source,
        engine="some-engine",
        source_url="https://example.com/t",
        fetched_at=datetime(2024, 5, 22, tzinfo=UTC),
        corrections=stamp,
        segments=[
            Segment(start=float(i), end=i + 1.0, speaker="Tim", text=text)
            for i, text in enumerate(texts)
        ],
    )


def test_a_corrected_transcript_records_which_rules_ran():
    rules = [rule("Kaiso", "CAISO")]
    corrected = correct_transcript(stored_transcript("Kaiso"), rules)
    assert corrected.segments[0].text == "CAISO"
    assert corrected.corrections == fingerprint(rules)


def test_no_rules_leave_a_transcript_exactly_as_it_was():
    transcript = stored_transcript("Kaiso", stamp="older-rules")
    assert correct_transcript(transcript, []) == transcript


def test_a_transcript_stored_before_corrections_were_recorded_still_reads(tmp_path):
    older = {
        "episode_id": "volts-2024-05-22-queues",
        "source": "publisher-rss",
        "engine": None,
        "language": "en",
        "source_url": None,
        "fetched_at": "2024-05-22T00:00:00Z",
        "segments": [{"start": None, "end": None, "speaker": None, "text": "Kaiso"}],
    }
    path = tmp_path / "older.json"
    path.write_text(json.dumps(older), encoding="utf-8")

    assert read_model(path, Transcript).corrections is None


def test_the_module_stands_alone_so_asr_and_the_pipeline_can_both_import_it():
    code = (
        "import sys, kb.corrections\n"
        "assert not {'kb.asr', 'kb.transcripts.pipeline'} & set(sys.modules), sys.modules\n"
    )
    subprocess.run([sys.executable, "-c", code], check=True)


# The rules in the registry


@pytest.fixture(scope="module")
def seed_rules():
    return load_corrections(Paths(REPO_ROOT))


@pytest.mark.parametrize(
    ("heard", "fixed"),
    [
        ("Ferk approved it", "FERC approved it"),
        ("Nerk warned of shortfalls", "NERC warned of shortfalls"),
        ("prices in Urkot", "prices in ERCOT"),
        ("In Texas, ERCET saw prices", "In Texas, ERCOT saw prices"),
        ("PJM and MESO must file", "PJM and MISO must file"),
        ("Kaiso's duck curve", "CAISO's duck curve"),
        ("the craziness we saw in Kaiso last week", "the craziness we saw in CAISO last week"),
        ("Kayso and Kyso and Cayso", "CAISO and CAISO and CAISO"),
        ("the Nyiso queue", "the NYISO queue"),
        ("ISO NE winter", "ISO-NE winter"),
        ("P J M capacity", "PJM capacity"),
        ("And P Jam can use some of that", "And PJM can use some of that"),
        ("heat coming to Eastern PJ this week", "heat coming to Eastern PJM this week"),
        ("the Miso footprint", "the MISO footprint"),
        ("S.P.P. expansion", "SPP expansion"),
        ("nodal LMPS", "nodal LMPs"),
        ("Reggie states", "RGGI states"),
        ("Pennsylvania joined Reggie", "Pennsylvania joined RGGI"),
        ("W.T.I. crude", "WTI crude"),
        ("L.N.G. exports", "LNG exports"),
        ("henry hub futures", "Henry Hub futures"),
        ("forty dollars a megawatt our", "forty dollars a megawatt-hour"),
        ("a mega watt hour", "a megawatt-hour"),
        ("one giga watt", "one gigawatt"),
        ("a standalone Bess", "a standalone BESS"),
        ("Bess projects", "BESS projects"),
        ("Section 45 Y and Section 48 E", "Section 45Y and Section 48E"),
        ("the 45 X credit and 45 Q credits", "the 45X credit and 45Q credits"),
        ("I'm Shale Khan.", "I'm Shayle Kann."),
        ("I'm Shale Khan, and this is Catalyst.", "I'm Shayle Kann, and this is Catalyst."),
        ("I'm Shale Kahn, and this is Catalyst.", "I'm Shayle Kann, and this is Catalyst."),
        ("I'm shale con this is catalyst", "I'm Shayle Kann this is catalyst"),
        ("Oya Urzek is the founder", "Olya Irzak is the founder"),
        ("Tim Shad founded a bullion insights", "Tim Shedd founded Ebullient Insights"),
        ("the founder of a Boolean Insights", "the founder of Ebullient Insights"),
        ("Stephen Lacy is our executive editor", "Stephen Lacey is our executive editor"),
        ("analytics at Woodmack.", "analytics at WoodMac."),
        ("G Vernovas running at 53 gigawatts", "GE Vernova's running at 53 gigawatts"),
        ("Siemens Energy and Mitsuvichi", "Siemens Energy and Mitsubishi"),
        ("Grid Beyond's Durms and VPP platform", "Grid Beyond's DERMS and VPP platform"),
        ("Grid Beyond's Durham's and VPP platform", "Grid Beyond's DERMS and VPP platform"),
        ("Energy Hub's Durham's platform", "Energy Hub's DERMS platform"),
        ("advanced DRMs and VPP platform", "advanced DERMS and VPP platform"),
        ("PGE's first week in E Dam", "PGE's first week in EDAM"),
        ("Pacific Court West and East", "PacifiCorp West and East"),
        ("so Portland Jetter Electric", "so Portland General Electric"),
        ("a So-Cal Edison line", "a SoCal Edison line"),
        ("hopefully so Cal Edison manages", "hopefully SoCal Edison manages"),
        ("according to the Brewer of Reclamation", "according to the Bureau of Reclamation"),
        ("PJM importing from NISO.", "PJM importing from NYISO."),
        ("$17 or $18 in MMBT", "$17 or $18 in MMBtu"),
        ("close to $50 in MMB2,", "close to $50 in MMBtu,"),
        ("there's a force major event", "there's a force majeure event"),
        ("break ground on a Picker plant", "break ground on a peaker plant"),
        ("80 kilowatts Iraq with reardoor coolers", "80 kilowatts a rack with rear-door coolers"),
        ("the aeroderives market", "the aeroderivatives market"),
        ("Solar photovolactic additions", "Solar photovoltaic additions"),
        ("the Vera Rubin MVL72 racks", "the Vera Rubin NVL72 racks"),
        # Seen in real captions and publisher transcripts.
        ("Urkott CEO Pablo Vegas told the board", "ERCOT CEO Pablo Vegas told the board"),
        ("my team focuses on ERCOP.", "my team focuses on ERCOT."),
        ("differences between ERCOD and PJM", "differences between ERCOT and PJM"),
        ("decisions made in RCOT every five minutes", "decisions made in ERCOT every five minutes"),
        ("it wouldn't work in PJM or KISO", "it wouldn't work in PJM or CAISO"),
        ("addressed by the NURC", "addressed by the NERC"),
        ("water issues in the perian", "water issues in the Permian"),
        ("the Peran Basin's an enormous field", "the Permian Basin's an enormous field"),
        ("Hannesville gas player", "Haynesville gas player"),
        ("comparable to the Marcelus", "comparable to the Marcellus"),
        ("gas from the Marcellis", "gas from the Marcellus"),
        ("when the Bakan and the Eagleford", "when the Bakken and the Eagleford"),
        ("near the Waja hub", "near the Waha hub"),
        ("this anoper is saying", "this ANOPR is saying"),
        ("the trusted edgerms leader", "the trusted edge DERMS leader"),
        ("the trusted edgerm's leader", "the trusted edge DERMS leader"),
        ("Nasser of Saudi Aranco", "Nasser of Saudi Aramco"),
        ("this Inventergy stake", "this Invenergy stake"),
    ],
)
def test_seed_corrections_repair_likely_mishearings(seed_rules, heard, fixed):
    assert apply_corrections(heard, seed_rules) == fixed


@pytest.mark.parametrize(
    "ordinary",
    [
        "I had miso soup before the spot market opened.",
        "Spot prices cleared at forty dollars.",
        "My so-called plan failed.",
        "Bill Nye so loves science.",
        "Reggie Jackson hit three home runs.",
        "Bess Truman was the first lady.",
        "She slept on an army cot.",
        "The fork in the road by the hub.",
        "We sell our power by the hour.",
        "A meso-scale weather model, and Meso-American history.",
        "LG exports batteries.",
        # Words a new rule sits next to.
        "Lina Khan ran the FTC.",
        "Permian shale Khan went after that merger.",
        "Output from the Marcellus Shale. Khan disagreed.",
        "Shale Khans and Kaisoville and MyKaiso are not on any map.",
        "Durham's mayor spoke about Durham's grid.",
        "These rules force major changes on utilities.",
        "They added 500 megawatts. Iraq has shortages, and 90 kilowatts in Iraq is small.",
        "PJ Masks is on again.",
        "The NISO standard, from Nigeria's NISO.",
        "Pacific Court in Long Beach, and an E dam.",
        "A picker at the plant.",
        "The MV Link runs at medium voltage.",
        "It costs $30 in MBTU.",
        "Joel Bakan wrote The Corporation.",
        "Marcelus Wiley called the game.",
        "Peran is a coastal town.",
        "Waja is a village.",
        # Real show notes that the rules once rewrote.
        "Could Lower 48 E&Ps Break Out of Maintenance Mode",
        "02:45 Y-12's Current Missions",
        "00:45 Q&A with the audience",
        "a 45 V supply and a 45 X 60 panel",
        "Adam White, secretary general of RECS International",
        "Deirdre Lord, Co-Founder of The Megawatt Hour",
        "Learn more at ercot.com, spp.org and caiso.com.",
    ],
)
def test_seed_corrections_leave_ordinary_speech_alone(seed_rules, ordinary):
    assert apply_corrections(ordinary, seed_rules) == ordinary


def test_seed_corrections_are_stable_once_applied(seed_rules):
    for correction in seed_rules:
        assert apply_corrections(correction.to, seed_rules) == correction.to


def test_seed_sources_are_each_listed_once(seed_rules):
    sources = [(correction.from_, correction.ignore_case) for correction in seed_rules]
    assert len(sources) == len(set(sources))


# Bringing stored transcripts up to date


def store(paths, transcript: Transcript, show: str = "volts") -> Path:
    path = paths.transcripts / show / f"{transcript.episode_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    write_model(path, transcript)
    return path


def mine(paths, episode_id: str) -> Path:
    path = paths.mined_episodes / f"{episode_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("{}", encoding="utf-8")
    return path


def test_recorrect_rewrites_only_the_text_of_a_stored_transcript(paths):
    rules = write_rules(paths)
    before = stored_transcript("Kaiso cleared high", "nothing here", source="youtube-captions")
    path = store(paths, before)

    summary = recorrect_stored(paths)

    after = read_model(path, Transcript)
    assert after.segments[0].text == "CAISO cleared high"
    assert after.corrections == fingerprint(rules)
    assert after.model_dump(exclude={"segments", "corrections"}) == before.model_dump(
        exclude={"segments", "corrections"}
    )
    keep = {"start", "end", "speaker"}
    assert [s.model_dump(include=keep) for s in after.segments] == [
        s.model_dump(include=keep) for s in before.segments
    ]
    assert (summary.changed, summary.unchanged, summary.skipped) == (1, 0, 0)


@pytest.mark.parametrize("source", ["publisher-web", "asr-parakeet", "asr-whisper"])
def test_recorrect_reaches_every_source(paths, source):
    write_rules(paths)
    path = store(paths, stored_transcript("Kaiso", source=source))

    recorrect_stored(paths)

    assert read_model(path, Transcript).segments[0].text == "CAISO"


def test_recorrect_never_touches_a_transcript_with_an_extraction(paths):
    write_rules(paths)
    transcript = stored_transcript("Kaiso cleared high")
    path = store(paths, transcript)
    mine(paths, transcript.episode_id)
    before = path.read_bytes()

    summary = recorrect_stored(paths)

    assert path.read_bytes() == before
    assert (summary.changed, summary.unchanged, summary.skipped) == (0, 0, 1)


def test_a_rule_added_later_reaches_transcripts_stamped_with_the_older_rules(paths):
    older = correct_transcript(stored_transcript("Kaiso, Er cot"), [rule("Kaiso", "CAISO")])
    path = store(paths, older)
    newer = write_rules(paths)

    summary = recorrect_stored(paths)

    after = read_model(path, Transcript)
    assert after.segments[0].text == "CAISO, ERCOT"
    assert after.corrections == fingerprint(newer)
    assert summary.changed == 1


def test_recorrect_stamps_a_transcript_it_had_no_need_to_change(paths):
    rules = write_rules(paths)
    path = store(paths, stored_transcript("nothing to fix"))

    summary = recorrect_stored(paths)

    assert read_model(path, Transcript).corrections == fingerprint(rules)
    assert (summary.changed, summary.unchanged) == (0, 1)


def test_a_second_recorrect_writes_nothing(paths):
    write_rules(paths)
    path = store(paths, stored_transcript("Kaiso"))
    recorrect_stored(paths)
    before = path.stat().st_mtime_ns

    summary = recorrect_stored(paths)

    assert path.stat().st_mtime_ns == before
    assert (summary.changed, summary.unchanged) == (0, 1)


def test_recorrect_without_rules_leaves_everything_alone(paths):
    path = store(paths, stored_transcript("Kaiso", stamp="older-rules"))
    before = path.read_bytes()

    summary = recorrect_stored(paths)

    assert path.read_bytes() == before
    assert (summary.changed, summary.unchanged) == (0, 1)


def test_recorrect_counts_a_damaged_transcript_and_carries_on(paths):
    write_rules(paths)
    good = store(paths, stored_transcript("Kaiso"))
    damaged = good.with_name("volts-2024-05-23-damaged.json")
    damaged.write_text("{", encoding="utf-8")

    summary = recorrect_stored(paths)

    assert damaged.read_text(encoding="utf-8") == "{"
    assert read_model(good, Transcript).segments[0].text == "CAISO"
    assert (summary.changed, summary.unreadable) == (1, 1)


def test_recorrect_on_an_empty_repo_counts_nothing(paths):
    summary = recorrect_stored(paths)
    assert (summary.changed, summary.unchanged, summary.skipped, summary.unreadable) == (0, 0, 0, 0)


runner = CliRunner()


def test_the_command_reports_what_it_changed_and_skipped(paths):
    write_rules(paths)
    changed = stored_transcript("Kaiso")
    store(paths, changed)
    mined = stored_transcript("Kaiso").model_copy(update={"episode_id": "volts-2024-05-23-mined"})
    store(paths, mined)
    mine(paths, mined.episode_id)
    plain = stored_transcript("fine").model_copy(update={"episode_id": "volts-2024-05-24-plain"})
    store(paths, plain)

    result = runner.invoke(transcripts_cli, ["recorrect"])

    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert f"changed {changed.episode_id}" in lines
    assert "changed=1 unchanged=1 skipped=1 unreadable=0" in lines
    assert any("kb render run" in line for line in lines)


def test_the_command_says_nothing_about_rendering_when_nothing_changed(paths):
    write_rules(paths)
    store(paths, stored_transcript("fine"))

    result = runner.invoke(transcripts_cli, ["recorrect"])

    assert result.output.splitlines() == ["changed=0 unchanged=1 skipped=0 unreadable=0"]
