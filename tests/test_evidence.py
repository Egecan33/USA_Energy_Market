"""Tests for evidence retrieval: matching, filters, ordering and citations."""

import json
import shutil
from datetime import date
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from kb.commands import evidence as evidence_command
from kb.config import get_paths
from kb.evidence import query_evidence
from kb.io import atomic_write_json
from kb.notes import WIKILINK, iter_notes
from kb.render import render_vault
from kb.render.library import TITLES_FILE

FIXTURES = Path(__file__).parent / "fixtures" / "mining"
SCHEMAS = Path(__file__).parents[1] / "schemas"

TIMED = "gridtalk-2024-05-22-capacity-markets"
UNTIMED = "gridtalk-2023-03-10-interconnection-queues"
PAPER = "doe2021scarcity"
REPORT = "examplelab-2025-queue-review"

TIMED_NOTE = "Grid Talk 2024-05-22 Capacity Markets Explained (Transcript)"
UNTIMED_NOTE = "Grid Talk 2023-03-10 Interconnection Queues (Transcript)"
PAPER_NOTE = "Scarcity Pricing in Thin Markets Evidence From Auctions"


@pytest.fixture
def kb_root(tmp_path, monkeypatch) -> Path:
    root = tmp_path / "kb"
    shutil.copytree(FIXTURES, root)
    shutil.copytree(SCHEMAS, root / "schemas")
    monkeypatch.setenv("KB_ROOT", str(root))
    return root


def edit_episode(change, episode_id: str = TIMED) -> None:
    path = get_paths().mined_episodes / f"{episode_id}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data), encoding="utf-8")


def texts(term: str, **filters) -> list[str]:
    return [item.text for item in query_evidence(term, **filters)[0]]


def run(*args: str):
    return CliRunner().invoke(evidence_command.app, ["query", *args])


def test_cli_group_is_named_for_discovery():
    assert evidence_command.NAME == "evidence"


# Matching


def test_term_matches_item_text(kb_root):
    assert texts("retail customers") == [
        "Retail customers ultimately pay for capacity price increases on their bills."
    ]


def test_term_matches_a_quote_the_summary_text_leaves_out(kb_root):
    assert texts("monthly electric bills") == [
        "Retail customers ultimately pay for capacity price increases on their bills."
    ]


def test_matching_ignores_case(kb_root):
    assert texts("RETAIL CUSTOMERS") == texts("retail customers")


def test_term_matches_a_listed_concept(kb_root):
    # Neither the text nor the quote of this finding mentions a capacity market.
    items, _ = query_evidence("Capacity Market", kind="finding")
    assert [item.text for item in items] == [
        "Entry responds strongly to scarcity rents in thin markets."
    ]


def test_alias_reaches_items_worded_with_the_canonical_name(kb_root):
    edit_episode(lambda data: data["claims"][0].update(text="Locational marginal pricing moved."))
    assert texts("LMP") == ["Locational marginal pricing moved."]


def test_canonical_name_reaches_items_worded_with_an_alias(kb_root):
    edit_episode(lambda data: data["claims"][0].update(text="Nodal pricing came in cheaper."))
    assert texts("Locational Marginal Pricing") == ["Nodal pricing came in cheaper."]


def test_one_alias_reaches_items_worded_with_another(kb_root):
    edit_episode(lambda data: data["claims"][0].update(text="Nodal pricing came in cheaper."))
    assert texts("LMP") == ["Nodal pricing came in cheaper."]


def test_alias_reaches_items_tagged_with_another_alias(kb_root):
    # This claim says neither name, and only its concepts list says RPM.
    assert "MISO now runs a capacity construct with a sloped demand curve." in texts(
        "capacity auction"
    )


def test_entity_aliases_count_too(kb_root):
    edit_episode(lambda data: data["claims"][0].update(text="PJM cut the cap.", concepts=[]))
    assert "PJM cut the cap." in texts("PJM Interconnection")


def test_plural_term_still_finds_the_taxonomy_entry(kb_root):
    assert texts("capacity markets", kind="finding") == [
        "Entry responds strongly to scarcity rents in thin markets."
    ]


def test_ambiguous_alias_does_not_widen_a_query(kb_root):
    # "capacity" is a no_autolink alias of Capacity Market, and this metric says only "capacity".
    assert "number" not in {item.kind for item in query_evidence("Capacity Market")[0]}


def test_ambiguous_alias_still_matches_when_it_is_the_term(kb_root):
    assert "number" in {item.kind for item in query_evidence("capacity")[0]}


