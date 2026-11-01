"""Tests for seed notes: one per name, in the right folder, and nothing ever overwritten."""

import json
import shutil
import unicodedata
from datetime import date
from pathlib import Path

import pytest
import typer
import yaml
from typer.testing import CliRunner

from kb import stubs
from kb.commands import stubs as stubs_command
from kb.config import get_paths
from kb.lint import frontmatter_validator
from kb.notes import iter_notes, read_note
from kb.stubs import create_stubs

SCHEMAS = Path(__file__).parents[1] / "schemas"
TODAY = date(2026, 11, 1)
HAND_NOTE = "---\ntitle: Hand\n---\n\nMine.\n"
GUEST_NFC = unicodedata.normalize("NFC", "José García")
GUEST_NFD = unicodedata.normalize("NFD", "José García")

TAXONOMY = {
    "concepts": [
        {
            "name": "Capacity Market",
            "aliases": ["capacity auction", "RPM"],
            "pillars": ["capacity-adequacy"],
            "definition": "An auction that\npays for future capacity.",
        },
        {"name": "Section 45Y/48E", "aliases": ["45Y"]},
    ],
    "entities": [
        {
            "name": "PJM Interconnection",
            "kind": "market",
            "aliases": ["PJM"],
            "pillars": ["regional-markets"],
            "note": "The largest RTO.",
        },
        {"name": "FERC", "kind": "agency"},
        {"name": "Vistra", "kind": "company"},
        {"name": "NERC", "kind": "organization"},
        {"name": "Jigar Shah", "kind": "person", "aliases": ["Shah"]},
        {"name": "Federal Power Act", "kind": "law"},
        {"name": "Winter Storm Uri", "kind": "event"},
    ],
}


@pytest.fixture
def paths(tmp_path, monkeypatch):
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    paths = get_paths()
    paths.registry.mkdir(parents=True)
    shutil.copytree(SCHEMAS, paths.schemas)
    (paths.registry / "taxonomy.yaml").write_text(yaml.safe_dump(TAXONOMY), encoding="utf-8")
    return paths


def write_host(paths):
    (paths.registry / "podcasts.yaml").write_text(
        yaml.safe_dump(
            {"shows": [{"id": "gridtalk", "name": "Grid Talk", "hosts": ["Ann Rivera"]}]}
        ),
        encoding="utf-8",
    )


def write_mined(paths, episode_id, guests):
    paths.mined_episodes.mkdir(parents=True, exist_ok=True)
    path = paths.mined_episodes / f"{episode_id}.json"
    path.write_text(json.dumps({"guests": guests}), encoding="utf-8")
    return path


def guest(name, role=None, org=None):
    return {"name": name, "role": role, "org": org}


def titles(paths):
    return sorted(path.stem for path in iter_notes(paths.vault))


@pytest.mark.parametrize(
    ("folder", "title"),
    [
        ("10 Concepts", "Capacity Market"),
        ("20 Markets", "PJM Interconnection"),
        ("30 Actors/Agencies", "FERC"),
        ("30 Actors/Companies", "Vistra"),
        ("30 Actors/Organizations", "NERC"),
        ("30 Actors/People", "Jigar Shah"),
        ("40 Rules and Events/Laws and Orders", "Federal Power Act"),
        ("40 Rules and Events/Events", "Winter Storm Uri"),
    ],
)
def test_each_kind_lands_in_its_folder(paths, folder, title):
    create_stubs(paths, today=TODAY)
    assert (paths.vault / folder / f"{title}.md").is_file()


def test_a_concept_seed_follows_the_vault_template(paths):
    create_stubs(paths, today=TODAY)
    note = read_note(paths.concepts / "Capacity Market.md")
    assert note.meta == {
        "type": "concept",
        "title": "Capacity Market",
        "aliases": ["capacity auction", "RPM"],
        "pillars": ["capacity-adequacy"],
        "tags": ["pillar/capacity-adequacy"],
        "status": "seed",
        "created": "2026-11-01",
        "updated": "2026-11-01",
        "sources": [],
    }


