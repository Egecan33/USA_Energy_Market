"""Tests for `kb registry merge`: registries built from shards, the same bytes every time."""

import json
import re
from pathlib import Path

import pytest
import typer
import yaml
from typer.testing import CliRunner

from kb.autolink import autolink_text, build_alias_index
from kb.commands import registry as registry_command
from kb.config import get_paths
from kb.registry import load_papers, load_reports, load_taxonomy
from kb.registry_merge import PILLARS, merge_registries
from kb.render.library import Library
from kb.stubs import create_stubs

REPO = Path(__file__).parents[1]
GENERATED = ("papers.yaml", "reports.yaml", "books.yaml", "data_sources.yaml", "taxonomy.yaml")
LANDING = "https://www.nerc.com/our-work/reports/event-analysis-reports"


@pytest.fixture
def paths(tmp_path, monkeypatch):
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    return get_paths()


def shard(paths, part, pillar, **lists):
    path = paths.registry / "shards" / part / f"{pillar}.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(lists, allow_unicode=True), encoding="utf-8")


def library(paths, pillar, **lists):
    shard(paths, "library", pillar, **lists)


def taxonomy(paths, pillar, **lists):
    shard(paths, "taxonomy", pillar, **lists)


def paper(entry_id, title="Peak-Load Pricing", **fields):
    return {"id": entry_id, "title": title, "authors": ["M. Boiteux"], **fields}


def report(entry_id, title="Electric Power Annual", publisher="EIA", **fields):
    return {"id": entry_id, "title": title, "publisher": publisher, **fields}


def merged(paths, file_name="papers.yaml", key="papers"):
    return yaml.safe_load((paths.registry / file_name).read_text(encoding="utf-8"))[key]


def reports(paths):
    return merged(paths, "reports.yaml", "reports")


def concepts(paths):
    return {row["name"]: row for row in merged(paths, "taxonomy.yaml", "concepts")}


def entities(paths):
    return {row["name"]: row for row in merged(paths, "taxonomy.yaml", "entities")}


def invoke(*args):
    parent = typer.Typer()
    parent.callback()(lambda: None)
    parent.add_typer(registry_command.app, name=registry_command.NAME)
    return CliRunner().invoke(parent, ["registry", "merge", *args])


def test_papers_with_one_doi_become_one_entry_under_the_first_id(paths):
    # Written second but sorting first: file order decides, not the order files arrived in.
    library(
        paths,
        "wholesale-design",
        papers=[
            paper(
                "late2020",
                doi="https://doi.org/10.1/ABC",
                importance="seminal",
                why="Short.",
                pillars=["wholesale-design"],
            )
        ],
    )
    library(
        paths,
        "capacity-adequacy",
        papers=[
            paper(
                "early2020",
                title="Other Spelling",
                doi="10.1/abc",
                importance="core",
                why="A much fuller reason to read it.",
                pillars=["capacity-adequacy"],
            )
        ],
    )

    result = merge_registries(paths)

    [row] = merged(paths)
    assert row["id"] == "early2020"
    assert row["importance"] == "seminal"
    assert row["why"] == "A much fuller reason to read it."
    assert row["pillars"] == ["capacity-adequacy", "wholesale-design"]
    assert (result.counts["papers"].read, result.counts["papers"].kept) == (2, 1)


def test_papers_with_no_doi_merge_by_normalised_title(paths):
    library(paths, "generation", papers=[paper("a1960", title="Peak-Load Pricing!")])
    library(paths, "natural-gas", papers=[paper("b1960", title="peak load pricing")])

    merge_registries(paths)

    assert [row["id"] for row in merged(paths)] == ["a1960"]


def test_another_authors_paper_of_the_same_title_stays(paths):
    other = {"id": "other2017", "title": "Peak-Load Pricing", "authors": ["Peter Cramton"]}
    library(paths, "generation", papers=[paper("a1960"), other])

    merge_registries(paths)

    assert {row["id"] for row in merged(paths)} == {"a1960", "other2017"}