def add_concept(name: str, aliases: list[str]) -> None:
    path = get_paths().registry / "taxonomy.yaml"
    taxonomy = yaml.safe_load(path.read_text(encoding="utf-8"))
    taxonomy["concepts"].append({"name": name, "aliases": aliases})
    path.write_text(yaml.safe_dump(taxonomy), encoding="utf-8")


@pytest.mark.parametrize(
    ("term", "text"),
    [("PPA", "Corporate PPAs now dominate contracting."), ("RTO", "Most RTOs run two markets.")],
)
def test_acronym_finds_its_plural(kb_root, term, text):
    edit_episode(lambda data: data["claims"][0].update(text=text))
    assert texts(term) == [text]


@pytest.mark.parametrize("term", ["PPA", "Power Purchase Agreement"])
def test_acronym_from_the_taxonomy_finds_its_plural(kb_root, term):
    add_concept("Power Purchase Agreement", ["PPA"])
    edit_episode(lambda data: data["claims"][0].update(text="Corporate PPAs now dominate."))
    assert texts(term) == ["Corporate PPAs now dominate."]


def test_numbers_find_a_plural_acronym_through_their_text_alone(kb_root):
    # A number has no concept tags to fall back on.
    edit_episode(lambda data: data["numbers"][0].update(metric="Signed PPAs"))
    assert [item.kind for item in query_evidence("PPA")[0]] == ["number"]


def test_all_caps_word_is_searched_as_a_word_when_nothing_has_those_capitals(kb_root):
    edit_episode(lambda data: data["claims"][0].update(text="Prices rose in the residual auction."))
    assert texts("RESIDUAL") == texts("residual") == ["Prices rose in the residual auction."]


def test_a_term_does_not_match_inside_a_longer_word(kb_root):
    assert texts("cap") == []


def test_acronym_does_not_match_a_common_word(kb_root):
    edit_episode(lambda data: data["claims"][0].update(text="The caterers served miso soup."))
    assert "The caterers served miso soup." not in texts("MISO")


def test_term_with_regex_characters_is_taken_literally(kb_root):
    edit_episode(lambda data: data["claims"][0].update(text="FERC used section 202(c) again."))
    assert texts("202(c)") == ["FERC used section 202(c) again."]


@pytest.mark.parametrize("term", ["   ", "--", "?!"])
def test_term_with_no_words_is_rejected(kb_root, term):
    with pytest.raises(ValueError):
        query_evidence(term)


# Filters and order


def test_kind_filter_covers_each_item_type(kb_root):
    assert [item.text for item in query_evidence("clearing price", kind="number")[0]] == [
        "PJM capacity clearing price: 270 $/MW-day (PJM, as of 2024)"
    ]
    assert [item.kind for item in query_evidence("data center", kind="prediction")[0]] == [
        "prediction"
    ]
    assert [item.text for item in query_evidence("missing money", kind="model")[0]] == [
        "Missing money: Energy revenues alone leave too little margin to pay for firm capacity."
    ]
    assert [item.kind for item in query_evidence("scarcity rents", kind="finding")[0]] == [
        "finding"
    ]


def test_model_kind_covers_documents_too(kb_root):
    items, _ = query_evidence("scarcity rent", kind="model")
    assert [item.source_id for item in items] == [PAPER]
    assert items[0].speaker is None


def test_pillar_filter_uses_the_source_pillars(kb_root):
    term = "Interconnection Queue"
    assert {item.source_id for item in query_evidence(term)[0]} == {UNTIMED, REPORT}
    assert query_evidence(term, pillar="capacity-adequacy")[0] == []
    items, _ = query_evidence(term, pillar="transmission-interconnection")
    assert {item.source_id for item in items} == {UNTIMED, REPORT}


def test_since_filter_is_inclusive(kb_root):
    term = "Capacity Market"
    assert {item.source_id for item in query_evidence(term, since=date(2024, 5, 22))[0]} == {TIMED}
    assert query_evidence(term, since=date(2024, 5, 23))[0] == []


def test_since_keeps_a_document_from_that_year(kb_root):
    # Only the year of a document is known, so the filter cannot rule it out.
    items, _ = query_evidence("scarcity rents", since=date(2021, 6, 1))
    assert {item.source_id for item in items} == {PAPER}
    assert query_evidence("scarcity rents", since=date(2022, 1, 1))[0] == []


def test_results_are_newest_first_across_kinds_of_source(kb_root):
    items, _ = query_evidence("Interconnection Queue")
    assert [item.date for item in items] == ["2025", "2023-03-10", "2023-03-10"]