def test_the_definition_opens_the_note_as_a_single_line_quote(paths):
    create_stubs(paths, today=TODAY)
    note = read_note(paths.concepts / "Capacity Market.md")
    assert note.body == "> An auction that pays for future capacity."


def test_an_entity_seed_uses_its_note_as_the_opening_quote(paths):
    create_stubs(paths, today=TODAY)
    note = read_note(paths.markets / "PJM Interconnection.md")
    assert note.meta["type"] == "market"
    assert note.body == "> The largest RTO."


def test_a_name_with_no_description_gets_an_empty_body(paths):
    create_stubs(paths, today=TODAY)
    assert read_note(paths.actors / "Agencies" / "FERC.md").body == ""


def test_seeds_carry_no_generated_flag_because_render_does_not_own_them(paths):
    create_stubs(paths, today=TODAY)
    assert "generated" not in read_note(paths.concepts / "Capacity Market.md").meta


def test_every_seed_satisfies_the_frontmatter_schema(paths):
    write_host(paths)
    write_mined(paths, "ep", [guest("Ben Okafor", "Analyst", "Example Research")])
    create_stubs(paths, from_mined=True, today=TODAY)
    validator = frontmatter_validator(paths)
    notes = list(iter_notes(paths.vault))
    assert len(notes) == 11
    for path in notes:
        assert list(validator.iter_errors(read_note(path).meta)) == [], path


def test_a_name_with_forbidden_characters_keeps_its_spelling_as_an_alias(paths):
    create_stubs(paths, today=TODAY)
    note = read_note(paths.concepts / "Section 45Y 48E.md")
    assert note.meta["title"] == "Section 45Y 48E"
    assert note.meta["aliases"] == ["Section 45Y/48E", "45Y"]


# Never overwrite


def write_note_by_hand(path, text=HAND_NOTE):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_an_existing_note_is_never_overwritten(paths):
    mine = write_note_by_hand(paths.concepts / "Capacity Market.md")
    result = create_stubs(paths, today=TODAY)
    assert mine.read_text(encoding="utf-8") == HAND_NOTE
    assert result.existing == 1


@pytest.mark.parametrize("folder", ["30 Actors/Companies", "70 Field Guides"])
@pytest.mark.parametrize(("file_form", "name_form"), [("NFD", "NFC"), ("NFC", "NFD")])
def test_a_taxonomy_name_in_another_unicode_form_counts_as_existing(
    paths, folder, file_form, name_form
):
    name = "Hydro-Québec"
    taxonomy = {"entities": [{"name": unicodedata.normalize(name_form, name), "kind": "company"}]}
    (paths.registry / "taxonomy.yaml").write_text(
        yaml.safe_dump(taxonomy, allow_unicode=True), encoding="utf-8"
    )
    stem = unicodedata.normalize(file_form, name)
    mine = write_note_by_hand(paths.vault / folder / f"{stem}.md")
    result = create_stubs(paths, today=TODAY)
    assert (result.created, result.existing) == (0, 1)
    assert mine.read_text(encoding="utf-8") == HAND_NOTE
    assert len(titles(paths)) == 1


def test_a_mined_guest_in_another_unicode_form_keeps_the_hand_written_note(paths):
    mine = write_note_by_hand(paths.actors / "People" / f"{GUEST_NFC}.md")
    write_mined(paths, "ep", [guest(GUEST_NFD, "Analyst")])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert mine.read_text(encoding="utf-8") == HAND_NOTE


@pytest.mark.parametrize("stem", [GUEST_NFC, GUEST_NFD])
def test_a_guest_in_either_form_finds_a_note_in_another_folder(paths, stem):
    write_note_by_hand(paths.field_guides / f"{stem}.md")
    write_mined(paths, "ep", [guest(GUEST_NFC), guest(GUEST_NFD)])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert not any((paths.actors / "People").glob("Jos*"))