def test_a_working_paper_folds_into_its_journal_version(paths):
    library(paths, "generation", papers=[paper("smith2024", year=2024, doi="10.3386/w1")])
    library(paths, "natural-gas", papers=[paper("smith2026", year=2026, doi="10.1257/aer.1")])

    merge_registries(paths)

    [row] = merged(paths)
    assert (row["id"], row["year"], row["doi"]) == ("smith2024", 2026, "10.1257/aer.1")


def test_reports_merge_by_title_and_publisher_keeping_the_newest_edition(paths):
    library(
        paths,
        "generation",
        reports=[
            report(
                "eia-2025",
                publisher="U.S. Energy Information Administration",
                year=2025,
                url="https://example.gov/2025",
            )
        ],
    )
    library(
        paths,
        "natural-gas",
        reports=[
            report(
                "eia-2026",
                publisher="US Energy Information Administration (EIA)",
                year=2026,
                url="https://example.gov/2026",
            )
        ],
    )

    merge_registries(paths)

    [row] = reports(paths)
    assert (row["id"], row["year"], row["url"]) == ("eia-2025", 2026, "https://example.gov/2026")


def test_an_older_edition_lends_its_links_to_no_newer_one(paths):
    library(
        paths,
        "generation",
        reports=[
            report("old", year=2024, pdf_url="https://example.gov/2024.pdf"),
            report("new", year=2026),
        ],
    )

    merge_registries(paths)

    [row] = reports(paths)
    assert "pdf_url" not in row


def test_a_copy_of_the_same_edition_fills_gaps(paths):
    library(
        paths,
        "generation",
        reports=[
            report("one", year=2026),
            report("two", year=2026, pdf_url="https://example.gov/2026.pdf"),
        ],
    )

    merge_registries(paths)

    [row] = reports(paths)
    assert row["pdf_url"] == "https://example.gov/2026.pdf"


def test_reports_sharing_a_document_merge(paths):
    library(
        paths,
        "generation",
        reports=[
            report("rap-a", title="Regulation: A Guide", pdf_url="https://www.rap.org/guide.pdf"),
            report(
                "rap-b",
                title="Regulation: A Guide (Second Edition)",
                publisher="RAP",
                pdf_url="http://rap.org/guide.pdf/",
            ),
        ],
    )

    merge_registries(paths)

    assert [row["id"] for row in reports(paths)] == ["rap-a"]


def test_reports_on_one_landing_page_stay_apart(paths):
    library(
        paths,
        "reliability-resilience",
        reports=[
            report("nerc-odessa", title="2022 Odessa Disturbance", publisher="NERC", url=LANDING),
            report("nerc-elliott", title="Winter Storm Elliott", publisher="NERC", url=LANDING),
        ],
    )

    merge_registries(paths)

    assert {row["id"] for row in reports(paths)} == {"nerc-odessa", "nerc-elliott"}


def test_one_title_on_one_page_merges_however_the_publisher_is_spelled(paths):
    library(
        paths,
        "reliability-resilience",
        reports=[
            report("cadc", title="Michigan v. DOE", publisher="D.C. Circuit", url=LANDING),
            report("dc", title="Michigan v DOE", publisher="Court of Appeals", url=f"{LANDING}/"),
        ],
    )

    merge_registries(paths)

    assert [row["id"] for row in reports(paths)] == ["cadc"]


def test_one_id_with_two_spellings_is_one_work(paths):
    library(
        paths,
        "generation",
        papers=[
            paper("averch1962", title="Behavior of the Firm Under Regulatory Constraint"),
            paper(
                "averch1962",
                title="Behavior of the Firm Subject to External Regulatory Constraint",
                doi="10.7249/p2488-1",
            ),
        ],
    )

    merge_registries(paths)

    [row] = merged(paths)
    assert row["doi"] == "10.7249/p2488-1"