def test_sources_with_no_known_date_sort_last_and_fail_since(kb_root):
    paths = get_paths()
    source = paths.mined_papers / f"{PAPER}.json"
    data = json.loads(source.read_text(encoding="utf-8"))
    data["doc_id"] = "unregistered2020paper"
    (paths.mined_papers / "unregistered2020paper.json").write_text(json.dumps(data))
    items, _ = query_evidence("scarcity rents")
    assert items[-1].source_id == "unregistered2020paper"
    assert items[-1].source_title == "unregistered2020paper"
    assert items[-1].date is None
    assert "unregistered2020paper" not in {
        item.source_id for item in query_evidence("scarcity rents", since=date(2000, 1, 1))[0]
    }


def test_limit_keeps_the_newest_and_reports_the_full_total(kb_root):
    items, total = query_evidence("Interconnection Queue", limit=1)
    assert [item.source_id for item in items] == [REPORT]
    assert total == 3


def test_default_limit_is_fifty(kb_root):
    def many(data):
        claim = data["claims"][0]
        data["claims"] = [{**claim, "text": f"Claim {index} on PJM."} for index in range(60)]

    edit_episode(many)
    items, total = query_evidence("PJM", kind="claim")
    assert len(items) == 50
    assert total == 60


# What each item carries


def test_episode_item_carries_a_citation_and_its_source(kb_root):
    item = query_evidence("retail customers")[0][0]
    assert item.citation == f"[[{TIMED_NOTE}#^t000240|Grid Talk 2:40]]"
    assert item.source_id == TIMED
    assert item.source_title == "Capacity Markets Explained"
    assert item.date == "2024-05-22"
    assert item.speaker == "Ben Okafor"
    assert item.quote == "Retail customers pay for it through their monthly electric bills"
    assert item.at == "00:02:40"
    assert item.page is None
    assert item.concepts == ["capacity auction"]


def test_citation_resolves_a_time_between_blocks(kb_root):
    edit_episode(lambda data: data["numbers"][0].update(at="00:01:30"))
    item = query_evidence("clearing price")[0][0]
    assert item.citation == f"[[{TIMED_NOTE}#^t000102|Grid Talk 1:02]]"


def test_citation_lands_on_a_block_copied_from_the_transcript(kb_root):
    # This paragraph starts at 62.5 seconds, after the 62 that its label stands for.
    item = query_evidence("clearing price")[0][0]
    assert item.at == "00:01:02"
    assert item.citation == f"[[{TIMED_NOTE}#^t000102|Grid Talk 1:02]]"


def test_untimed_episode_cites_a_paragraph(kb_root):
    items, _ = query_evidence("cluster studies", kind="claim")
    assert items[0].citation == f"[[{UNTIMED_NOTE}#^p0004|Grid Talk ¶4]]"


def test_document_finding_cites_its_page(kb_root):
    item = query_evidence("scarcity rents", kind="finding")[0][0]
    assert item.citation == f"[[{PAPER_NOTE}|Doe 2021 p. 2]]"
    assert item.source_title == "Scarcity Pricing in Thin Markets: Evidence From Auctions"
    assert item.date == "2021"
    assert item.page == 2
    assert item.speaker is None
    assert item.quote == "entry responds strongly to scarcity rents"


def test_report_finding_from_an_abstract_cites_the_note_alone(kb_root):
    item = query_evidence("median wait", kind="finding")[0][0]
    assert item.citation == "[[Queue Review|Example Lab 2025]]"
    assert item.page is None
    assert item.quote is None


def assign_titles(titles: dict[str, str]) -> None:
    paths = get_paths()
    atomic_write_json(paths.catalog / TITLES_FILE, titles)


def test_citation_uses_the_transcript_title_render_assigned(kb_root):
    # A title collision gives a note a suffix that deriving the title again would miss.
    assign_titles({f"transcript:{TIMED}": "Grid Talk Taken 2 (Transcript)"})
    item = query_evidence("retail customers")[0][0]
    assert item.citation == "[[Grid Talk Taken 2 (Transcript)#^t000240|Grid Talk 2:40]]"


def test_citation_follows_the_episode_title_until_render_assigns_the_transcript(kb_root):
    assign_titles({TIMED: "Grid Talk Taken 2"})
    item = query_evidence("retail customers")[0][0]
    assert item.citation == "[[Grid Talk Taken 2 (Transcript)#^t000240|Grid Talk 2:40]]"


def test_document_citation_uses_the_title_render_assigned(kb_root):
    assign_titles({PAPER: "Scarcity Pricing 2"})
    item = query_evidence("scarcity rents", kind="finding")[0][0]
    assert item.citation == "[[Scarcity Pricing 2|Doe 2021 p. 2]]"