def test_a_note_that_appears_during_the_run_is_never_overwritten(paths, monkeypatch):
    mine = write_note_by_hand(paths.concepts / "Capacity Market.md")
    monkeypatch.setattr(stubs, "iter_notes", lambda vault: iter(()))
    result = create_stubs(paths, today=TODAY)
    assert mine.read_text(encoding="utf-8") == HAND_NOTE
    assert result.existing == 1


def test_a_note_in_another_folder_counts_as_existing(paths):
    write_note_by_hand(paths.field_guides / "Capacity Market.md")
    create_stubs(paths, today=TODAY)
    assert not (paths.concepts / "Capacity Market.md").exists()


def test_the_existence_check_ignores_case_as_obsidian_does(paths):
    write_note_by_hand(paths.insights / "capacity MARKET.md")
    create_stubs(paths, today=TODAY)
    assert "Capacity Market" not in titles(paths)


def test_a_second_run_creates_nothing_and_changes_nothing(paths):
    first = create_stubs(paths, today=TODAY)
    before = {path: path.read_bytes() for path in iter_notes(paths.vault)}
    second = create_stubs(paths, today=date(2027, 1, 1))
    assert (first.created, second.created) == (9, 0)
    assert second.existing == 9
    assert {path: path.read_bytes() for path in iter_notes(paths.vault)} == before


def test_two_names_with_one_sanitized_title_make_one_note(paths):
    taxonomy = {"concepts": [{"name": "Order 2023/A"}, {"name": "Order 2023 A"}]}
    (paths.registry / "taxonomy.yaml").write_text(yaml.safe_dump(taxonomy), encoding="utf-8")
    result = create_stubs(paths, today=TODAY)
    assert (result.created, result.existing) == (1, 1)
    assert titles(paths) == ["Order 2023 A"]


def test_a_killed_run_resumes_with_no_duplicates(paths, monkeypatch):
    real_write = stubs.write_new_note
    written = []

    def die_after_three(path, meta, body):
        if len(written) == 3:
            raise KeyboardInterrupt
        written.append(path)
        return real_write(path, meta, body)

    monkeypatch.setattr(stubs, "write_new_note", die_after_three)
    with pytest.raises(KeyboardInterrupt):
        create_stubs(paths, today=TODAY)
    monkeypatch.setattr(stubs, "write_new_note", real_write)

    result = create_stubs(paths, today=TODAY)
    assert (result.created, result.existing) == (6, 3)
    assert len(titles(paths)) == 9


def test_one_failed_write_does_not_abort_the_batch(paths, monkeypatch):
    real_write = stubs.write_new_note

    def fail_for_ferc(path, meta, body):
        if path.stem == "FERC":
            raise OSError("disk says no")
        return real_write(path, meta, body)

    monkeypatch.setattr(stubs, "write_new_note", fail_for_ferc)
    result = create_stubs(paths, today=TODAY)
    assert result.created == 8
    assert [error.split(":")[0] for error in result.errors] == ["FERC"]


def test_an_empty_taxonomy_creates_nothing(paths):
    (paths.registry / "taxonomy.yaml").unlink()
    assert create_stubs(paths, today=TODAY).created == 0


# --from-mined


def test_guests_are_only_created_on_request(paths):
    write_mined(paths, "ep", [guest("Ben Okafor")])
    create_stubs(paths, today=TODAY)
    assert "Ben Okafor" not in titles(paths)


def test_mined_guests_get_person_seeds(paths):
    write_mined(paths, "ep", [guest("Ben Okafor", "Analyst", "Example Research")])
    create_stubs(paths, from_mined=True, today=TODAY)
    note = read_note(paths.actors / "People" / "Ben Okafor.md")
    assert note.meta["type"] == "person"
    assert note.meta["status"] == "seed"
    assert note.body == "> Analyst, Example Research."


def test_a_guest_with_no_role_or_org_gets_an_empty_body(paths):
    write_mined(paths, "ep", [guest("Ben Okafor")])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert read_note(paths.actors / "People" / "Ben Okafor.md").body == ""