def test_different_works_sharing_an_id_get_unique_ids(paths):
    library(
        paths,
        "generation",
        papers=[
            paper("smith2020", title="Power Markets", doi="10.1/one"),
            paper("smith2020-2", title="Coal Supply", doi="10.1/two"),
            paper("smith2020", title="Grid Physics", doi="10.1/three"),
        ],
    )

    merge_registries(paths)

    ids = {row["title"]: row["id"] for row in merged(paths)}
    assert ids == {
        "Power Markets": "smith2020",
        "Coal Supply": "smith2020-2",
        "Grid Physics": "smith2020-3",
    }


def test_ids_are_unique_across_registries_and_ignoring_case(paths):
    library(
        paths,
        "generation",
        papers=[paper("schweppe1988")],
        reports=[report("SCHWEPPE1988", title="A Report")],
        books=[{"id": "schweppe1988", "title": "Spot Pricing", "authors": ["Fred Schweppe"]}],
    )

    result = merge_registries(paths)

    assert merged(paths)[0]["id"] == "schweppe1988"
    assert reports(paths)[0]["id"] == "SCHWEPPE1988-2"
    assert merged(paths, "books.yaml", "books")[0]["id"] == "schweppe1988-3"
    assert any("schweppe1988-3" in note for note in result.notes)


def test_entries_sort_by_importance_then_newest_year_then_id(paths):
    library(
        paths,
        "generation",
        papers=[
            paper("old-core", title="One", importance="core", year=1990),
            paper("no-year", title="Two", importance="core"),
            paper("b-new", title="Three", importance="core", year=2020),
            paper("a-new", title="Four", importance="core", year=2020),
            paper("support", title="Five", importance="supporting", year=2026),
            paper("seminal", title="Six", importance="seminal", year=1950),
        ],
    )

    merge_registries(paths)

    assert [row["id"] for row in merged(paths)] == [
        "seminal",
        "a-new",
        "b-new",
        "old-core",
        "no-year",
        "support",
    ]


def test_book_editions_merge_and_keep_the_newest(paths):
    book = {"title": "Principles of Public Utility Rates", "authors": ["James C. Bonbright"]}
    library(
        paths,
        "generation",
        books=[
            {**book, "id": "bonbright1961", "year": 1961, "publisher": "Columbia"},
            {**book, "id": "bonbright1988", "year": 1988, "publisher": "PUR"},
        ],
    )

    merge_registries(paths)

    [row] = merged(paths, "books.yaml", "books")
    assert (row["id"], row["year"], row["publisher"]) == ("bonbright1961", 1988, "PUR")


def test_datasets_merge_by_name_and_id_keeping_the_fullest_description(paths):
    library(
        paths,
        "data-analytics",
        datasets=[
            {"id": "cftc-cot", "name": "Commitments of Traders", "what": "Positions."},
            {"id": "cot", "name": "commitments of traders", "what": "Weekly trader positions."},
            {"id": "gridstatus", "name": "GridStatus", "url": "https://gridstatus.io/"},
            {"id": "gridstatus", "name": "Grid Status", "url": "https://www.gridstatus.io"},
            {"id": "ercot-mis", "name": "ERCOT MIS", "url": "https://developer.ercot.com/"},
            {"id": "ercot-api", "name": "ERCOT API", "url": "https://developer.ercot.com/"},
        ],
    )

    merge_registries(paths)

    rows = {row["id"]: row for row in merged(paths, "data_sources.yaml", "datasets")}
    assert rows.keys() == {"cftc-cot", "gridstatus", "ercot-mis", "ercot-api"}
    assert rows["cftc-cot"]["what"] == "Weekly trader positions."


