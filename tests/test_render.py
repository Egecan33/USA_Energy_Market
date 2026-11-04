"""Tests for note generation: layouts, stable titles, and safe, idempotent rewriting."""

import json
import re
import shutil
import unicodedata
from datetime import UTC, date, datetime
from pathlib import Path

import pytest
import typer
import yaml
from typer.testing import CliRunner

from kb.autolink import build_alias_index, link_note, notes_to_link
from kb.commands import render as render_command
from kb.config import Paths, get_paths
from kb.io import write_model
from kb.lint import frontmatter_validator, run_lint
from kb.models import Segment, Transcript
from kb.notes import iter_notes, read_note
from kb.registry import load_taxonomy
from kb.render import KINDS, UnknownShow, render_vault
from kb.render import writer as writer_module
from kb.render.podcasts import PLACEHOLDER_WARNING, PREVIEW_WARNING
from kb.stubs import create_stubs

FIXTURES = Path(__file__).parent / "fixtures" / "render"
SCHEMAS = Path(__file__).parents[1] / "schemas"
TODAY = date(2026, 11, 1)
LATER = date(2027, 1, 15)

CAPACITY = "gridtalk-2024-05-22-capacity-markets"
QUEUES = "gridtalk-2023-03-10-interconnection-queues"
STORAGE = "gridtalk-2024-07-01-storage-economics"
GAS = "gridtalk-2024-08-15-gas-basis"
NOT_SELECTED = "gridtalk-2024-09-01-not-selected"
PAPER = "doe2021scarcity"
UNMINED_PAPER = "smith2020pending"
REPORT = "examplelab-2025-queue-review"

CAPACITY_TITLE = "Grid Talk 2024-05-22 Capacity Markets Explained"
CAPACITY_TRANSCRIPT = f"{CAPACITY_TITLE} (Transcript)"
PAPER_TITLE = "Scarcity Pricing in Thin Markets Evidence From Auctions"


@pytest.fixture
def paths(tmp_path, monkeypatch) -> Paths:
    root = tmp_path / "kb"
    shutil.copytree(FIXTURES, root)
    shutil.copytree(SCHEMAS, root / "schemas")
    monkeypatch.setenv("KB_ROOT", str(root))
    return get_paths()


def render(paths, **options):
    options.setdefault("today", TODAY)
    return render_vault(paths, **options)


def episode_note(paths, title=CAPACITY_TITLE, show="Grid Talk"):
    return paths.lib_episodes / show / f"{title}.md"


def transcript_note(paths, title=CAPACITY_TRANSCRIPT, show="Grid Talk"):
    return paths.lib_transcripts / show / f"{title}.md"


def body_of(path) -> str:
    return read_note(path).body


def lines_of(path) -> list[str]:
    return body_of(path).splitlines()


def edit_mined(paths, change, source_id=CAPACITY, folder=None):
    path = (folder or paths.mined_episodes) / f"{source_id}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data), encoding="utf-8")


def edit_catalog(paths, change, show="gridtalk"):
    path = paths.catalog_episodes / f"{show}.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    change(rows)
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")


def edit_papers(paths, change):
    rows = [json.loads(line) for line in paths.catalog_papers.read_text("utf-8").splitlines()]
    change(rows)
    paths.catalog_papers.write_text("".join(json.dumps(row) + "\n" for row in rows), "utf-8")


def replace_transcript(paths, segments, episode_id=QUEUES, show="gridtalk"):
    write_model(
        paths.transcripts / show / f"{episode_id}.json",
        Transcript(
            episode_id=episode_id,
            source="publisher-web",
            fetched_at=datetime(2026, 11, 1, tzinfo=UTC),
            segments=segments,
        ),
    )


def queues_transcript(paths, segments):
    replace_transcript(paths, segments)
    render(paths)
    return lines_of(
        transcript_note(paths, "Grid Talk 2023-03-10 Interconnection Queues (Transcript)")
    )


def mine_queues(paths, at):
    """Turn the fixture extraction into one for the untimed episode, with one claim at `at`."""

    def change(data):
        empty = ("sections", "numbers", "mental_models", "predictions", "disagreements")
        data.update({field: [] for field in empty})
        data.update(episode_id=QUEUES, claims=[{**data["claims"][0], "at": at}], references=[])

    edit_mined(paths, change)
    (paths.mined_episodes / f"{CAPACITY}.json").rename(paths.mined_episodes / f"{QUEUES}.json")


def snapshot(paths) -> dict:
    return {path: path.read_bytes() for path in iter_notes(paths.vault)}


def stems(paths) -> list[str]:
    return sorted(path.stem for path in iter_notes(paths.vault))


# Transcript notes


def test_transcript_frontmatter(paths):
    render(paths)
    assert read_note(transcript_note(paths)).meta == {
        "type": "transcript",
        "title": CAPACITY_TRANSCRIPT,
        "show": "Grid Talk",
        "date": "2024-05-22",
        "episode": f"[[{CAPACITY_TITLE}]]",
        "transcript_source": "asr-parakeet",
        "engine": "parakeet-tdt-0.6b-v3",
        "word_count": 55,
        "episode_url": "https://example.com/ep/capacity",
        "status": "draft",
        "generated": True,
        "created": "2026-11-01",
        "updated": "2026-11-01",
    }


def test_transcript_links_back_to_the_episode_and_show_at_the_top(paths):
    render(paths)
    assert lines_of(transcript_note(paths))[0] == (
        f"Episode: [[{CAPACITY_TITLE}]] · Show: [[Grid Talk]]"
    )


def test_timed_paragraph_with_a_speaker(paths):
    render(paths)
    assert (
        "**[00:01:02]** **Ben Okafor:** The PJM capacity auction cleared at 270 dollars per "
        "megawatt day this year. That is a record for the region. ^t000102"
    ) in lines_of(transcript_note(paths))


def test_timed_paragraph_without_a_speaker_omits_the_speaker(paths):
    render(paths)
    note = transcript_note(paths, "Grid Talk 2024-08-15 Gas Basis (Transcript)")
    assert "**[00:00:05]** Basis is the gap between two gas prices. ^t000005" in lines_of(note)


def test_untimed_paragraph_with_a_speaker_omits_the_timestamp(paths):
    lines = queues_transcript(paths, [Segment(text="Hello there.", speaker="Ann Rivera")])
    assert "**Ann Rivera:** Hello there. ^p0001" in lines


def test_untimed_paragraph_with_no_speaker_is_text_and_block_id(paths):
    assert "Hello there. ^p0001" in queues_transcript(paths, [Segment(text="Hello there.")])


def test_paragraphs_are_separated_by_blank_lines(paths):
    segments = [Segment(text="One.", speaker="A"), Segment(text="Two.", speaker="B")]
    lines = queues_transcript(paths, segments)
    assert lines[1:] == ["", "**A:** One. ^p0001", "", "**B:** Two. ^p0002"]


def test_line_breaks_in_a_segment_keep_the_block_id_on_the_paragraph_line(paths):
    lines = queues_transcript(paths, [Segment(text="One\n\nparagraph\nonly.")])
    assert "One paragraph only. ^p0001" in lines


def test_transcript_with_no_engine_omits_the_key(paths):
    render(paths)
    note = transcript_note(paths, "Grid Talk 2023-03-10 Interconnection Queues (Transcript)")
    assert "engine" not in read_note(note).meta


def test_transcript_with_no_url_omits_the_key(paths):
    render(paths)
    note = transcript_note(paths, "Grid Talk 2023-03-10 Interconnection Queues (Transcript)")
    assert "episode_url" not in read_note(note).meta


@pytest.mark.parametrize(
    ("text", "line"),
    [
        ("Read [[Secret Note]] now.", r"Read \[\[Secret Note\]\] now. ^p0001"),
        ("Hide <!-- all of this.", r"Hide \<\!\-\- all of this. ^p0001"),
        ("Hide %% all of this.", r"Hide \%\% all of this. ^p0001"),
        ("# Not a heading.", r"\# Not a heading. ^p0001"),
        (">> Not a quote.", r"\>> Not a quote. ^p0001"),
        ("```not a fence", r"\```not a fence ^p0001"),
        ("~~~not a fence", r"\~~~not a fence ^p0001"),
        ("<pre>not a block", r"\<pre>not a block ^p0001"),
        ("Hide $$ all of this.", r"Hide \$\$ all of this. ^p0001"),
    ],
)
def test_source_text_cannot_act_as_markup(paths, text, line):
    assert line in queues_transcript(paths, [Segment(text=text)])


def test_a_fence_in_a_transcript_does_not_hide_later_blocks_from_lint(paths):
    # Unescaped, the fence would swallow the next paragraph along with its block ID.
    replace_transcript(
        paths, [Segment(text="```"), Segment(text="The cited paragraph.", speaker="Ben")]
    )
    mine_queues(paths, "p0002")
    render(paths)
    create_stubs(paths, from_mined=True, today=TODAY)
    assert [issue for issue in run_lint(paths).errors if issue.rule == "broken-anchor"] == []


def add_paper(paths, doc_id="evil2020x", **fields):
    row = {"id": doc_id, "kind": "paper", "title": "Evil Paper", "authors": [], **fields}
    with paths.catalog_papers.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row) + "\n")
    return paths.lib_papers / f"{row['title']}.md"


def broken_links(paths):
    return [issue for issue in run_lint(paths, today=TODAY).errors if "broken" in issue.rule]


def test_a_downloaded_author_cannot_hide_the_note(paths):
    note = add_paper(paths, authors=["<!-- Hidden", "Ann"], year=2020, abstract="About PJM.")
    render(paths)
    assert body_of(note).splitlines()[0] == r"\<\!\-\- Hidden, Ann (2020). *Evil Paper*."
    link_vault(paths)
    assert "[[PJM Interconnection|PJM]]" in body_of(note)


@pytest.mark.parametrize(
    "fields",
    [
        {"authors": ["[[Planted]]"]},
        {"venue": "[[Planted]]"},
        {"doi": "10.1000/[[Planted]]"},
        {"abstract": "[[Planted]]"},
        {"kind": "report", "venue": "[[Planted]]"},
    ],
)
def test_a_downloaded_field_cannot_plant_a_link_in_body_or_frontmatter(paths, fields):
    add_paper(paths, **fields)
    render(paths)
    create_stubs(paths, from_mined=True, today=TODAY)
    assert broken_links(paths) == []


def test_escaped_frontmatter_settles_after_one_render(paths):
    add_paper(paths, authors=["<!-- Hidden", "[[Planted]]"], venue="$$ math", doi="10.1/[[x]]")
    render(paths)
    assert render(paths, today=LATER).written == 0