def test_show_hosts_get_person_seeds(paths):
    # A show note links its hosts whether or not anything has been mined.
    write_host(paths)
    create_stubs(paths, today=TODAY)
    note = read_note(paths.actors / "People" / "Ann Rivera.md")
    assert note.meta["type"] == "person"
    assert note.body == "> Host of Grid Talk."


def test_a_guest_in_two_episodes_gets_one_seed(paths):
    write_mined(paths, "a", [guest("Ben Okafor", "Analyst")])
    write_mined(paths, "b", [guest("ben okafor", "Director")])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert read_note(paths.actors / "People" / "Ben Okafor.md").body == "> Analyst."
    assert "ben okafor" not in titles(paths)


def test_a_host_who_is_also_a_guest_gets_one_seed(paths):
    write_host(paths)
    write_mined(paths, "a", [guest("Ann Rivera", "Host")])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert titles(paths).count("Ann Rivera") == 1


@pytest.mark.parametrize("spelling", ["Jigar Shah", "JIGAR SHAH", "Jigar-Shah", "Shah"])
def test_a_guest_the_taxonomy_already_names_gets_no_second_note(paths, spelling):
    write_mined(paths, "ep", [guest(spelling)])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert read_note(paths.actors / "People" / "Jigar Shah.md").meta["aliases"] == ["Shah"]
    assert sum(1 for _ in (paths.actors / "People").glob("*.md")) == 1


def test_a_guest_name_is_sanitized_like_the_link_that_points_at_it(paths):
    write_mined(paths, "ep", [guest("Dr. Foo/Bar.")])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert (paths.actors / "People" / "Dr. Foo Bar.md").is_file()


@pytest.mark.parametrize("content", ["{broken", "[1, 2]", '{"no_guests": true}'])
def test_a_bad_extraction_is_reported_and_the_rest_still_run(paths, content):
    write_mined(paths, "good", [guest("Ben Okafor")])
    (paths.mined_episodes / "a-bad.json").write_text(content, encoding="utf-8")
    result = create_stubs(paths, from_mined=True, today=TODAY)
    assert "Ben Okafor" in titles(paths)
    assert [error.split(":")[0] for error in result.errors] == ["a-bad.json"]


def test_a_guest_spelled_in_two_unicode_forms_gets_one_seed_named_in_nfc(paths):
    write_host(paths)
    write_mined(paths, "a", [guest(GUEST_NFD, "Analyst")])
    write_mined(paths, "b", [guest(GUEST_NFC, "Director")])
    create_stubs(paths, from_mined=True, today=TODAY)
    people = sorted(path.stem for path in (paths.actors / "People").glob("*.md"))
    assert people == ["Ann Rivera", "Jigar Shah", GUEST_NFC]


@pytest.mark.parametrize("name", [None, 5, ["Ben"], "", "   ", "???"])
def test_a_guest_with_no_usable_name_costs_that_guest_alone(paths, name):
    write_mined(paths, "a-bad", [guest(name), guest("Ben Okafor")])
    write_mined(paths, "good", [guest("Cara Diaz")])
    result = create_stubs(paths, from_mined=True, today=TODAY)
    assert {"Ben Okafor", "Cara Diaz", "Capacity Market"} <= set(titles(paths))
    assert "Untitled" not in titles(paths)
    assert [error.split(":")[0] for error in result.errors] == ["a-bad.json"]


@pytest.mark.parametrize("entry", [None, "Ben Okafor", 5, {"role": "Analyst"}])
def test_a_wrong_shaped_guest_costs_that_guest_alone(paths, entry):
    write_mined(paths, "a-bad", [entry, guest("Cara Diaz")])
    result = create_stubs(paths, from_mined=True, today=TODAY)
    assert "Cara Diaz" in titles(paths)
    assert [error.split(":")[0] for error in result.errors] == ["a-bad.json"]