def test_citation_label_stays_safe_inside_a_link(kb_root):
    path = get_paths().registry / "podcasts.yaml"
    path.write_text(path.read_text().replace("Grid Talk", "'Grid|Talk [Live]'"))
    citation = query_evidence("retail customers")[0][0].citation
    assert citation.endswith("|Grid Talk Live 2:40]]")
    assert citation.count("|") == 1


def test_document_label_stays_safe_inside_a_link(kb_root):
    path = get_paths().registry / "reports.yaml"
    path.write_text(path.read_text().replace("Example Lab", "'Example|Lab'"))
    item = query_evidence("median wait", kind="finding")[0][0]
    assert item.citation == "[[Queue Review|Example Lab 2025]]"


def test_episode_of_an_unregistered_show_has_no_citation(kb_root):
    # Render writes no note for such an episode, so a link would be broken.
    (get_paths().registry / "podcasts.yaml").unlink()
    item = query_evidence("retail customers")[0][0]
    assert item.source_title == "Capacity Markets Explained"
    assert item.citation is None


@pytest.mark.parametrize(
    "assigned",
    [{}, {f"transcript:{TIMED}": "Collided Title (Transcript)", PAPER: "Collided Paper"}],
)
def test_every_citation_lands_on_a_rendered_note_and_block(kb_root, assigned):
    paths = get_paths()
    if assigned:
        assign_titles(assigned)
    render_vault(paths)
    notes = {path.stem: path.read_text(encoding="utf-8") for path in iter_notes(paths.vault)}

    items = [
        item
        for term in ("Capacity Market", "Interconnection Queue", "scarcity rents", "missing money")
        for item in query_evidence(term)[0]
    ]
    assert {item.source_id for item in items} == {TIMED, UNTIMED, PAPER, REPORT}
    for item in items:
        target, anchor = WIKILINK.match(item.citation).group(1, 2)
        assert target in notes, item.citation
        if anchor:
            assert notes[target].count(anchor) >= 1, item.citation


def test_item_with_a_lost_transcript_stays_but_has_no_citation(kb_root):
    (get_paths().transcripts / "gridtalk" / f"{TIMED}.json").unlink()
    item = query_evidence("retail customers")[0][0]
    assert item.citation is None
    assert item.quote == "Retail customers pay for it through their monthly electric bills"


@pytest.mark.parametrize("at", ["p0001", "00:20:11", "soon"])
def test_item_with_an_unusable_at_has_no_citation(kb_root, at):
    edit_episode(lambda data: data["claims"][1].update(at=at))
    assert query_evidence("retail customers")[0][0].citation is None


def test_item_from_an_empty_transcript_has_no_citation(kb_root):
    path = get_paths().transcripts / "gridtalk" / f"{TIMED}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    path.write_text(json.dumps({**data, "segments": []}), encoding="utf-8")
    assert query_evidence("retail customers")[0][0].citation is None


def test_uncatalogued_episode_falls_back_to_its_id(kb_root):
    paths = get_paths()
    (paths.mined_episodes / f"{TIMED}.json").rename(paths.mined_episodes / "gridtalk-ghost.json")
    item = query_evidence("retail customers")[0][0]
    assert item.source_id == "gridtalk-ghost"
    assert item.source_title == "gridtalk-ghost"
    assert item.date is None
    assert item.citation is None


# Bad data must never take a query down


def test_query_with_no_extractions_is_empty(kb_root):
    shutil.rmtree(get_paths().data / "mined")
    assert query_evidence("anything") == ([], 0)


@pytest.mark.parametrize("content", ["{", "[1, 2]", "null", "\xff"])
def test_corrupt_extraction_is_skipped(kb_root, content):
    paths = get_paths()
    (paths.mined_episodes / f"{UNTIMED}.json").write_text(content, encoding="latin-1")
    assert texts("retail customers") == [
        "Retail customers ultimately pay for capacity price increases on their bills."
    ]


@pytest.mark.parametrize(
    "broken",
    [
        {"claims": "oops"},
        {"claims": [1, None, "x"]},
        {"claims": [{"text": 5, "concepts": 7, "at": 9, "speaker": ["A"]}]},
        {"claims": [{"text": "retail customers", "concepts": [None], "at": 9}]},
        {"numbers": [{"metric": "retail customers", "value": 5, "as_of": 2024}]},
        {"mental_models": [{"name": 5, "explanation": "retail customers"}]},
    ],
)
def test_malformed_items_do_not_break_a_query(kb_root, broken):
    edit_episode(lambda data: data.update(broken), UNTIMED)
    result = run("retail customers")
    assert result.exit_code == 0
    assert "Retail customers ultimately pay" in result.output