def test_frontmatter_keeps_ordinary_author_and_venue_spellings(paths):
    render(paths)
    meta = read_note(paper_note(paths)).meta
    assert meta["authors"] == ["Jane Doe", "Omar Khan"]
    assert meta["venue"] == "Energy Journal"


@pytest.mark.parametrize("field", ["claims", "predictions"])
def test_a_verbatim_quote_cannot_act_as_markup(paths, field):
    text = "He said [[Fake Note]] <!-- on the record"
    edit_mined(paths, lambda data: data[field][0].update(quote=text))
    render(paths)
    assert r"  > He said \[\[Fake Note\]\] \<\!\-\- on the record" in lines_of(episode_note(paths))
    create_stubs(paths, from_mined=True, today=TODAY)
    assert broken_links(paths) == []


def test_a_quote_in_a_document_finding_cannot_act_as_markup(paths):
    def plant(data):
        data["findings"][0].update(quote="See [[Fake Note]] <!-- here")

    edit_mined(paths, plant, PAPER, paths.mined_papers)
    render(paths)
    assert r"  > See \[\[Fake Note\]\] \<\!\-\- here" in lines_of(paper_note(paths))


PLANTED = "[[Fake Note]]"


@pytest.mark.parametrize(
    "change",
    [
        pytest.param(lambda data: data["claims"][0].update(speaker=PLANTED), id="claim speaker"),
        pytest.param(lambda data: data["numbers"][0].update(speaker=PLANTED), id="number speaker"),
        pytest.param(lambda data: data["guests"][0].update(role=PLANTED), id="guest role"),
        pytest.param(lambda data: data["guests"][0].update(name=PLANTED), id="guest name"),
        pytest.param(lambda data: data["references"][0].update(title=PLANTED), id="title"),
        pytest.param(lambda data: data["references"][0].update(author=PLANTED), id="author"),
        pytest.param(lambda data: data["concepts"].append(PLANTED), id="concept"),
        pytest.param(
            lambda data: data["entities"].append({"name": PLANTED, "kind": "company"}), id="entity"
        ),
    ],
)
def test_a_name_copied_from_a_source_cannot_plant_a_link(paths, change):
    edit_mined(paths, change)
    render(paths)
    create_stubs(paths, from_mined=True, today=TODAY)
    assert broken_links(paths) == []


@pytest.mark.parametrize("line_end", ["\r", "\r\n"])
@pytest.mark.parametrize("opener", ["```", "~~~", "# Heading", "> Quote", "<pre>"])
def test_a_carriage_return_cannot_smuggle_a_line_opener(paths, line_end, opener):
    description = f"First line.{line_end}{opener}"
    edit_catalog(paths, lambda rows: rows[2].update(description=description))
    render(paths)
    body = body_of(episode_note(paths, "Grid Talk 2024-07-01 Storage Economics"))
    assert body.splitlines()[-1] == f"\\{opener}"


@pytest.mark.parametrize("separator", ["\x85", "\u2028", "\u2029", "\n"])
def test_a_line_separator_in_a_venue_settles_after_one_render(paths, separator):
    def change(rows):
        rows[0].update(venue=f"Energy Journal{separator}Special Issue{separator}")

    edit_papers(paths, change)
    render(paths)
    assert read_note(paper_note(paths)).meta["venue"] == "Energy Journal Special Issue"
    assert render(paths, today=LATER).written == 0


# Episode notes


def test_episode_frontmatter(paths):
    render(paths)
    assert read_note(episode_note(paths)).meta == {
        "type": "episode",
        "title": CAPACITY_TITLE,
        "show": "Grid Talk",
        "date": "2024-05-22",
        "duration_min": 20,
        "episode_url": "https://example.com/ep/capacity",
        "transcript": f"[[{CAPACITY_TRANSCRIPT}]]",
        "guests": ["Ben Okafor"],
        "pillars": ["capacity-adequacy", "regional-markets"],
        "tags": ["pillar/capacity-adequacy", "pillar/regional-markets"],
        "signal": 4,
        "sources": [f"[[{CAPACITY_TRANSCRIPT}]]"],
        "status": "draft",
        "generated": True,
        "created": "2026-11-01",
        "updated": "2026-11-01",
    }


def test_episode_opens_with_the_one_liner_as_a_quote(paths):
    render(paths)
    assert lines_of(episode_note(paths))[0] == (
        "> Why capacity prices jumped in PJM and who ends up paying for the increase."
    )


def test_episode_metadata_line_follows_the_quote(paths):
    render(paths)
    assert lines_of(episode_note(paths))[2] == (
        "[[Grid Talk]] · 2024-05-22 · Guests: [[Ben Okafor]] (Analyst, Example Research) · "
        f"[Listen](https://example.com/ep/capacity) · [[{CAPACITY_TRANSCRIPT}|Transcript]]"
    )


def test_a_guest_the_taxonomy_knows_links_to_the_canonical_note(paths):
    edit_mined(paths, lambda data: data["guests"][0].update(name="PJM", role=None, org=None))
    render(paths)
    assert "Guests: [[PJM Interconnection]] ·" in lines_of(episode_note(paths))[2]


def test_listen_falls_back_to_the_audio_url(paths):
    edit_catalog(paths, lambda rows: rows[0].pop("link"))
    render(paths)
    assert "[Listen](https://example.com/capacity.mp3)" in lines_of(episode_note(paths))[2]


@pytest.mark.parametrize("url", ["javascript:alert(1)", "file:///etc/passwd", "not a url"])
def test_a_link_that_is_not_http_is_dropped(paths, url):
    def change(rows):
        rows[0].update(link=url)
        rows[0].pop("audio_url")

    edit_catalog(paths, change)
    render(paths)
    assert "Listen" not in body_of(episode_note(paths))
    assert "episode_url" not in read_note(episode_note(paths)).meta


def test_parentheses_and_spaces_in_a_url_cannot_break_the_link(paths):
    edit_catalog(paths, lambda rows: rows[0].update(link="https://example.com/a b(c).mp3"))
    render(paths)
    assert "[Listen](https://example.com/a%20b%28c%29.mp3)" in lines_of(episode_note(paths))[2]


def test_sections_appear_in_the_specified_order(paths):
    render(paths)
    assert [line for line in lines_of(episode_note(paths)) if line.startswith("## ")] == [
        "## Summary",
        "## Why It Matters",
        "## Episode Map",
        "## Key Claims",
        "## Numbers",
        "## Mental Models",
        "## Predictions",
        "## Disagreements",
        "## Concepts",
        "## Entities",
        "## Referenced Sources",
        "## Open Questions",
    ]


@pytest.mark.parametrize(
    ("field", "heading"),
    [
        ("sections", "Episode Map"),
        ("claims", "Key Claims"),
        ("numbers", "Numbers"),
        ("mental_models", "Mental Models"),
        ("predictions", "Predictions"),
        ("disagreements", "Disagreements"),
        ("concepts", "Concepts"),
        ("entities", "Entities"),
        ("references", "Referenced Sources"),
        ("open_questions", "Open Questions"),
    ],
)
def test_an_empty_section_is_omitted(paths, field, heading):
    edit_mined(paths, lambda data: data.update({field: []}))
    render(paths)
    assert f"## {heading}" not in body_of(episode_note(paths))


def test_no_guests_leaves_the_guests_out_of_the_metadata_line(paths):
    edit_mined(paths, lambda data: data.update(guests=[]))
    render(paths)
    assert "Guests" not in body_of(episode_note(paths))
    assert "guests" not in read_note(episode_note(paths)).meta


def test_claim_cites_the_transcript_block_and_nests_the_quote(paths):
    render(paths)
    lines = lines_of(episode_note(paths))
    index = next(i for i, line in enumerate(lines) if line.startswith("- The latest PJM capacity"))
    assert f"[[{CAPACITY_TRANSCRIPT}#^t000102|Grid Talk 1:02]]" in lines[index]
    assert lines[index + 1] == (
        "  > The PJM capacity auction cleared at 270 dollars per megawatt day this year"
    )


def test_a_moment_copied_from_a_block_label_cites_that_block_not_the_one_before(paths):
    # Ben's paragraph starts at 62.5 seconds and shows as 00:01:02, which is 62.0. A mining
    # agent copies that label, so the citation must land on his block and not on the host's.
    render(paths)
    line = next(ln for ln in lines_of(episode_note(paths)) if ln.startswith("- The latest PJM"))
    assert "#^t000102|" in line
    assert "#^t000000|" not in line


def test_a_pipe_in_a_show_name_cannot_break_a_citation_label(paths):
    text = (paths.registry / "podcasts.yaml").read_text(encoding="utf-8")
    (paths.registry / "podcasts.yaml").write_text(
        text.replace("name: Grid Talk", "name: Grid | Talk"), encoding="utf-8"
    )
    render(paths)
    path = next(paths.lib_episodes.rglob("*Capacity Markets Explained.md"))
    assert "|Grid Talk 1:02]]" in body_of(path)


def test_a_claim_inside_a_paragraph_cites_the_block_that_contains_it(paths):
    edit_mined(paths, lambda data: data["claims"][0].update(at="00:01:50"))
    render(paths)
    assert f"[[{CAPACITY_TRANSCRIPT}#^t000102|Grid Talk 1:02]]" in body_of(episode_note(paths))


def test_every_claim_records_its_kind_speaker_and_confidence(paths):
    render(paths)
    line = next(ln for ln in lines_of(episode_note(paths)) if ln.startswith("- Retail customers"))
    assert line == (
        "- Retail customers ultimately pay for capacity price increases on their bills. "
        f"(Ben Okafor, [[{CAPACITY_TRANSCRIPT}#^t000240|Grid Talk 2:40]]; mechanism, "
        "medium confidence)"
    )


def test_a_claim_with_a_line_break_stays_one_list_item(paths):
    edit_mined(paths, lambda data: data["claims"][0].update(quote="first line\n\nsecond line"))
    render(paths)
    assert "  > first line second line" in lines_of(episode_note(paths))


def test_mining_with_no_transcript_cites_plain_time_not_a_broken_link(paths):
    (paths.transcripts / "gridtalk" / f"{CAPACITY}.json").unlink()
    render(paths)
    body = body_of(episode_note(paths))
    assert "(Transcript)" not in body
    assert "(Ben Okafor, Grid Talk 00:02:45; mechanism, medium confidence)" in body
    assert "transcript" not in read_note(episode_note(paths)).meta
    assert "sources" not in read_note(episode_note(paths)).meta


def test_a_transcript_removed_after_a_render_falls_back_to_plain_citations(paths):
    render(paths)
    (paths.transcripts / "gridtalk" / f"{CAPACITY}.json").unlink()
    result = render(paths, today=LATER)
    assert result.errors == []
    assert "(Ben Okafor, Grid Talk 00:02:45; mechanism, medium confidence)" in body_of(
        episode_note(paths)
    )