@pytest.mark.parametrize("extra", [{"role": 5, "org": ["Example"]}, {}])
def test_a_guest_with_unusable_details_still_gets_a_seed(paths, extra):
    write_mined(paths, "ep", [{"name": "Ben Okafor", **extra}])
    result = create_stubs(paths, from_mined=True, today=TODAY)
    assert result.errors == []
    assert read_note(paths.actors / "People" / "Ben Okafor.md").body == ""


def test_a_null_guest_list_is_reported_and_the_rest_still_run(paths):
    write_mined(paths, "a-bad", None)
    result = create_stubs(paths, from_mined=True, today=TODAY)
    assert "Capacity Market" in titles(paths)
    assert [error.split(":")[0] for error in result.errors] == ["a-bad.json"]


@pytest.mark.parametrize(
    "content", ["shows: [", "shows:\n  - Just a name\n", "- A top-level list\n", "shows: 5\n"]
)
def test_a_bad_show_registry_costs_the_hosts_alone(paths, content):
    (paths.registry / "podcasts.yaml").write_text(content, encoding="utf-8")
    write_mined(paths, "ep", [guest("Ben Okafor")])
    result = create_stubs(paths, from_mined=True, today=TODAY)
    assert {"Ben Okafor", "Capacity Market"} <= set(titles(paths))
    assert [error.split(":")[0] for error in result.errors] == ["podcasts.yaml"]


def test_a_mined_role_cannot_act_as_markup_in_a_seed(paths):
    write_mined(paths, "ep", [guest("Ben Okafor", "[[Fake Note]]", "<!-- Example")])
    create_stubs(paths, from_mined=True, today=TODAY)
    note = read_note(paths.actors / "People" / "Ben Okafor.md")
    assert note.body == r"> \[\[Fake Note\]\], \<\!\-\- Example."


def test_link_syntax_in_a_name_stays_out_of_the_aliases(paths):
    write_mined(paths, "ep", [guest("Ben [[Fake Note]]")])
    create_stubs(paths, from_mined=True, today=TODAY)
    assert read_note(paths.actors / "People" / "Ben Fake Note.md").meta["aliases"] == []


def test_a_host_with_an_empty_name_gets_no_note(paths):
    (paths.registry / "podcasts.yaml").write_text(
        "shows:\n  - id: gridtalk\n    name: Grid Talk\n    hosts: ['']\n", encoding="utf-8"
    )
    create_stubs(paths, from_mined=True, today=TODAY)
    assert "Untitled" not in titles(paths)


# CLI


def run_cli(*args):
    parent = typer.Typer()
    parent.callback()(lambda: None)
    parent.add_typer(stubs_command.app, name=stubs_command.NAME)
    return CliRunner().invoke(parent, ["stubs", "run", *args])


def test_cli_prints_a_one_line_summary(paths):
    result = run_cli()
    assert result.exit_code == 0
    assert result.output.splitlines() == ["stubs: 9 created, 0 existing, 0 errors"]


def test_cli_from_mined_flag_adds_people(paths):
    write_host(paths)
    write_mined(paths, "ep", [guest("Ben Okafor")])
    result = run_cli("--from-mined")
    assert result.output.splitlines() == ["stubs: 11 created, 0 existing, 0 errors"]


def test_cli_one_null_guest_still_seeds_everything_else(paths):
    write_host(paths)
    write_mined(paths, "ep", [guest(None), guest("Ben Okafor")])
    result = run_cli("--from-mined")
    assert result.exit_code == 1
    assert result.output.splitlines()[-1] == "stubs: 11 created, 0 existing, 1 errors"


def test_cli_reports_errors_and_exits_nonzero(paths):
    write_host(paths)
    (paths.mined_episodes).mkdir(parents=True)
    (paths.mined_episodes / "bad.json").write_text("{", encoding="utf-8")
    result = run_cli("--from-mined")
    assert result.exit_code == 1
    assert result.output.splitlines()[0].startswith("error: bad.json: ")
    assert result.output.splitlines()[-1] == "stubs: 10 created, 0 existing, 1 errors"