@pytest.mark.parametrize("pillars", [3, None, "capacity-adequacy", [["x"]]])
def test_malformed_pillars_do_not_break_a_pillar_filter(kb_root, pillars):
    edit_episode(lambda data: data.update(pillars=pillars), UNTIMED)
    result = run("retail customers", "--pillar", "capacity-adequacy")
    assert result.exit_code == 0
    assert "Retail customers ultimately pay" in result.output


def test_malformed_item_keeps_only_well_typed_fields(kb_root):
    edit_episode(
        lambda data: data.update(
            claims=[{"text": "retail customers", "quote": 5, "speaker": ["A"], "concepts": 7}]
        ),
        UNTIMED,
    )
    item = query_evidence("retail customers")[0][-1]
    assert (item.quote, item.speaker, item.concepts) == (None, None, [])


def test_malformed_item_that_matches_has_no_citation(kb_root):
    edit_episode(lambda data: data.update(claims=[{"text": "retail customers", "at": 9}]), UNTIMED)
    items, _ = query_evidence("retail customers")
    assert items[-1].citation is None


# kb evidence query


def test_query_prints_one_line_per_item_then_a_summary(kb_root):
    result = run("Interconnection Queue")
    assert result.exit_code == 0
    lines = result.output.splitlines()
    assert len(lines) == 4
    assert lines[0].startswith("2025 finding ")
    assert f"[[{UNTIMED_NOTE}#^p0004|Grid Talk ¶4]]" in lines[1]
    assert "Ben Okafor" in lines[1]
    assert "Order 2023 moves the industry to cluster studies with firm deadlines" in lines[1]
    assert lines[-1] == "3 of 3 items"


def test_query_flags_narrow_the_results(kb_root):
    result = run(
        "Interconnection Queue",
        "--kind",
        "prediction",
        "--pillar",
        "transmission-interconnection",
        "--since",
        "2023-01-01",
        "--limit",
        "5",
    )
    assert result.exit_code == 0
    assert result.output.splitlines()[-1] == "1 of 1 items"


def test_query_summary_shows_a_limit_applied(kb_root):
    result = run("Interconnection Queue", "--limit", "2")
    assert result.output.splitlines()[-1] == "2 of 3 items"


def test_query_json_shows_when_the_limit_cut_the_results(kb_root):
    def many(data):
        claim = data["claims"][0]
        data["claims"] = [{**claim, "text": f"Claim {index} on PJM."} for index in range(60)]

    edit_episode(many)
    report = json.loads(run("PJM", "--kind", "claim", "--json").output)
    assert report["total"] == 60
    assert len(report["items"]) == 50


def test_query_json_carries_every_field(kb_root):
    result = run("retail customers", "--json")
    assert result.exit_code == 0
    report = json.loads(result.output)
    assert report["total"] == 1
    records = report["items"]
    assert len(records) == 1
    assert records[0] == {
        "kind": "claim",
        "source_id": TIMED,
        "source_title": "Capacity Markets Explained",
        "date": "2024-05-22",
        "speaker": "Ben Okafor",
        "text": "Retail customers ultimately pay for capacity price increases on their bills.",
        "quote": "Retail customers pay for it through their monthly electric bills",
        "concepts": ["capacity auction"],
        "at": "00:02:40",
        "page": None,
        "citation": f"[[{TIMED_NOTE}#^t000240|Grid Talk 2:40]]",
    }


def test_query_keeps_each_item_on_one_line(kb_root):
    edit_episode(lambda data: data["claims"][1].update(text="Retail customers\npay on bills."))
    result = run("retail customers")
    assert len(result.output.splitlines()) == 2


def test_query_marks_a_missing_citation(kb_root):
    (get_paths().transcripts / "gridtalk" / f"{TIMED}.json").unlink()
    assert "no citation" in run("retail customers").output


def test_query_with_no_matches_still_exits_cleanly(kb_root):
    result = run("flux capacitor")
    assert result.exit_code == 0
    assert result.output.splitlines() == ["0 of 0 items"]


@pytest.mark.parametrize(
    "args",
    [["  "], ["term", "--since", "soon"], ["term", "--kind", "rumor"], ["term", "--limit", "0"]],
)
def test_query_rejects_bad_input(kb_root, args):
    assert run(*args).exit_code == 2