def test_untimed_transcripts_cite_paragraph_blocks(paths):
    mine_queues(paths, "p0002")
    render(paths)
    title = "Grid Talk 2023-03-10 Interconnection Queues"
    assert f"[[{title} (Transcript)#^p0002|Grid Talk ¶2]]" in body_of(episode_note(paths, title))


def test_episode_map_links_each_section_to_its_moment(paths):
    render(paths)
    assert (
        f"- [[{CAPACITY_TRANSCRIPT}#^t000102|1:02]] **The auction result:** "
        "Why the price jumped this year."
    ) in lines_of(episode_note(paths))


def split_row(row: str) -> list[str]:
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", row)[1:-1]]


def numbers_table(paths) -> list[str]:
    return [line for line in lines_of(episode_note(paths)) if line.startswith("|")]


def test_numbers_render_as_a_table(paths):
    render(paths)
    header, rule, row = numbers_table(paths)
    assert split_row(header) == ["Metric", "Value", "Unit", "As of", "Region", "Speaker", "Source"]
    assert set(rule) <= {"|", "-", " "}
    assert split_row(row) == [
        "PJM capacity clearing price",
        "270",
        "$/MW-day",
        "2024",
        "PJM",
        "Ben Okafor",
        f"[[{CAPACITY_TRANSCRIPT}#^t000102\\|Grid Talk 1:02]]",
    ]


def test_pipes_in_cells_are_escaped_and_a_wikilink_pipe_with_them(paths):
    edit_mined(paths, lambda data: data["numbers"][0].update(metric="Price | peak", unit="a|b|c"))
    render(paths)
    cells = split_row(numbers_table(paths)[2])
    assert cells[0] == "Price \\| peak"
    assert cells[2] == "a\\|b\\|c"
    assert len(cells) == 7


def test_a_pipe_already_escaped_is_not_escaped_twice(paths):
    edit_mined(paths, lambda data: data["numbers"][0].update(metric="a\\|b"))
    render(paths)
    assert split_row(numbers_table(paths)[2])[0] == "a\\|b"


def test_missing_number_fields_leave_blank_cells(paths):
    edit_mined(paths, lambda data: data["numbers"][0].update(unit=None, as_of=None, region=None))
    render(paths)
    assert split_row(numbers_table(paths)[2])[2:5] == ["", "", ""]


def test_a_line_break_in_a_cell_cannot_split_the_row(paths):
    edit_mined(paths, lambda data: data["numbers"][0].update(metric="two\nlines"))
    render(paths)
    assert split_row(numbers_table(paths)[2])[0] == "two lines"


def test_predictions_are_a_checkbox_list_with_the_deadline(paths):
    render(paths)
    lines = lines_of(episode_note(paths))
    index = next(i for i, line in enumerate(lines) if line.startswith("- [ ] "))
    assert lines[index] == (
        "- [ ] Data center demand will double by the end of 2030. **Deadline:** 2030. "
        f"(Ben Okafor, [[{CAPACITY_TRANSCRIPT}#^t000820|Grid Talk 8:20]])"
    )
    assert lines[index + 1] == "  > I think data center demand will double by the end of 2030"


def test_a_prediction_with_no_deadline_omits_it(paths):
    edit_mined(paths, lambda data: data["predictions"][0].update(deadline=None))
    render(paths)
    assert "**Deadline:**" not in body_of(episode_note(paths))


def test_disagreements_name_both_sides(paths):
    render(paths)
    assert (
        "- **Sloped demand curves:** A sloped curve does little to change investment. "
        "Against: Designers who say the curve drives entry. "
        f"(Ann Rivera, [[{CAPACITY_TRANSCRIPT}#^t000240|Grid Talk 2:40]])"
    ) in lines_of(episode_note(paths))


def test_mental_models_name_the_model(paths):
    render(paths)
    assert (
        "- **Missing money:** Energy revenues alone leave too little margin to pay for firm "
        f"capacity. (Ann Rivera, [[{CAPACITY_TRANSCRIPT}#^t000000|Grid Talk 0:00]])"
    ) in lines_of(episode_note(paths))


def concept_lines(paths) -> list[str]:
    text = body_of(episode_note(paths))
    return text.split("## Concepts\n\n")[1].split("\n\n")[0].splitlines()


def test_concepts_link_to_canonical_notes_through_aliases(paths):
    render(paths)
    assert concept_lines(paths) == ["- [[Capacity Market]]", "- [[Locational Marginal Pricing]]"]


def test_a_no_autolink_alias_still_resolves_when_named_outright(paths):
    edit_mined(paths, lambda data: data.update(concepts=["capacity"]))
    render(paths)
    assert concept_lines(paths) == ["- [[Capacity Market]]"]


def test_a_concept_resolves_the_way_the_validator_compares_names(paths):
    edit_mined(paths, lambda data: data.update(concepts=["Capacity-Market", "Nodal  Pricing"]))
    render(paths)
    assert concept_lines(paths) == ["- [[Capacity Market]]", "- [[Locational Marginal Pricing]]"]


def test_two_spellings_of_one_concept_list_it_once(paths):
    edit_mined(paths, lambda data: data.update(concepts=["LMP", "nodal pricing", "lmp"]))
    render(paths)
    assert concept_lines(paths) == ["- [[Locational Marginal Pricing]]"]


def test_an_unknown_concept_stays_plain_so_no_link_breaks(paths):
    edit_mined(paths, lambda data: data.update(concepts=["Heat Rate"]))
    render(paths)
    assert concept_lines(paths) == ["- Heat Rate"]


def test_a_name_of_pure_punctuation_resolves_to_nothing(paths):
    (paths.registry / "taxonomy.yaml").write_text(
        "concepts:\n  - name: Heat Rate\n    aliases: ['--']\n", encoding="utf-8"
    )
    edit_mined(paths, lambda data: data.update(concepts=["??"]))
    render(paths)
    assert concept_lines(paths) == ["- ??"]


def test_entities_link_when_known_and_keep_their_kind(paths):
    entities = [
        {"name": "PJM", "kind": "market"},
        {"name": "Acme Power", "kind": "company"},
    ]
    edit_mined(paths, lambda data: data.update(entities=entities))
    render(paths)
    section = body_of(episode_note(paths)).split("## Entities\n\n")[1].split("\n\n")[0]
    assert section.splitlines() == ["- [[PJM Interconnection]] (market)", "- Acme Power (company)"]


def test_a_reference_in_the_library_links_to_its_note(paths):
    reference = {
        "kind": "paper",
        "title": "Scarcity pricing in thin markets: evidence from auctions",
        "author": "Jane Doe",
        "at": "00:01:35",
    }
    edit_mined(paths, lambda data: data.update(references=[reference]))
    render(paths)
    assert (
        f"- [[{PAPER_TITLE}|Scarcity pricing in thin markets: evidence from auctions]], Jane Doe "
        f"(paper, [[{CAPACITY_TRANSCRIPT}#^t000102|Grid Talk 1:02]])"
    ) in lines_of(episode_note(paths))


def test_a_reference_outside_the_library_stays_plain(paths):
    render(paths)
    assert (
        f"- Auction Report (report, [[{CAPACITY_TRANSCRIPT}#^t000102|Grid Talk 1:02]])"
    ) in lines_of(episode_note(paths))


# Stub episode notes


def test_an_unmined_episode_is_a_seed_with_metadata_and_description(paths):
    render(paths)
    note = read_note(episode_note(paths, "Grid Talk 2024-07-01 Storage Economics"))
    assert note.meta == {
        "type": "episode",
        "title": "Grid Talk 2024-07-01 Storage Economics",
        "show": "Grid Talk",
        "date": "2024-07-01",
        "episode_url": "https://example.com/storage.mp3",
        "status": "seed",
        "generated": True,
        "created": "2026-11-01",
        "updated": "2026-11-01",
    }
    assert note.body == (
        "[[Grid Talk]] · 2024-07-01 · [Listen](https://example.com/storage.mp3)\n\n"
        "How batteries earn their keep."
    )


PREVIEW_NOTICE = "This is a free preview of a paid episode. To hear more, visit example.com"


def mark_preview(paths, title_word):
    def change(rows):
        for row in rows:
            if title_word in row["title"]:
                row["description"] = f"{PREVIEW_NOTICE}\n\n{row.get('description', '')}"

    edit_catalog(paths, change)


def test_a_free_preview_episode_says_its_transcript_is_partial(paths):
    mark_preview(paths, "Gas Basis")
    render(paths)
    title = "Grid Talk 2024-08-15 Gas Basis"
    note = read_note(episode_note(paths, title))
    assert note.meta["coverage"] == "free-preview"
    assert note.body.startswith(PREVIEW_WARNING)
    transcript = read_note(paths.lib_transcripts / "Grid Talk" / f"{title} (Transcript).md")
    assert transcript.meta["coverage"] == "free-preview"
    assert PREVIEW_WARNING in transcript.body


def test_a_mined_free_preview_keeps_the_warning_above_its_summary(paths):
    mark_preview(paths, "Capacity")
    render(paths)
    note = read_note(episode_note(paths))
    assert note.meta["coverage"] == "free-preview"
    assert note.body.startswith(PREVIEW_WARNING)


def give_capacity_a_placeholder_timeline(paths):
    """Columbia's shape: an hour of talk in one-second cues that end two minutes in."""
    cues = [
        Segment(start=i, end=i + 1, speaker="Ann Rivera", text=f"Paragraph {i} on capacity.")
        for i in range(120)
    ]
    replace_transcript(paths, cues, episode_id=CAPACITY)
    edit_catalog(
        paths,
        lambda rows: [row.update(duration_sec=3600) for row in rows if row["id"] == CAPACITY],
    )


def test_citations_into_a_placeholder_timeline_say_untimed(paths):
    give_capacity_a_placeholder_timeline(paths)
    render(paths)
    body = read_note(episode_note(paths)).body
    assert re.search(
        rf"\[\[{re.escape(CAPACITY_TRANSCRIPT)}#\^t\d{{6}}\|Grid Talk untimed\]\]", body
    )
    assert not re.search(r"\|Grid Talk \d+:\d\d\]\]", body)


def test_a_placeholder_timeline_transcript_shows_no_times(paths):
    give_capacity_a_placeholder_timeline(paths)
    render(paths)
    note = read_note(transcript_note(paths, CAPACITY_TRANSCRIPT))
    assert note.meta["timing"] == "placeholder"
    assert PLACEHOLDER_WARNING in note.body
    assert "**[" not in note.body
    assert re.search(r" \^t\d{6}$", note.body, re.MULTILINE)