def test_each_file_has_one_key_and_says_it_is_generated(paths):
    library(paths, "generation", papers=[paper("a1960")])
    taxonomy(paths, "generation", concepts=[{"name": "Heat Rate"}])

    merge_registries(paths)

    keys = {
        "papers.yaml": ["papers"],
        "reports.yaml": ["reports"],
        "books.yaml": ["books"],
        "data_sources.yaml": ["datasets"],
        "taxonomy.yaml": ["pillars", "concepts", "entities"],
    }
    for file_name, expected in keys.items():
        text = (paths.registry / file_name).read_text(encoding="utf-8")
        assert text.startswith("# Generated from registry/shards/")
        assert "`kb registry merge`" in text.splitlines()[0]
        assert list(yaml.safe_load(text)) == expected


def test_taxonomy_carries_the_twenty_pillars_of_the_architecture(paths):
    taxonomy(paths, "generation", concepts=[{"name": "Heat Rate"}])

    merge_registries(paths)

    schema = json.loads((REPO / "schemas/episode_mining.schema.json").read_text(encoding="utf-8"))
    documented = re.findall(
        r"^\| `([a-z-]+)` \| (.+) \|$",
        (REPO / "docs/architecture.md").read_text(encoding="utf-8"),
        re.MULTILINE,
    )
    assert [(row.id, row.scope) for row in load_taxonomy(paths).pillars] == documented
    assert [row.id for row in PILLARS] == schema["$defs"]["pillar"]["enum"]
    assert len(PILLARS) == 20


def test_a_concept_in_two_shards_merges_with_the_pillar_of_each(paths):
    taxonomy(
        paths,
        "wholesale-design",
        concepts=[
            {
                "name": "Heat rate",
                "aliases": ["HR curve"],
                "definition": "Fuel burned per MWh of output, in MMBtu/MWh.",
            }
        ],
    )
    taxonomy(
        paths,
        "generation",
        concepts=[{"name": "Heat Rate", "aliases": ["IHR"], "definition": "Fuel per MWh."}],
    )

    result = merge_registries(paths)

    row = concepts(paths)["Heat Rate"]
    assert row["pillars"] == ["generation", "wholesale-design"]
    assert row["aliases"] == ["IHR", "HR curve"]
    assert row["definition"] == "Fuel burned per MWh of output, in MMBtu/MWh."
    assert (result.counts["concepts"].read, result.counts["concepts"].kept) == (2, 1)


def test_a_name_that_is_another_concepts_alias_merges(paths):
    taxonomy(
        paths,
        "generation",
        concepts=[
            {"name": "Uplift", "aliases": ["make-whole"]},
            {"name": "Make Whole", "aliases": ["MWP"]},
        ],
    )

    result = merge_registries(paths)

    assert list(concepts(paths)) == ["Uplift"]
    assert concepts(paths)["Uplift"]["aliases"] == ["make-whole", "Make Whole", "MWP"]
    assert any("Make Whole" in note and "Uplift" in note for note in result.notes)


def test_an_alias_claimed_by_two_concepts_stays_on_the_first_and_is_listed(paths):
    taxonomy(
        paths,
        "grid-fundamentals",
        concepts=[
            {"name": "Available Transfer Capability", "aliases": ["ATC", "transfer limit"]},
            {"name": "Around-the-Clock Strip", "aliases": ["ATC", "transfer limit", "7x24"]},
        ],
    )

    result = merge_registries(paths)

    rows = concepts(paths)
    assert rows["Available Transfer Capability"]["aliases"] == ["ATC", "transfer limit"]
    assert rows["Around-the-Clock Strip"]["aliases"] == ["7x24"]
    assert any("ATC" in note and "Around-the-Clock Strip" in note for note in result.notes)


def test_a_short_alias_two_concepts_claimed_is_too_ambiguous_to_link(paths):
    taxonomy(
        paths,
        "grid-fundamentals",
        concepts=[
            {"name": "Available Transfer Capability", "aliases": ["ATC", "transfer limit"]},
            {"name": "Around-the-Clock Strip", "aliases": ["ATC", "transfer limit"]},
        ],
    )

    merge_registries(paths)

    assert concepts(paths)["Available Transfer Capability"]["no_autolink"] == ["ATC"]