def test_a_real_timeline_keeps_its_times(paths):
    render(paths)
    note = read_note(transcript_note(paths, CAPACITY_TRANSCRIPT))
    assert "timing" not in note.meta
    assert "|Grid Talk 1:02]]" in read_note(episode_note(paths)).body


def test_a_full_episode_carries_no_coverage_field(paths):
    render(paths)
    assert "coverage" not in read_note(episode_note(paths)).meta


def test_a_stub_with_a_transcript_links_it(paths):
    render(paths)
    title = "Grid Talk 2024-08-15 Gas Basis"
    note = read_note(episode_note(paths, title))
    assert note.meta["transcript"] == f"[[{title} (Transcript)]]"
    assert f"[[{title} (Transcript)|Transcript]]" in note.body
    assert note.meta["status"] == "seed"


def test_a_description_keeps_its_lines_and_cannot_act_as_markup(paths):
    description = "First line.\n## Sponsors\n> [[Fake]] line <!-- hide"
    edit_catalog(paths, lambda rows: rows[2].update(description=description))
    render(paths)
    body = body_of(episode_note(paths, "Grid Talk 2024-07-01 Storage Economics"))
    assert body.splitlines()[2:] == [
        "First line.",
        r"\## Sponsors",
        r"\> \[\[Fake\]\] line \<\!\-\- hide",
    ]


def test_notes_cover_selected_transcribed_and_mined_episodes_only(paths):
    render(paths)
    folder = paths.lib_episodes / "Grid Talk"
    assert sorted(path.stem for path in folder.glob("*.md")) == [
        "Grid Talk 2023-03-10 Interconnection Queues",  # transcribed, not selected
        CAPACITY_TITLE,  # mined and selected
        "Grid Talk 2024-07-01 Storage Economics",  # selected, nothing else
        "Grid Talk 2024-08-15 Gas Basis",  # transcribed, not selected
    ]


def test_a_mined_episode_gets_a_note_with_no_selection_entry_or_transcript(paths):
    source = paths.mined_episodes / f"{CAPACITY}.json"
    source.rename(paths.mined_episodes / f"{NOT_SELECTED}.json")
    render(paths)
    assert read_note(episode_note(paths, "Grid Talk 2024-09-01 Not Selected")).meta["signal"] == 4


def test_with_no_selection_yet_every_catalogued_episode_gets_a_note(paths):
    paths.selection.unlink()
    render(paths)
    assert episode_note(paths, "Grid Talk 2024-09-01 Not Selected").is_file()


# Show notes


def show_body(paths):
    return body_of(paths.lib_shows / "Grid Talk.md")


def test_show_frontmatter(paths):
    render(paths)
    assert read_note(paths.lib_shows / "Grid Talk.md").meta == {
        "type": "show",
        "title": "Grid Talk",
        "tier": "core",
        "hosts": ["Ann Rivera"],
        "publisher": "Example Media",
        "pillars": ["capacity-adequacy", "regional-markets"],
        "tags": ["pillar/capacity-adequacy", "pillar/regional-markets"],
        "status": "draft",
        "generated": True,
        "created": "2026-11-01",
        "updated": "2026-11-01",
    }


def test_show_sections(paths):
    render(paths)
    assert [line for line in show_body(paths).splitlines() if line.startswith("## ")] == [
        "## Focus",
        "## Perspective",
        "## Hosts",
        "## Links",
        "## Stats",
        "## Episodes",
    ]


def test_show_focus_perspective_and_hosts(paths):
    render(paths)
    body = show_body(paths)
    assert "## Focus\n\nHow the power system really works." in body
    assert "## Perspective\n\nA practitioner view, friendly to market design." in body
    assert "## Hosts\n\n- [[Ann Rivera]]" in body


def test_show_links_use_only_what_the_registry_holds(paths):
    render(paths)
    section = show_body(paths).split("## Links\n\n")[1].split("\n\n")[0]
    assert section.splitlines() == [
        "- [Website](https://example.com)",
        "- [RSS](https://example.com/feed.xml)",
        "- [Spotify](https://open.spotify.com/show/abc)",
        "- [Apple Podcasts](https://podcasts.apple.com/podcast/id123456)",
    ]


def test_show_stats_count_the_pipeline_stages(paths):
    render(paths)
    section = show_body(paths).split("## Stats\n\n")[1].split("\n\n")[0]
    assert section.splitlines() == [
        "- Catalogued episodes: 5",
        "- Episode notes: 4",
        "- Transcripts: 3",
        "- Mined episodes: 1",
    ]


def test_show_lists_episodes_with_notes_newest_first(paths):
    render(paths)
    assert show_body(paths).split("## Episodes\n\n")[1].splitlines() == [
        "- [[Grid Talk 2024-08-15 Gas Basis]]",
        "- [[Grid Talk 2024-07-01 Storage Economics]]",
        f"- [[{CAPACITY_TITLE}]]",
        "- [[Grid Talk 2023-03-10 Interconnection Queues]]",
    ]


def test_show_leaves_out_an_episode_whose_note_failed_to_render(paths):
    (paths.mined_episodes / f"{CAPACITY}.json").write_text("{broken", encoding="utf-8")
    render(paths)
    assert f"[[{CAPACITY_TITLE}]]" not in show_body(paths)
    assert "- Episode notes: 3" in show_body(paths)


def test_a_show_with_no_catalog_still_gets_a_note(paths):
    shutil.rmtree(paths.catalog_episodes)
    render(paths)
    body = show_body(paths)
    assert "## Episodes" not in body
    assert "- Catalogued episodes: 0" in body


def test_a_show_name_with_forbidden_characters_is_sanitized_for_title_and_folders(paths):
    render(paths)
    assert (paths.lib_shows / "Watt Age The Show.md").is_file()
    title = "Watt Age The Show 2024-01-02 First The Beginning"
    assert episode_note(paths, title, "Watt Age The Show").is_file()
    assert read_note(paths.lib_shows / "Watt Age The Show.md").meta["title"] == "Watt Age The Show"


# Papers and reports


def paper_note(paths):
    return paths.lib_papers / f"{PAPER_TITLE}.md"


def report_note(paths):
    return paths.lib_reports / "Queue Review.md"


def test_paper_frontmatter(paths):
    render(paths)
    assert read_note(paper_note(paths)).meta == {
        "type": "paper",
        "title": PAPER_TITLE,
        "authors": ["Jane Doe", "Omar Khan"],
        "year": 2021,
        "venue": "Energy Journal",
        "doi": "10.1000/thin(2021)4",
        "importance": "core",
        "fulltext": True,
        "pillars": ["wholesale-design"],
        "tags": ["pillar/wholesale-design"],
        "signal": 3,
        "status": "draft",
        "generated": True,
        "created": "2026-11-01",
        "updated": "2026-11-01",
    }


def test_paper_opens_with_the_citation_and_doi_link(paths):
    render(paths)
    lines = lines_of(paper_note(paths))
    assert lines[0] == (
        "Jane Doe, Omar Khan (2021). *Scarcity Pricing in Thin Markets: Evidence From Auctions*. "
        "Energy Journal."
    )
    assert lines[2] == "[doi:10.1000/thin(2021)4](https://doi.org/10.1000/thin%282021%294)"


def test_a_venue_ending_in_a_period_gets_no_second_one(paths):
    path = paths.catalog_papers
    path.write_text(
        path.read_text(encoding="utf-8").replace('"Energy Journal"', '"Energy J."'),
        encoding="utf-8",
    )
    render(paths)
    assert lines_of(paper_note(paths))[0].endswith("*. Energy J.")


def test_paper_sections_appear_in_the_specified_order(paths):
    render(paths)
    assert [line for line in lines_of(paper_note(paths)) if line.startswith("## ")] == [
        "## Summary",
        "## Question",
        "## Method",
        "## Findings",
        "## Mental Models",
        "## Limitations",
        "## Implications",
        "## Concepts",
    ]


def test_findings_give_the_page_and_nest_the_quote(paths):
    render(paths)
    lines = lines_of(paper_note(paths))
    index = lines.index("- Entry responds strongly to scarcity rents in thin markets. (p. 2)")
    assert lines[index + 1] == "  > entry responds strongly to scarcity rents"


def test_a_finding_with_no_page_or_quote_is_just_its_text(paths):
    render(paths)
    lines = lines_of(report_note(paths))
    index = lines.index("- The median wait from request to operation has doubled in a decade.")
    assert lines[index + 1] == ""


def test_paper_concepts_resolve_through_aliases(paths):
    render(paths)
    assert "## Concepts\n\n- [[Locational Marginal Pricing]]" in body_of(paper_note(paths))


def test_fulltext_reflects_the_mined_value(paths):
    render(paths)
    assert read_note(paper_note(paths)).meta["fulltext"] is True
    assert read_note(report_note(paths)).meta["fulltext"] is False


def test_fulltext_change_in_mining_reaches_the_note(paths):
    edit_mined(paths, lambda data: data.update(fulltext=False), PAPER, paths.mined_papers)
    render(paths)
    assert read_note(paper_note(paths)).meta["fulltext"] is False


def test_report_takes_its_publisher_and_metadata_from_the_registry(paths):
    render(paths)
    meta = read_note(report_note(paths)).meta
    assert meta["type"] == "report"
    assert meta["publisher"] == "Example Lab"
    assert meta["year"] == 2025
    assert meta["importance"] == "recent"
    assert meta["url"] == "https://example.org/queue-review"
    assert meta["pillars"] == ["transmission-interconnection"]


def test_a_report_in_the_catalog_alone_reads_its_publisher_from_venue(paths):
    (paths.registry / "reports.yaml").unlink()
    render(paths)
    meta = read_note(report_note(paths)).meta
    assert meta["publisher"] == "Example Lab"
    assert meta["importance"] == "supporting"


def test_report_citation_names_the_publisher(paths):
    render(paths)
    lines = lines_of(report_note(paths))
    assert lines[0] == "Example Lab (2025). *Queue Review*."
    assert lines[2] == "[Source](https://example.org/queue-review)"


def test_an_unmined_paper_is_a_seed_built_from_the_catalog_and_registry(paths):
    render(paths)
    note = read_note(paths.lib_papers / "A Paper Nobody Has Mined Yet.md")
    assert note.meta["status"] == "seed"
    assert note.meta["fulltext"] is False
    assert note.meta["importance"] == "supporting"
    assert note.body.splitlines() == [
        "Sam Smith (2020). *A Paper Nobody Has Mined Yet*.",
        "",
        "[Source](https://example.org/smith)",
        "",
        "## Why It Matters",
        "",
        "It frames the argument the later literature answers.",
        "",
        "## Abstract",
        "",
        r"An abstract with \[\[wiki\]\] syntax in it.",
    ]


def retitle_catalogued_paper(paths, title):
    path = paths.catalog_papers
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    rows[0]["title"] = title
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")


def test_the_note_title_follows_the_registry_so_evidence_citations_keep_resolving(paths):
    retitle_catalogued_paper(paths, "SCARCITY PRICING, AS OPENALEX SPELLS IT")
    render(paths)
    assert read_note(paper_note(paths)).meta["title"] == PAPER_TITLE


def test_the_citation_line_shows_the_catalog_title(paths):
    retitle_catalogued_paper(paths, "Scarcity Pricing, As OpenAlex Spells It")
    render(paths)
    assert "*Scarcity Pricing, As OpenAlex Spells It*" in lines_of(paper_note(paths))[0]


@pytest.mark.parametrize(
    "spelling",
    ["Scarcity Pricing, As OpenAlex Spells It", PAPER_TITLE],
)
def test_a_reference_finds_a_paper_under_either_spelling(paths, spelling):
    retitle_catalogued_paper(paths, "Scarcity Pricing, As OpenAlex Spells It")
    reference = {"kind": "paper", "title": spelling, "author": None, "at": "00:01:35"}
    edit_mined(paths, lambda data: data.update(references=[reference]))
    render(paths)
    assert f"- [[{PAPER_TITLE}|{spelling}]] (paper, " in body_of(episode_note(paths))


def test_a_null_in_the_catalog_does_not_erase_what_the_registry_knows(paths):
    path = paths.catalog_papers
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    rows[1]["year"] = None
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    render(paths)
    assert read_note(paths.lib_papers / "A Paper Nobody Has Mined Yet.md").meta["year"] == 2020


def test_a_doi_is_stored_bare_however_the_registry_spells_it(paths):
    paths.catalog_papers.unlink()
    text = (paths.registry / "papers.yaml").read_text(encoding="utf-8")
    (paths.registry / "papers.yaml").write_text(
        text.replace("year: 2021", "year: 2021\n    doi: https://doi.org/10.1000/ABC"),
        encoding="utf-8",
    )
    render(paths)
    assert read_note(paper_note(paths)).meta["doi"] == "10.1000/abc"
    assert "[doi:10.1000/abc](https://doi.org/10.1000/abc)" in lines_of(paper_note(paths))


def test_a_mined_document_outside_the_catalog_uses_the_registry(paths):
    paths.catalog_papers.unlink()
    render(paths)
    assert paper_note(paths).is_file()
    assert report_note(paths).is_file()
    assert not (paths.lib_papers / "A Paper Nobody Has Mined Yet.md").exists()


def test_a_mined_document_nobody_catalogued_is_an_error_not_a_crash(paths):
    (paths.mined_papers / "ghost.json").write_text("{}", encoding="utf-8")
    result = render(paths)
    assert [error.split(":")[0] for error in result.errors] == ["ghost"]
    assert paper_note(paths).is_file()


def test_a_paper_with_no_year_still_satisfies_the_schema(paths):
    path = paths.catalog_papers
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    rows[1]["year"] = None
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    text = (paths.registry / "papers.yaml").read_text(encoding="utf-8")
    (paths.registry / "papers.yaml").write_text(text.replace("year: 2020", ""), encoding="utf-8")
    render(paths)
    note = read_note(paths.lib_papers / "A Paper Nobody Has Mined Yet.md")
    assert note.meta["year"] is None
    assert note.body.startswith("Sam Smith. *A Paper Nobody Has Mined Yet*.")


# Books and datasets


def test_book_note(paths):
    render(paths)
    title = "Power System Economics Designing Markets for Electricity"
    note = read_note(paths.lib_books / f"{title}.md")
    assert note.meta == {
        "type": "book",
        "title": title,
        "authors": ["Steven Stoft"],
        "year": 2002,
        "publisher": "Wiley",
        "url": "https://example.org/stoft",
        "importance": "seminal",
        "pillars": ["wholesale-design"],
        "tags": ["pillar/wholesale-design"],
        "status": "seed",
        "generated": True,
        "created": "2026-11-01",
        "updated": "2026-11-01",
    }
    assert note.body.splitlines() == [
        "Steven Stoft (2002). *Power System Economics: Designing Markets for Electricity*. Wiley.",
        "",
        "[Source](https://example.org/stoft)",
        "",
        "## Why It Matters",
        "",
        "The standard text on electricity market design.",
    ]


def dataset_path(paths):
    return paths.lib_data_sources / "EIA-930 Hourly Grid Monitor.md"


def test_dataset_note(paths):
    render(paths)
    note = read_note(dataset_path(paths))
    assert note.meta == {
        "type": "dataset",
        "title": "EIA-930 Hourly Grid Monitor",
        "publisher": "EIA",
        "url": "https://example.gov/eia930",
        "access": "free",
        "pillars": ["data-analytics"],
        "tags": ["pillar/data-analytics"],
        "status": "seed",
        "generated": True,
        "created": "2026-11-01",
        "updated": "2026-11-01",
    }
    assert note.body.splitlines() == [
        "EIA (free).",
        "",
        "[Source](https://example.gov/eia930)",
        "",
        "## What It Holds",
        "",
        "Hourly demand and generation by balancing authority.",
    ]


def test_the_data_sources_file_may_also_use_a_key_named_after_it(paths):
    path = paths.registry / "data_sources.yaml"
    path.write_text(path.read_text("utf-8").replace("datasets:", "data_sources:"), "utf-8")
    assert render(paths).errors == []
    assert dataset_path(paths).is_file()


def test_a_dataset_may_also_give_a_cadence_and_a_reason(paths):
    (paths.registry / "data_sources.yaml").write_text(
        "datasets:\n  - name: Hourly\n    publisher: EIA\n    cadence: hourly\n"
        "    access: free\n    why: Shows the load.\n",
        "utf-8",
    )
    render(paths)
    note = read_note(paths.lib_data_sources / "Hourly.md")
    assert note.meta["cadence"] == "hourly"
    assert note.body.splitlines()[0] == "EIA (hourly, free)."
    assert note.body.splitlines()[2:] == ["## Why It Matters", "", "Shows the load."]


@pytest.mark.parametrize(
    ("file_name", "content"),
    [
        ("data_sources.yaml", "sources:\n  - name: Wrong Key\n"),
        ("books.yaml", "titles:\n  - title: Wrong Key\n"),
        ("books.yaml", "books: not a list\n"),
        ("books.yaml", "- title: A top-level list\n"),
        ("books.yaml", "books: [\n"),
    ],
)
def test_a_shelf_file_with_no_usable_list_is_reported_not_silently_empty(paths, file_name, content):
    (paths.registry / file_name).write_text(content, "utf-8")
    result = render(paths)
    assert [error.split(":")[0] for error in result.errors] == [file_name]


@pytest.mark.parametrize("content", ["", "books:\n", "books: []\n"])
def test_an_empty_shelf_is_fine(paths, content):
    (paths.registry / "books.yaml").write_text(content, "utf-8")
    assert render(paths).errors == []


# A repeated ID, as when the per-pillar shards are concatenated


REPEATED_BOOKS = """books:
  - id: stoft2002power
    title: Power System Economics
    pillars: [wholesale-design]
    why: The first reason.
  - id: stoft2002power
    title: Power System Economics
    pillars: [capacity-adequacy]
    why: The second reason.
"""
REPEATED_DATASETS = """datasets:
  - id: eia-930
    name: Hourly Grid Monitor
    what: The first description.
  - id: eia-930
    name: Hourly Grid Monitor
    what: The second description.
"""


@pytest.mark.parametrize(
    ("file_name", "content", "kind", "folder"),
    [
        ("books.yaml", REPEATED_BOOKS, "books", "Books"),
        ("data_sources.yaml", REPEATED_DATASETS, "datasets", "Data Sources"),
    ],
)
def test_a_repeated_id_keeps_the_first_entry_and_settles(paths, file_name, content, kind, folder):
    (paths.registry / file_name).write_text(content, "utf-8")
    first = render(paths, kinds=[kind])
    assert first.written == 1
    notes = list((paths.library / folder).glob("*.md"))
    assert len(notes) == 1
    assert "first" in body_of(notes[0]) and "second" not in body_of(notes[0])

    before = notes[0].read_bytes()
    second = render(paths, kinds=[kind], today=LATER)
    assert (second.written, second.unchanged) == (0, 1)
    assert notes[0].read_bytes() == before


def test_a_repeated_id_is_reported(paths):
    (paths.registry / "books.yaml").write_text(REPEATED_BOOKS, "utf-8")
    result = render(paths)
    assert [error.split(":")[0] for error in result.errors] == ["stoft2002power"]
    assert "books.yaml" in result.errors[0]


def test_a_repeated_paper_id_is_reported_too(paths):
    entries = (paths.registry / "papers.yaml").read_text("utf-8").split("\n", 1)[1]
    (paths.registry / "papers.yaml").write_text(f"papers:\n{entries}{entries}", "utf-8")
    result = render(paths)
    assert result.errors
    assert all("repeated" in error for error in result.errors)


def test_missing_book_and_dataset_registries_are_fine(paths):
    (paths.registry / "books.yaml").unlink()
    (paths.registry / "data_sources.yaml").unlink()
    assert render(paths).errors == []


def test_an_entry_with_no_title_is_reported_and_the_rest_render(paths):
    (paths.registry / "books.yaml").write_text(
        "books:\n  - id: nameless\n  - id: named\n    title: Named Book\n", encoding="utf-8"
    )
    result = render(paths)
    assert [error.split(":")[0] for error in result.errors] == ["nameless"]
    assert (paths.lib_books / "Named Book.md").is_file()


# Frontmatter


def test_every_note_satisfies_the_frontmatter_schema(paths):
    render(paths)
    validator = frontmatter_validator(paths)
    notes = list(iter_notes(paths.vault))
    assert len(notes) == 15
    for path in notes:
        assert list(validator.iter_errors(read_note(path).meta)) == [], path


def test_dates_are_iso_strings_after_yaml_parsing(paths):
    render(paths)
    meta = yaml.safe_load(episode_note(paths).read_text(encoding="utf-8").split("---")[1])
    assert meta["date"] == "2024-05-22"
    assert meta["created"] == "2026-11-01"


def test_generated_notes_carry_the_flag(paths):
    render(paths)
    assert all(read_note(path).meta["generated"] is True for path in iter_notes(paths.vault))


def test_title_matches_the_file_name_everywhere(paths):
    render(paths)
    for path in iter_notes(paths.vault):
        assert read_note(path).meta["title"] == path.stem