def test_two_spellings_of_one_name_sharing_an_alias_are_one_entry(paths):
    agency = {"kind": "agency", "aliases": ["DOE"]}
    taxonomy(
        paths,
        "generation",
        entities=[
            {**agency, "name": "United States Department of Energy"},
            {**agency, "name": "US Department of Energy"},
        ],
        concepts=[
            {"name": "Contract for Difference", "aliases": ["CfD"]},
            {"name": "Contract for Differences", "aliases": ["CfD"]},
        ],
    )

    merge_registries(paths)

    assert list(entities(paths)) == ["United States Department of Energy"]
    assert entities(paths)["United States Department of Energy"]["aliases"] == [
        "DOE",
        "US Department of Energy",
    ]
    assert list(concepts(paths)) == ["Contract for Difference"]
    assert "no_autolink" not in entities(paths)["United States Department of Energy"]


def test_short_aliases_differing_by_case_are_different_terms(paths):
    taxonomy(
        paths,
        "trading-risk",
        concepts=[
            {"name": "Reactive Power", "aliases": ["VAR"]},
            {"name": "Value at Risk", "aliases": ["VaR"]},
            {"name": "SPARK", "aliases": ["Spark Plan"]},
            {"name": "Spread Option", "aliases": ["Spark"]},
        ],
    )

    result = merge_registries(paths, "taxonomy")

    rows = concepts(paths)
    assert rows["Reactive Power"]["aliases"] == ["VAR"]
    assert rows["Value at Risk"]["aliases"] == ["VaR"]
    assert rows["Spread Option"]["aliases"] == ["Spark"]
    assert "no_autolink" not in rows["Reactive Power"]
    assert result.notes == []


@pytest.mark.parametrize(
    ("blocked", "expected"),
    [
        ("VaR", "[[Reactive Power|VAR]] and VaR."),
        ("VAR", "VAR and [[Value at Risk|VaR]]."),
    ],
)
def test_blocking_one_short_alias_keeps_another_case_linkable(paths, blocked, expected):
    taxonomy(
        paths,
        "trading-risk",
        concepts=[
            {
                "name": "Reactive Power",
                "aliases": ["VAR"],
                "no_autolink": ["VAR"] if blocked == "VAR" else [],
            },
            {
                "name": "Value at Risk",
                "aliases": ["VaR"],
                "no_autolink": ["VaR"] if blocked == "VaR" else [],
            },
        ],
    )

    result = merge_registries(paths, "taxonomy")

    assert result.errors == []
    index = build_alias_index(load_taxonomy(paths))
    assert autolink_text("VAR and VaR.", index, "Other") == (expected, 1)


def test_canonical_short_name_keeps_its_owner_local_case_insensitive_block(paths):
    taxonomy(paths, "trading-risk", concepts=[{"name": "Basis", "no_autolink": ["BASIS"]}])

    merge_registries(paths, "taxonomy")

    assert concepts(paths)["Basis"]["no_autolink"] == ["Basis"]
    index = build_alias_index(load_taxonomy(paths))
    assert autolink_text("Basis risk", index, "Other") == ("Basis risk", 0)


@pytest.mark.parametrize(
    ("blocked_owner", "block_spelling", "expected"),
    [
        ("Reactive Power", "var", "VAR and [[Value at Risk|VaR]]."),
        ("Value at Risk", "VAR", "[[Reactive Power|VAR]] and VaR."),
    ],
)
def test_alias_local_case_insensitive_block_uses_its_owners_spelling(
    paths, blocked_owner, block_spelling, expected
):
    taxonomy(
        paths,
        "trading-risk",
        concepts=[
            {
                "name": name,
                "aliases": [alias],
                "no_autolink": [block_spelling] if name == blocked_owner else [],
            }
            for name, alias in [("Reactive Power", "VAR"), ("Value at Risk", "VaR")]
        ],
    )

    merge_registries(paths, "taxonomy")

    index = build_alias_index(load_taxonomy(paths))
    assert autolink_text("VAR and VaR.", index, "Other") == (expected, 1)