# Titles


def test_titles_persist_in_the_catalog(paths):
    render(paths)
    saved = json.loads((paths.catalog / "titles.json").read_text(encoding="utf-8"))
    assert saved[CAPACITY] == CAPACITY_TITLE
    assert saved[PAPER] == PAPER_TITLE
    assert saved["show:gridtalk"] == "Grid Talk"
    assert saved[f"transcript:{CAPACITY}"] == CAPACITY_TRANSCRIPT


def test_a_feed_title_edit_keeps_the_note_and_its_links(paths):
    render(paths)
    edit_catalog(paths, lambda rows: rows[0].update(title="A Rewritten Title"))
    render(paths)
    assert episode_note(paths).is_file()
    assert not list((paths.lib_episodes / "Grid Talk").glob("*Rewritten*"))


def test_a_show_rename_moves_nothing(paths):
    render(paths)
    before = set(stems(paths))
    text = (paths.registry / "podcasts.yaml").read_text(encoding="utf-8")
    (paths.registry / "podcasts.yaml").write_text(
        text.replace("name: Grid Talk", "name: Grid Chat"), encoding="utf-8"
    )
    render(paths)
    assert set(stems(paths)) == before
    assert read_note(episode_note(paths)).meta["show"] == "Grid Chat"


def test_a_taxonomy_name_is_reserved(paths):
    text = (paths.registry / "taxonomy.yaml").read_text(encoding="utf-8")
    (paths.registry / "taxonomy.yaml").write_text(
        text.replace("entities:", "entities:\n  - name: Grid Talk\n    kind: organization"),
        encoding="utf-8",
    )
    render(paths)
    assert (paths.lib_shows / "Grid Talk 2.md").is_file()
    assert not (paths.lib_shows / "Grid Talk.md").exists()
    assert (paths.lib_episodes / "Grid Talk 2" / f"{CAPACITY_TITLE}.md").is_file()


def test_a_sanitized_taxonomy_name_is_reserved(paths):
    (paths.registry / "taxonomy.yaml").write_text(
        "concepts:\n  - name: 'Grid/Talk'\n", encoding="utf-8"
    )
    render(paths)
    assert (paths.lib_shows / "Grid Talk 2.md").is_file()


def test_an_existing_note_title_is_reserved_and_left_alone(paths):
    mine = paths.insights / "Queue Review.md"
    mine.parent.mkdir(parents=True)
    mine.write_text("---\ntitle: Queue Review\n---\n\nHand written.\n", encoding="utf-8")
    render(paths)
    assert mine.read_text(encoding="utf-8").endswith("Hand written.\n")
    assert (paths.lib_reports / "Queue Review 2.md").is_file()


def test_the_existing_title_check_ignores_case(paths):
    mine = paths.insights / "queue REVIEW.md"
    mine.parent.mkdir(parents=True)
    mine.write_text("x\n", encoding="utf-8")
    render(paths)
    assert (paths.lib_reports / "Queue Review 2.md").is_file()


def test_a_hand_note_cannot_claim_a_transcript_title(paths):
    mine = paths.insights / f"{CAPACITY_TRANSCRIPT}.md"
    mine.parent.mkdir(parents=True)
    mine.write_text("x\n", encoding="utf-8")
    render(paths)
    assert transcript_note(paths, f"{CAPACITY_TRANSCRIPT} 2").is_file()
    assert f"[[{CAPACITY_TRANSCRIPT} 2#^t000102|Grid Talk 1:02]]" in body_of(episode_note(paths))


def test_two_episodes_with_one_sanitized_title_do_not_overwrite_each_other(paths):
    twin = {
        "id": "gridtalk-2024-05-22-capacity-markets-2",
        "show_id": "gridtalk",
        "guid": "guid-twin",
        "title": "Capacity Markets: Explained?",
        "date": "2024-05-22",
    }

    def add_twin(rows):
        rows.append(twin)

    edit_catalog(paths, add_twin)
    paths.selection.unlink()
    render(paths)
    assert episode_note(paths).is_file()
    assert episode_note(paths, f"{CAPACITY_TITLE} 2").is_file()
    assert read_note(episode_note(paths)).meta["signal"] == 4


def test_a_collision_on_the_longest_title_stays_within_the_name_limit(paths):
    title = " ".join(["Word"] * 30)
    entries = [{"id": "one", "title": title}, {"id": "two", "title": title}]
    (paths.registry / "books.yaml").write_text(yaml.safe_dump({"books": entries}), encoding="utf-8")
    render(paths, kinds=["books"])
    names = sorted(path.stem for path in paths.lib_books.glob("*.md"))
    assert len(names) == 2
    assert names[1] == f"{names[0]} 2"
    assert all(len(name) <= 120 for name in names)


def test_a_book_and_a_paper_with_one_id_keep_separate_notes(paths):
    (paths.registry / "books.yaml").write_text(
        f"books:\n  - id: {PAPER}\n    title: The Book\n", encoding="utf-8"
    )
    render(paths)
    assert (paths.lib_books / "The Book.md").is_file()
    assert paper_note(paths).is_file()


def test_a_note_deleted_by_hand_comes_back_under_its_own_title(paths):
    render(paths)
    episode_note(paths).unlink()
    render(paths)
    assert episode_note(paths).is_file()
    assert not any(stem.endswith(" 2") for stem in stems(paths))


def test_a_rerun_assigns_nothing_new(paths):
    render(paths)
    before = (paths.catalog / "titles.json").read_bytes()
    render(paths)
    assert (paths.catalog / "titles.json").read_bytes() == before


# Idempotence and determinism


def test_a_second_run_writes_nothing(paths):
    first = render(paths)
    assert first.written == 15
    before = snapshot(paths)
    times = {path: path.stat().st_mtime_ns for path in before}
    second = render(paths, today=LATER)
    assert (second.written, second.unchanged) == (0, 15)
    assert snapshot(paths) == before
    assert {path: path.stat().st_mtime_ns for path in before} == times


def test_rendering_is_deterministic_across_fresh_runs(paths, tmp_path, monkeypatch):
    render(paths)
    first = {path.relative_to(paths.vault): path.read_bytes() for path in iter_notes(paths.vault)}
    other = tmp_path / "other"
    shutil.copytree(FIXTURES, other)
    monkeypatch.setenv("KB_ROOT", str(other))
    second_paths = get_paths()
    render(second_paths)
    second = {
        path.relative_to(second_paths.vault): path.read_bytes()
        for path in iter_notes(second_paths.vault)
    }
    assert second == first


def test_catalog_order_does_not_change_the_output(paths, tmp_path, monkeypatch):
    render(paths)
    first = (paths.catalog / "titles.json").read_bytes()
    other = tmp_path / "other"
    shutil.copytree(FIXTURES, other)
    monkeypatch.setenv("KB_ROOT", str(other))
    second_paths = get_paths()
    edit_catalog(second_paths, lambda rows: rows.reverse())
    render(second_paths)
    assert (second_paths.catalog / "titles.json").read_bytes() == first


def test_a_change_keeps_created_and_moves_updated(paths):
    render(paths)
    edit_mined(paths, lambda data: data.update(signal=5))
    result = render(paths, today=LATER)
    meta = read_note(episode_note(paths)).meta
    assert (meta["created"], meta["updated"]) == ("2026-11-01", "2027-01-15")
    assert meta["signal"] == 5
    assert result.written == 1


def test_a_body_change_alone_counts_as_a_change(paths):
    render(paths)
    edit_mined(paths, lambda data: data.update(open_questions=["A brand new question here."]))
    assert render(paths, today=LATER).written == 1
    assert "A brand new question here." in body_of(episode_note(paths))


def test_a_metadata_change_alone_counts_as_a_change(paths):
    render(paths)
    edit_mined(paths, lambda data: data.update(pillars=["generation"]))
    assert render(paths, today=LATER).written == 1


def test_unrelated_notes_keep_their_updated_date(paths):
    render(paths)
    edit_mined(paths, lambda data: data.update(signal=5))
    render(paths, today=LATER)
    assert read_note(paper_note(paths)).meta["updated"] == "2026-11-01"


def test_an_unquoted_yaml_date_is_kept_as_an_iso_string(paths):
    render(paths)
    path = episode_note(paths)
    path.write_text(
        path.read_text(encoding="utf-8").replace("created: '2026-11-01'", "created: 2026-10-05"),
        encoding="utf-8",
    )
    edit_mined(paths, lambda data: data.update(signal=5))
    render(paths, today=LATER)
    assert read_note(path).meta["created"] == "2026-10-05"


@pytest.mark.parametrize("line", ["created: not a date", "created: 2026-10-05 12:00:00"])
def test_a_bad_or_timed_created_value_cannot_break_the_schema(paths, line):
    render(paths)
    path = episode_note(paths)
    path.write_text(
        path.read_text(encoding="utf-8").replace("created: '2026-11-01'", line), encoding="utf-8"
    )
    edit_mined(paths, lambda data: data.update(signal=5))
    render(paths, today=LATER)
    assert list(frontmatter_validator(paths).iter_errors(read_note(path).meta)) == []


def test_carriage_returns_in_source_text_do_not_rewrite_the_note_every_run(paths):
    edit_catalog(paths, lambda rows: rows[2].update(description="One\r\nTwo\rThree"))
    render(paths)
    assert render(paths, today=LATER).written == 0


def test_hand_edits_to_a_generated_note_are_overwritten(paths):
    render(paths)
    path = episode_note(paths)
    path.write_text(path.read_text(encoding="utf-8") + "\nHand edit.\n", encoding="utf-8")
    render(paths)
    assert "Hand edit." not in path.read_text(encoding="utf-8")


def test_a_note_render_does_not_own_is_never_overwritten(paths):
    render(paths)
    path = episode_note(paths)
    text = "---\ntitle: Mine\n---\n\nKeep me.\n"
    path.write_text(text, encoding="utf-8")
    result = render(paths)
    assert path.read_text(encoding="utf-8") == text
    assert [error.split(":")[0] for error in result.errors] == [CAPACITY]


# Render and link together


def link_vault(paths):
    index = build_alias_index(load_taxonomy(paths))
    return sum(link_note(note, index) for note in notes_to_link(paths))


def test_render_leaves_notes_kb_link_has_linked_alone(paths):
    render(paths)
    assert link_vault(paths) > 0
    linked = snapshot(paths)
    assert "[[PJM Interconnection|PJM]]" in body_of(episode_note(paths))
    result = render(paths, today=LATER)
    assert (result.written, result.unchanged) == (0, 15)
    assert snapshot(paths) == linked


def test_link_after_render_after_link_is_a_fixed_point(paths):
    render(paths)
    link_vault(paths)
    render(paths, today=LATER)
    assert link_vault(paths) == 0