def test_owner_local_block_suppresses_both_case_variants_declared_on_the_same_entry(paths):
    taxonomy(
        paths,
        "generation",
        concepts=[{"name": "Reactive Power", "aliases": ["VAR", "VaR"], "no_autolink": ["var"]}],
    )

    merge_registries(paths, "taxonomy")

    assert concepts(paths)["Reactive Power"]["no_autolink"] == ["VAR", "VaR"]
    index = build_alias_index(load_taxonomy(paths))
    assert autolink_text("VAR and VaR.", index, "Other") == ("VAR and VaR.", 0)


def test_same_short_alias_block_survives_merging_duplicate_entries(paths):
    taxonomy(paths, "generation", concepts=[{"name": "Reactive Power", "aliases": ["VAR"]}])
    taxonomy(
        paths,
        "natural-gas",
        concepts=[{"name": "Reactive Power", "aliases": ["VAR"], "no_autolink": ["VAR"]}],
    )

    merge_registries(paths, "taxonomy")

    assert concepts(paths)["Reactive Power"]["no_autolink"] == ["VAR"]
    index = build_alias_index(load_taxonomy(paths))
    assert autolink_text("VAR", index, "Other") == ("VAR", 0)


def test_long_alias_block_propagates_through_normalized_spelling_to_its_owner(paths):
    taxonomy(
        paths,
        "trading-risk",
        concepts=[
            {"name": "Option Value", "aliases": ["extrinsic value"]},
            {
                "name": "Time Value",
                "aliases": ["Extrinsic-Value"],
                "no_autolink": ["EXTRINSIC VALUE"],
            },
        ],
    )

    merge_registries(paths, "taxonomy")

    assert concepts(paths)["Option Value"]["no_autolink"] == ["extrinsic value"]
    index = build_alias_index(load_taxonomy(paths))
    assert autolink_text("extrinsic value", index, "Other") == ("extrinsic value", 0)


def test_a_plus_sign_makes_a_different_term(paths):
    taxonomy(
        paths,
        "oil-refined-products",
        entities=[
            {"name": "Petroleum Exporters", "kind": "organization", "aliases": ["OPEC"]},
            {"name": "OPEC+", "kind": "organization"},
        ],
        concepts=[
            {"name": "Low-Enriched Uranium", "aliases": ["LEU"]},
            {"name": "Low-Enriched Uranium Plus", "aliases": ["LEU+"]},
        ],
    )

    merge_registries(paths)

    assert set(entities(paths)) == {"Petroleum Exporters", "OPEC+"}
    assert set(concepts(paths)) == {"Low-Enriched Uranium", "Low-Enriched Uranium Plus"}


def test_different_names_sharing_an_alias_stay_apart(paths):
    taxonomy(
        paths,
        "trading-risk",
        concepts=[
            {"name": "Fixed-Shape Hedge", "aliases": ["bank hedge"]},
            {"name": "Fixed-Volume Hedge", "aliases": ["bank hedge"]},
        ],
    )

    merge_registries(paths)

    assert set(concepts(paths)) == {"Fixed-Shape Hedge", "Fixed-Volume Hedge"}


def test_a_name_in_both_lists_becomes_one_entity(paths):
    taxonomy(
        paths,
        "environmental-markets",
        concepts=[
            {"name": "Endangerment Finding", "aliases": ["EF"], "definition": "A fuller text."}
        ],
        entities=[{"name": "Endangerment Finding", "kind": "law", "note": "Short."}],
    )

    result = merge_registries(paths)

    assert concepts(paths) == {}
    row = entities(paths)["Endangerment Finding"]
    assert (row["kind"], row["note"], row["aliases"]) == ("law", "A fuller text.", ["EF"])
    assert result.counts["concepts"].kept == 0
    assert result.counts["entities"].kept == 1