def test_a_source_change_replaces_a_linked_note_and_link_restores_the_links(paths):
    render(paths)
    link_vault(paths)
    edit_mined(paths, lambda data: data.update(open_questions=["A brand new question here."]))
    assert render(paths, today=LATER).written == 1
    assert link_vault(paths) > 0
    body = body_of(episode_note(paths))
    assert "A brand new question here." in body
    assert "[[PJM Interconnection|PJM]]" in body


def test_transcripts_are_rendered_exactly_and_never_autolinked(paths):
    render(paths)
    link_vault(paths)
    body = body_of(transcript_note(paths))
    assert "[[PJM" not in body
    assert "The PJM capacity auction" in body


def test_render_restores_a_transcript_that_was_autolinked_by_mistake(paths):
    render(paths)
    index = build_alias_index(load_taxonomy(paths))
    link_note(transcript_note(paths), index)
    assert "[[PJM" in body_of(transcript_note(paths))
    render(paths)
    assert "[[PJM" not in body_of(transcript_note(paths))


def test_a_fresh_vault_passes_lint_after_render_stubs_and_link(paths):
    render(paths)
    create_stubs(paths, from_mined=True, today=TODAY)
    link_vault(paths)
    assert run_lint(paths, today=TODAY).errors == []


def test_a_guest_in_nfd_links_to_the_seed_stubs_creates(paths):
    name = unicodedata.normalize("NFD", "José García")
    edit_mined(paths, lambda data: data["guests"][0].update(name=name))
    render(paths)
    create_stubs(paths, from_mined=True, today=TODAY)
    assert f"[[{unicodedata.normalize('NFC', name)}]]" in body_of(episode_note(paths))
    assert broken_links(paths) == []


def test_a_generated_table_stays_valid_after_autolinking(paths):
    render(paths)
    link_vault(paths)
    assert all(len(split_row(row)) == 7 for row in numbers_table(paths))
    assert "[[PJM Interconnection\\|PJM]]" in numbers_table(paths)[2]


# Interrupted and failing runs


def test_titles_are_saved_before_any_note_is_written(paths, monkeypatch):
    saved_at_first_write = []
    real_write = writer_module.write_note

    def spy(path, meta, body):
        saved_at_first_write.append((paths.catalog / "titles.json").exists())
        real_write(path, meta, body)

    monkeypatch.setattr(writer_module, "write_note", spy)
    render(paths)
    assert saved_at_first_write[0] is True


def test_a_killed_run_resumes_with_the_same_titles(paths, monkeypatch):
    real_write = writer_module.write_note
    written = []

    def die_after_five(path, meta, body):
        if len(written) == 5:
            raise KeyboardInterrupt
        written.append(path)
        real_write(path, meta, body)

    monkeypatch.setattr(writer_module, "write_note", die_after_five)
    with pytest.raises(KeyboardInterrupt):
        render(paths)
    monkeypatch.setattr(writer_module, "write_note", real_write)

    result = render(paths)
    assert (result.written, result.unchanged, result.errors) == (10, 5, [])
    assert not any(stem.endswith(" 2") for stem in stems(paths))
    assert len(stems(paths)) == 15


@pytest.mark.parametrize("content", ["{broken", "[]", "null", "{}", '{"episode_id": "x"}'])
def test_a_bad_extraction_keeps_the_finished_note_and_the_batch_continues(paths, content):
    render(paths)
    before = episode_note(paths).read_bytes()
    (paths.mined_episodes / f"{CAPACITY}.json").write_text(content, encoding="utf-8")
    result = render(paths)
    assert episode_note(paths).read_bytes() == before
    assert [error.split(":")[0] for error in result.errors] == [CAPACITY]
    assert result.unchanged == 14


def test_a_bad_extraction_on_a_new_episode_writes_no_stub(paths):
    (paths.mined_episodes / f"{CAPACITY}.json").write_text("{broken", encoding="utf-8")
    result = render(paths)
    assert not episode_note(paths).exists()
    assert result.written == 14


def test_a_bad_transcript_fails_that_item_alone(paths):
    (paths.transcripts / "gridtalk" / f"{CAPACITY}.json").write_text("{broken", encoding="utf-8")
    result = render(paths)
    assert not transcript_note(paths).exists()
    assert not episode_note(paths).exists()
    assert len(result.errors) == 2
    assert result.written == 13


def test_a_bad_paper_extraction_fails_that_item_alone(paths):
    (paths.mined_papers / f"{PAPER}.json").write_text("{broken", encoding="utf-8")
    result = render(paths)
    assert not paper_note(paths).exists()
    assert [error.split(":")[0] for error in result.errors] == [PAPER]
    assert result.written == 14


def test_a_malformed_timestamp_is_cited_as_plain_text_with_no_link_to_break(paths):
    edit_mined(paths, lambda data: data["claims"][0].update(at="soon"))
    assert render(paths).errors == []
    assert "(Ben Okafor, Grid Talk soon; number, high confidence)" in body_of(episode_note(paths))


def test_a_bad_catalog_file_fails_that_show_alone(paths):
    (paths.catalog_episodes / "watt-age.jsonl").write_text("{broken\n", encoding="utf-8")
    result = render(paths)
    assert [error.split(":")[0] for error in result.errors] == ["watt-age.jsonl line 1"]
    assert episode_note(paths).is_file()


def test_a_bad_papers_catalog_is_reported_and_mined_documents_still_render(paths):
    paths.catalog_papers.write_text("{broken\n", encoding="utf-8")
    result = render(paths)
    assert [error.split(":")[0] for error in result.errors] == ["papers.jsonl line 1"]
    assert paper_note(paths).is_file()


def append_line(path, line: bytes):
    with path.open("ab") as stream:
        stream.write(line + b"\n")


BAD_LINES = [b"{truncated", b"null", b"[]", b'{"id": "x"}', b'{"id": ["x"]}', b"\xff\xfe"]


@pytest.mark.parametrize("line", BAD_LINES)
def test_a_bad_catalog_line_costs_that_line_and_leaves_the_show_note_alone(paths, line):
    render(paths)
    before = snapshot(paths)
    append_line(paths.catalog_episodes / "gridtalk.jsonl", line)
    result = render(paths, today=LATER)
    assert [error.split(":")[0] for error in result.errors] == ["gridtalk.jsonl line 6"]
    assert (result.written, result.unchanged) == (0, 15)
    assert snapshot(paths) == before


def test_an_error_names_the_field_and_stays_short(paths):
    append_line(paths.catalog_episodes / "gridtalk.jsonl", b'{"id": "x"}')
    result = render(paths)
    assert result.errors == ["gridtalk.jsonl line 6: show_id: Field required"]


def test_a_catalog_row_gone_bad_keeps_the_show_note_it_was_listed_in(paths):
    render(paths)
    show_note = paths.lib_shows / "Grid Talk.md"
    before = show_note.read_bytes()
    path = paths.catalog_episodes / "gridtalk.jsonl"
    lines = path.read_text("utf-8").splitlines()
    path.write_text("\n".join(["{truncated", *lines[1:]]) + "\n", "utf-8")
    result = render(paths, today=LATER)
    assert show_note.read_bytes() == before
    assert (result.written, len(result.errors)) == (0, 1)


def test_a_repaired_catalog_brings_the_held_back_show_note_up_to_date(paths):
    render(paths)
    path = paths.catalog_episodes / "gridtalk.jsonl"
    lines = path.read_text("utf-8").splitlines(keepends=True)
    path.write_text("".join([*lines[:-1], "{truncated\n"]), "utf-8")
    render(paths, today=LATER)
    assert "Catalogued episodes: 5" in body_of(paths.lib_shows / "Grid Talk.md")
    path.write_text("".join(lines[:-1]), "utf-8")
    render(paths, today=LATER)
    assert "Catalogued episodes: 4" in body_of(paths.lib_shows / "Grid Talk.md")


def test_a_show_with_a_bad_catalog_line_still_gets_a_first_note(paths):
    append_line(paths.catalog_episodes / "gridtalk.jsonl", b"{truncated")
    render(paths)
    assert (paths.lib_shows / "Grid Talk.md").is_file()


@pytest.mark.parametrize("line", BAD_LINES)
def test_a_bad_papers_line_leaves_good_documents_intact(paths, line):
    render(paths)
    before = snapshot(paths)
    append_line(paths.catalog_papers, line)
    result = render(paths, today=LATER)
    assert [error.split(":")[0] for error in result.errors] == ["papers.jsonl line 4"]
    assert snapshot(paths) == before


def test_a_papers_row_gone_bad_cannot_strip_a_mined_note(paths):
    render(paths)
    before = paper_note(paths).read_bytes()
    lines = paths.catalog_papers.read_text("utf-8").splitlines()
    paths.catalog_papers.write_text("\n".join(["{truncated", *lines[1:]]) + "\n", "utf-8")
    result = render(paths, today=LATER)
    assert paper_note(paths).read_bytes() == before
    assert len(result.errors) == 1


def test_an_unreadable_papers_catalog_cannot_strip_a_mined_note(paths):
    render(paths)
    before = paper_note(paths).read_bytes()
    paths.catalog_papers.unlink()
    paths.catalog_papers.mkdir()
    result = render(paths, today=LATER)
    assert paper_note(paths).read_bytes() == before
    assert [error.split(":")[0] for error in result.errors] == ["papers.jsonl"]


def test_a_missing_papers_catalog_is_no_error(paths):
    paths.catalog_papers.unlink()
    assert render(paths).errors == []
    assert paper_note(paths).is_file()


@pytest.mark.parametrize(
    "line", [b"null", b"[]", b"{}", b'{"episode_id": ["x"]}', b'{"episode_id": 5}', b"{truncated"]
)
def test_a_bad_selection_row_costs_that_row(paths, line):
    append_line(paths.selection, line)
    result = render(paths)
    assert [error.split(":")[0] for error in result.errors] == ["selection.jsonl line 4"]
    assert len(stems(paths)) == 15


def test_a_selection_row_may_hold_just_the_episode(paths):
    append_line(paths.selection, json.dumps({"episode_id": NOT_SELECTED}).encode())
    assert render(paths).errors == []
    assert len(stems(paths)) == 16


@pytest.mark.parametrize(
    "entry",
    ["'Just a title'", "5", "null", "[1, 2]", "{id: x}", "{id: x, title: 1984}", "{title: [a]}"],
)
@pytest.mark.parametrize("file_name", ["books.yaml", "data_sources.yaml"])
def test_a_wrong_shaped_shelf_entry_costs_that_entry(paths, file_name, entry):
    path = paths.registry / file_name
    path.write_text(path.read_text("utf-8") + f"  - {entry}\n", "utf-8")
    result = render(paths)
    assert len(result.errors) == 1
    assert len(stems(paths)) == 15


@pytest.mark.parametrize("entry", ["'Just a title'", "{id: x}", "{id: x, title: T, year: soon}"])
@pytest.mark.parametrize("file_name", ["papers.yaml", "reports.yaml"])
def test_a_wrong_shaped_document_entry_costs_that_entry(paths, file_name, entry):
    path = paths.registry / file_name
    path.write_text(path.read_text("utf-8") + f"  - {entry}\n", "utf-8")
    result = render(paths)
    assert len(result.errors) == 1
    assert len(stems(paths)) == 15


@pytest.mark.parametrize("content", ["papers: [\n", "papers: not a list\n"])
def test_a_broken_paper_registry_cannot_strip_a_finished_note(paths, content):
    render(paths)
    before = paper_note(paths).read_bytes()
    (paths.registry / "papers.yaml").write_text(content, "utf-8")
    result = render(paths, today=LATER)
    assert paper_note(paths).read_bytes() == before
    assert [error.split(":")[0] for error in result.errors] == ["papers.yaml"]


def test_a_wrong_shaped_show_entry_costs_that_show(paths):
    path = paths.registry / "podcasts.yaml"
    path.write_text(path.read_text("utf-8") + "  - Just a name\n", "utf-8")
    result = render(paths)
    assert len(result.errors) == 1
    assert episode_note(paths).is_file()


def test_a_broken_taxonomy_stops_the_run_before_any_note_is_touched(paths):
    render(paths)
    before = snapshot(paths)
    (paths.registry / "taxonomy.yaml").write_text("concepts:\n  - aliases: [x]\n", "utf-8")
    with pytest.raises(ValueError, match="name"):
        render(paths, today=LATER)
    assert snapshot(paths) == before


def test_an_unknown_show_is_reported_once_however_many_episodes_it_has(paths):
    def move_two(rows):
        rows[0].update(show_id="gone")
        rows[2].update(show_id="gone")

    edit_catalog(paths, move_two)
    assert render(paths).errors == ["gone: show is not in the registry, episodes skipped: 2"]


def test_error_lines_stay_on_one_line(paths):
    (paths.mined_episodes / f"{CAPACITY}.json").write_text("{broken\n\n", encoding="utf-8")
    edit_catalog(paths, lambda rows: rows[0].update(date="not a date"))
    result = render(paths)
    assert result.errors
    assert all("\n" not in error for error in result.errors)


# Scope


def test_kinds_select_what_is_rendered(paths):
    render(paths, kinds=["papers"])
    assert paper_note(paths).is_file()
    assert not report_note(paths).exists()
    assert not (paths.lib_shows / "Grid Talk.md").exists()


def test_every_kind_can_be_rendered_alone(paths):
    for kind in KINDS:
        assert render(paths, kinds=[kind]).errors == []
    assert len(stems(paths)) == 15


def test_a_single_kind_still_links_titles_for_the_rest(paths):
    render(paths, kinds=["episodes"])
    assert f"[[{CAPACITY_TRANSCRIPT}|Transcript]]" in body_of(episode_note(paths))
    render(paths, kinds=["transcripts"])
    assert transcript_note(paths).is_file()
    assert not any(stem.endswith(" 2") for stem in stems(paths))


def test_show_ids_limit_the_podcast_kinds(paths):
    render(paths, show_ids=["watt-age"], kinds=["transcripts", "episodes", "shows"])
    assert (paths.lib_shows / "Watt Age The Show.md").is_file()
    assert not (paths.lib_shows / "Grid Talk.md").exists()
    assert not episode_note(paths).exists()


# CLI


def run_cli(*args):
    parent = typer.Typer()
    parent.callback()(lambda: None)
    parent.add_typer(render_command.app, name=render_command.NAME)
    return CliRunner().invoke(parent, ["render", "run", *args])


def test_cli_prints_a_one_line_summary(paths):
    result = run_cli()
    assert result.exit_code == 0
    assert result.output.splitlines() == ["render: 15 written, 0 unchanged, 0 errors"]


def test_cli_only_takes_a_comma_list(paths):
    result = run_cli("--only", "books,datasets")
    assert result.output.splitlines() == ["render: 2 written, 0 unchanged, 0 errors"]
    assert sorted(stems(paths)) == [
        "EIA-930 Hourly Grid Monitor",
        "Power System Economics Designing Markets for Electricity",
    ]


def test_cli_rejects_an_unknown_kind(paths):
    result = run_cli("--only", "papers,nonsense")
    assert result.exit_code == 2
    assert "nonsense" in result.output
    assert stems(paths) == []


def test_cli_show_is_repeatable_and_limits_to_podcast_notes(paths):
    result = run_cli("--show", "gridtalk", "--show", "watt-age")
    assert result.exit_code == 0
    assert not paper_note(paths).exists()
    assert (paths.lib_shows / "Grid Talk.md").is_file()
    assert (paths.lib_shows / "Watt Age The Show.md").is_file()


def test_cli_show_with_an_explicit_only_keeps_both(paths):
    run_cli("--show", "gridtalk", "--only", "shows,papers")
    assert (paths.lib_shows / "Grid Talk.md").is_file()
    assert not (paths.lib_shows / "Watt Age The Show.md").exists()
    assert paper_note(paths).is_file()


def test_cli_rejects_an_unknown_show(paths):
    result = run_cli("--show", "nobody")
    assert result.exit_code == 2
    assert "nobody" in result.output
    assert stems(paths) == []


def add_bad_show(paths):
    registry = paths.registry / "podcasts.yaml"
    data = yaml.safe_load(registry.read_text(encoding="utf-8"))
    data["shows"].append({"id": "broken", "name": "Broken Show", "tier": "nonsense"})
    registry.write_text(yaml.safe_dump(data), encoding="utf-8")


def error_lines(result) -> list[str]:
    return [line for line in result.output.splitlines() if line.startswith("error: ")]


def test_cli_show_reports_a_bad_registry_entry_as_the_full_run_does(paths):
    add_bad_show(paths)

    limited = run_cli("--show", "gridtalk")
    full = run_cli()

    assert limited.exit_code == full.exit_code == 1
    assert isinstance(limited.exception, SystemExit)
    assert len(error_lines(limited)) == 1
    assert error_lines(limited) == error_lines(full)
    assert (paths.lib_shows / "Grid Talk.md").is_file()


def test_cli_show_naming_the_bad_entry_is_not_called_unknown(paths):
    add_bad_show(paths)

    result = run_cli("--show", "broken")

    assert result.exit_code == 1
    assert [line.split(":")[1].strip() for line in error_lines(result)] == ["broken"]
    assert "unknown show" not in result.output


@pytest.mark.parametrize(
    "text",
    ["shows: [", "shows: 7", "- a list\n- of strings\n", "shows:\n  - 7\n", "shows:\n  - id: x\n"],
    ids=["bad-yaml", "not-a-list", "no-mapping", "entry-not-a-mapping", "entry-with-no-name"],
)
def test_cli_show_reports_an_unusable_registry_as_the_full_run_does(paths, text):
    (paths.registry / "podcasts.yaml").write_text(text, encoding="utf-8")

    limited = run_cli("--show", "gridtalk")

    assert limited.exit_code == 1
    assert isinstance(limited.exception, SystemExit)
    assert error_lines(limited) == error_lines(run_cli())
    assert "unknown show" not in limited.output


def test_a_render_of_an_unknown_show_is_refused_before_anything_is_written(paths):
    with pytest.raises(UnknownShow, match="nobody"):
        render(paths, show_ids=["gridtalk", "nobody"])
    assert stems(paths) == []


def test_a_title_with_a_reference_too_long_for_int_costs_no_run(paths):
    catalog = paths.catalog_episodes / "gridtalk.jsonl"
    rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
    rows[0]["title"] = f"Grid &#{'9' * 5000}; news"
    catalog.write_text("".join(f"{json.dumps(row)}\n" for row in rows), encoding="utf-8")

    assert run_cli().exit_code == 0


def test_cli_reports_each_error_and_exits_nonzero(paths):
    (paths.mined_episodes / f"{CAPACITY}.json").write_text("{broken", encoding="utf-8")
    result = run_cli()
    lines = result.output.splitlines()
    assert result.exit_code == 1
    assert lines[0].startswith(f"error: {CAPACITY}: ")
    assert lines[-1] == "render: 14 written, 0 unchanged, 1 errors"


def test_cli_is_registered_with_the_main_app():
    from kb.cli import app

    result = CliRunner().invoke(app, ["render", "run", "--help"])
    assert result.exit_code == 0
    # Typer forces colour under GitHub Actions, which splits the flag across escape codes.
    assert "--only" in re.sub(r"\x1b\[[0-9;]*m", "", result.output)


def test_resolver_curated_citation_keeps_stable_note_and_source_version_caveat(paths):
    import httpx

    from kb import papers

    registry_path = paths.registry / "papers.yaml"
    raw = yaml.safe_load(registry_path.read_text())
    entry = next(row for row in raw["papers"] if row["id"] == PAPER)
    entry.update(
        prefer_registry_metadata=True,
        authors=["Correct Author"],
        year=2005,
        venue="Correct Journal",
        doi="10.1/correct",
    )
    registry_path.write_text(yaml.safe_dump(raw))
    edit_papers(
        paths,
        lambda rows: rows[0].update(
            title="WRONG PROVIDER TITLE",
            authors=["Wrong Author Z"],
            year=2003,
            venue="Wrong Venue",
            doi="10.1/wrong",
        ),
    )
    caveat = "Full text is the February 2003 working paper; the 2005 article was not checked."
    edit_mined(
        paths, lambda row: row.update(method=caveat), source_id=PAPER, folder=paths.mined_papers
    )
    original_mined = (paths.mined_papers / f"{PAPER}.json").read_bytes()
    with httpx.Client(
        transport=httpx.MockTransport(lambda request: pytest.fail(str(request.url)))
    ) as client:
        papers.resolve_all(client, source_id=PAPER)
    result = render(paths)
    assert not result.errors
    note = read_note(paper_note(paths))
    assert note.meta["title"] == PAPER_TITLE
    assert note.meta["year"] == 2005
    assert note.body.splitlines()[0] == (
        "Correct Author (2005). *Scarcity Pricing in Thin Markets: Evidence From Auctions*. "
        "Correct Journal."
    )
    assert "[doi:10.1/correct](https://doi.org/10.1/correct)" in note.body
    assert caveat in note.body
    assert (paths.mined_papers / f"{PAPER}.json").read_bytes() == original_mined