def test_conflicting_kinds_keep_the_first_and_are_listed(paths):
    taxonomy(paths, "generation", entities=[{"name": "Potomac Economics", "kind": "company"}])
    taxonomy(paths, "natural-gas", entities=[{"name": "Potomac Economics", "kind": "organization"}])

    result = merge_registries(paths)

    assert entities(paths)["Potomac Economics"]["kind"] == "company"
    assert any("Potomac Economics" in note and "organization" in note for note in result.notes)


def test_no_autolink_survives_a_merge_and_reaches_short_ambiguous_aliases(paths):
    taxonomy(
        paths,
        "natural-gas",
        concepts=[
            {"name": "Henry Hub", "aliases": ["HH", "Henry"], "no_autolink": ["HH"]},
            {"name": "Natural Gas", "aliases": ["gas", "NG", "Fuel", "LNG feedstock"]},
            {"name": "Liquefied Natural Gas", "aliases": ["LNG", "Exxon"]},
        ],
    )
    taxonomy(paths, "generation", concepts=[{"name": "Henry Hub", "aliases": ["HH"]}])

    merge_registries(paths)

    rows = concepts(paths)
    assert rows["Henry Hub"]["no_autolink"] == ["HH"]
    assert rows["Natural Gas"]["no_autolink"] == ["gas", "NG", "Fuel"]
    assert "no_autolink" not in rows["Liquefied Natural Gas"]


def test_a_block_applies_to_whichever_entry_ends_up_holding_the_alias(paths):
    taxonomy(
        paths,
        "generation",
        concepts=[
            {"name": "Option Value", "aliases": ["extrinsic value"]},
            {
                "name": "Time Value",
                "aliases": ["extrinsic value"],
                "no_autolink": ["extrinsic value"],
            },
        ],
    )

    merge_registries(paths)

    assert concepts(paths)["Option Value"]["no_autolink"] == ["extrinsic value"]


def test_alias_spellings_that_autolink_tells_apart_are_kept(paths):
    taxonomy(
        paths,
        "capacity-adequacy",
        concepts=[
            {
                "name": "Value of Lost Load",
                "aliases": ["VOLL", "VoLL", "value of lost load", "Lost Cost", "lost COST"],
            }
        ],
    )

    merge_registries(paths)

    assert concepts(paths)["Value of Lost Load"]["aliases"] == ["VOLL", "VoLL", "Lost Cost"]


def test_a_rerun_gives_the_same_bytes(paths):
    library(paths, "generation", papers=[paper("a1960", why="Café")])
    library(paths, "natural-gas", papers=[paper("b1960", why="Longer: Café")])
    taxonomy(paths, "generation", concepts=[{"name": "Heat Rate", "aliases": ["NO", "2028"]}])

    merge_registries(paths)
    first = [(paths.registry / name).read_bytes() for name in GENERATED]
    merge_registries(paths)

    assert [(paths.registry / name).read_bytes() for name in GENERATED] == first


def test_a_shard_still_being_written_costs_that_shard(paths):
    taxonomy(paths, "generation", concepts=[{"name": "Heat Rate"}])
    (paths.registry / "shards/taxonomy/natural-gas.yaml").write_text(
        'concepts:\n  - name: "Unfinished', encoding="utf-8"
    )

    result = invoke("--only", "taxonomy")

    assert result.exit_code == 1
    assert "natural-gas.yaml" in result.output
    assert list(concepts(paths)) == ["Heat Rate"]


def test_a_bad_entry_costs_that_entry(paths):
    library(
        paths,
        "generation",
        papers=[paper("a1960"), paper("bad", title="Other", year="n.d."), {"id": "no-title"}],
        reports=[report("bad-pillar", pillars=["generation", "made-up"])],
    )
    taxonomy(
        paths,
        "generation",
        entities=[{"name": "Vogtle", "kind": "plant"}, {"name": "PJM", "kind": "market"}],
    )

    result = merge_registries(paths)

    assert [entry.id for entry in load_papers(paths)] == ["a1960"]
    assert load_reports(paths)[0].pillars == ["generation"]
    assert [entry.name for entry in load_taxonomy(paths).entities] == ["PJM"]
    for name in ("bad", "no-title", "made-up", "Vogtle"):
        assert any(name in error for error in result.errors)


def test_a_file_named_for_no_pillar_is_skipped(paths):
    taxonomy(paths, "generation", concepts=[{"name": "Heat Rate"}])
    taxonomy(paths, "scratch", concepts=[{"name": "Draft"}])

    result = merge_registries(paths)

    assert list(concepts(paths)) == ["Heat Rate"]
    assert any("scratch.yaml" in error for error in result.errors)


def test_a_part_with_no_shards_leaves_its_files_alone(paths):
    paths.registry.mkdir(parents=True)
    (paths.registry / "papers.yaml").write_text("papers: []\n# by hand\n", encoding="utf-8")
    taxonomy(paths, "generation", concepts=[{"name": "Heat Rate"}])

    merge_registries(paths)

    assert (paths.registry / "papers.yaml").read_text(encoding="utf-8").endswith("# by hand\n")


def test_only_limits_the_merge_and_counts_are_printed(paths):
    library(paths, "generation", papers=[paper("a1960"), paper("b1960")])
    taxonomy(paths, "generation", concepts=[{"name": "Heat Rate"}])

    result = invoke("--only", "library")

    assert result.exit_code == 0
    assert "papers: 1 kept of 2, 1 duplicates merged" in result.output
    assert not (paths.registry / "taxonomy.yaml").exists()

    result = invoke("--only", "taxonomy")

    assert result.exit_code == 0
    assert "concepts: 1 kept of 1, 0 duplicates merged" in result.output
    assert "papers" not in result.output


def test_every_reader_of_the_registries_accepts_the_output(paths):
    library(
        paths,
        "generation",
        papers=[paper("a1960", importance="core", pillars=["generation"])],
        reports=[report("eia-2026", year=2026)],
        books=[{"id": "stoft2002", "title": "Power System Economics", "authors": ["Steven Stoft"]}],
        datasets=[{"id": "eia-930", "name": "EIA-930", "what": "Hourly grid data."}],
    )
    taxonomy(
        paths,
        "generation",
        concepts=[{"name": "Heat Rate", "aliases": ["HHV heat rate"], "definition": "Fuel use."}],
        entities=[{"name": "PJM Interconnection", "kind": "market", "aliases": ["PJM"]}],
    )

    merge_registries(paths)

    assert load_papers(paths)[0].pillars == ["generation"]
    assert load_reports(paths)[0].publisher == "EIA"
    library_reader = Library(paths)
    assert library_reader.errors == []
    assert [book.id for book in library_reader.books] == ["stoft2002"]
    assert [dataset.id for dataset in library_reader.datasets] == ["eia-930"]
    assert {"pjm", "heat", "hhv"} <= build_alias_index(load_taxonomy(paths)).keys()
    stubs = create_stubs(paths)
    assert (stubs.created, stubs.errors) == (2, [])


def test_curated_identity_flag_survives_shards_without_default_field_churn(paths):
    library(
        paths,
        "generation",
        papers=[
            paper("curated", year=2005, prefer_registry_metadata=True),
            paper("ordinary", title="Another paper", prefer_registry_metadata=False),
            paper("default", title="Third paper"),
        ],
    )
    merge_registries(paths, only="library")
    rows = {row["id"]: row for row in merged(paths)}
    assert rows["curated"]["prefer_registry_metadata"] is True
    assert "prefer_registry_metadata" not in rows["ordinary"]
    assert "prefer_registry_metadata" not in rows["default"]
    assert next(row for row in load_papers(paths) if row.id == "curated").prefer_registry_metadata
    before = (paths.registry / "papers.yaml").read_bytes()
    merge_registries(paths, only="library")
    assert (paths.registry / "papers.yaml").read_bytes() == before
