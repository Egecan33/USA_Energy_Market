"""Tests for vault health: link resolution, graph, lint, search, stats and their CLIs."""

import json
import os
import shutil
import sqlite3
import subprocess
import sys
import threading
import time
from datetime import date
from pathlib import Path

import pytest
import typer
from typer.testing import CliRunner

from kb.commands import graph as graph_command
from kb.commands import lint as lint_command
from kb.commands import search as search_command
from kb.commands import stats as stats_command
from kb.config import get_paths
from kb.graph import build_graph, load_vault, note_links, strip_code, write_report
from kb.lint import run_lint
from kb.notes import find_wikilinks, read_note, write_note
from kb.render import render_vault
from kb.search import _rows, build_index, sanitize_query, search
from kb.stats import STATS_END, STATS_START, append_log, refresh, replace_regions
from kb.textutil import safe_title

FIXTURE_ROOT = Path(__file__).parent / "fixtures" / "health_vault"
SCHEMAS = Path(__file__).parents[1] / "schemas"
TRANSCRIPT = "Volts 2024-05-22 Capacity (Transcript)"


@pytest.fixture
def paths(tmp_path, monkeypatch):
    root = tmp_path / "repo"
    shutil.copytree(FIXTURE_ROOT, root)
    shutil.copytree(SCHEMAS, root / "schemas")
    monkeypatch.setenv("KB_ROOT", str(root))
    return get_paths()


def add_note(paths, relative, body="", **meta):
    """Write a note with valid default frontmatter. Keyword arguments override it."""
    path = paths.vault / relative
    defaults = {
        "type": "concept",
        "title": path.stem,
        "status": "draft",
        "created": date(2026, 1, 10),
        "updated": date(2026, 1, 10),
    }
    write_note(path, defaults | meta, body)
    return path


def write_raw(paths, relative, text):
    path = paths.vault / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def invoke(module, *args):
    parent = typer.Typer()
    parent.callback()(lambda: None)
    parent.add_typer(module.app, name=module.NAME)
    return CliRunner().invoke(parent, [module.NAME, *args])


# Link resolution


@pytest.mark.parametrize(
    "target",
    [
        "Capacity Market",
        "capacity market",
        "CAPACITY MARKET",
        "10 Concepts/Capacity Market",
        "10 concepts/capacity market",
        "10 Concepts/Capacity Market.md",
        "Capacity Market.md",
    ],
)
def test_resolve_matches_obsidian_by_stem_or_vault_path_ignoring_case(paths, target):
    vault = load_vault(paths)
    assert vault.resolve(target) == paths.concepts / "Capacity Market.md"


def test_resolve_rejects_a_missing_note_and_a_wrong_folder(paths):
    vault = load_vault(paths)
    assert vault.resolve("No Such Note") is None
    assert vault.resolve("20 Markets/Capacity Market") is None


def test_resolve_finds_attachments_only_by_their_full_name(paths):
    write_raw(paths, "00 Atlas/Energy Map.canvas", "{}")
    vault = load_vault(paths)
    assert vault.resolve("energy map.canvas") == paths.atlas / "Energy Map.canvas"
    assert vault.resolve("Energy Map") is None


def test_note_links_skip_fenced_and_inline_code(paths):
    body = "Real [[A]].\n\n```\n[[B]]\n```\n\n~~~md\n[[C]]\n~~~\n\nInline `[[D]]` and ``[[E]]``.\n"
    add_note(paths, "10 Concepts/Coded.md", body)
    note = next(n for n in load_vault(paths).notes if n.title == "Coded")
    assert [link.target for link in note_links(note)] == ["A"]


def test_note_links_skip_a_tilde_fence_in_a_note_without_backticks(paths):
    add_note(paths, "10 Concepts/Coded.md", "Real [[A]].\n\n~~~\n[[B]]\n~~~\n")
    note = next(n for n in load_vault(paths).notes if n.title == "Coded")
    assert [link.target for link in note_links(note)] == ["A"]


def test_note_links_treat_an_unclosed_fence_as_code_to_the_end(paths):
    add_note(paths, "10 Concepts/Coded.md", "Real [[A]].\n\n```\n[[B]]\n")
    note = next(n for n in load_vault(paths).notes if n.title == "Coded")
    assert [link.target for link in note_links(note)] == ["A"]


def test_note_links_include_nested_frontmatter_values(paths):
    add_note(paths, "10 Concepts/Linked.md", extra={"deep": ["[[Nested]]"]}, sources=["[[Paper]]"])
    note = next(n for n in load_vault(paths).notes if n.title == "Linked")
    assert {link.target for link in note_links(note)} == {"Nested", "Paper"}


def test_note_links_drop_the_backslash_of_a_table_escaped_pipe(paths):
    add_note(paths, "10 Concepts/Table.md", "| [[Note A\\|a]] | [[Note B#^t000001\\|b]] |")
    note = next(n for n in load_vault(paths).notes if n.title == "Table")
    links = note_links(note)
    assert [(link.target, link.anchor) for link in links] == [
        ("Note A", None),
        ("Note B", "^t000001"),
    ]


def test_a_note_with_bad_frontmatter_stays_a_link_target_and_is_recorded(paths):
    bad = write_raw(paths, "10 Concepts/Broken YAML.md", "---\na: [unclosed\n---\n\nBody.\n")
    vault = load_vault(paths)
    assert vault.resolve("Broken YAML") == bad
    assert bad in vault.errors
    assert bad in [note.path for note in vault.notes]


def test_an_impossible_yaml_date_is_recorded_instead_of_raising(paths):
    bad = write_raw(paths, "10 Concepts/Bad Date.md", "---\ncreated: 2026-13-45\n---\n\nBody.\n")
    assert bad in load_vault(paths).errors


def test_undecodable_bytes_are_recorded_instead_of_raising(paths):
    bad = paths.concepts / "Latin1.md"
    bad.write_bytes("---\ntitle: caf\xe9\n---\n".encode("latin-1"))
    assert bad in load_vault(paths).errors


def test_obsidian_templates_are_not_notes(paths):
    write_raw(paths, "90 System/Templates/Concept.md", "---\ntitle: {{title}}\n---\n\n[[{{x}}]]\n")
    assert not [note for note in load_vault(paths).notes if "Templates" in note.path.parts]


def test_a_missing_vault_is_empty(paths):
    shutil.rmtree(paths.vault)
    assert load_vault(paths).notes == []


# Code in Markdown


def live_links(body):
    return [link.target for link in find_wikilinks(strip_code(body))]


@pytest.mark.parametrize(
    "body",
    [
        # A fence opens inside a list item or blockquote, and closes there.
        "- ```sql\n  [[Code]]\n  ```\n\n[[Live]]",
        "1. ```\n   [[Code]]\n   ```\n\n[[Live]]",
        "* ~~~\n  [[Code]]\n  ~~~\n\n[[Live]]",
        "> ```\n> [[Code]]\n> ```\n\n[[Live]]",
        ">```\n>[[Code]]\n>```\n\n[[Live]]",
        "> ~~~\n> [[Code]]\n> ~~~\n\n[[Live]]",
        "> - ```\n>   [[Code]]\n>   ```\n\n[[Live]]",
        "- > ```\n  > [[Code]]\n  > ```\n\n[[Live]]",
        "- item\n\n  ```\n  [[Code]]\n  ```\n\n[[Live]]",
        "- ```\n  [[Code]]\n\n  [[Code]]\n  ```\n\n[[Live]]",
        # An unclosed fence ends with its container, not with the note.
        "- ```\n  [[Code]]\n\n[[Live]]",
        "> ```\n> [[Code]]\n\n[[Live]]",
        "> ```\n> [[Code]]\n[[Live]]",
        # What may open and close a fence.
        "text\n```\n[[Code]]\n```\n[[Live]]",
        "   ```\n[[Code]]\n   ```\n[[Live]]",
        "````\n[[Code]]\n```\n[[Code]]\n````\n[[Live]]",
        "```\n[[Code]]\n~~~\n[[Code]]\n```\n[[Live]]",
        "```\n[[Code]]\n``` not a close\n[[Code]]\n```\n[[Live]]",
        "```\n[[Code]]\n    ```\n[[Code]]\n```\n[[Live]]",
        "~~~ has ` in its info\n[[Code]]\n~~~\n[[Live]]",
        # Spans may wrap lines, and backticks in them never count as escapes.
        "`[[Code]]\n[[Code]]` [[Live]]",
        "``[[Code]]\n[[Code]]`` [[Live]]",
        "- a `[[Code]]\n  [[Code]]` [[Live]]",
        "> a `[[Code]]\n> [[Code]]` [[Live]]",
        "> a `[[Code]]\n[[Code]]` [[Live]]",
        "# Title `[[Code]]` [[Live]]",
        "`` ` [[Code]] ` `` [[Live]]",
        "`[[Code]]\\` [[Live]] `b`",
        "\\\\`[[Code]]` [[Live]]",
        "\\``[[Code]]` [[Live]]",
        # Indented code needs a block of its own, and is measured inside its container.
        "Para\n\n    [[Code]]\n\n[[Live]]",
        "Para\n\n\t[[Code]]\n\n[[Live]]",
        "# Heading\n    [[Code]]\n\n[[Live]]",
        "```\nfence\n```\n    [[Code]]\n\n[[Live]]",
        ">     [[Code]]\n\n[[Live]]",
        "- item\n\n      [[Code]]\n\n[[Live]]",
        "1. item\n\n       [[Code]]\n\n[[Live]]",
        "-     [[Code]]\n\n[[Live]]",
        # A number that cannot interrupt a paragraph opens no list to indent inside.
        "Para\n2. text\n\n    [[Code]]\n\n[[Live]]",
        # Nor does a thematic break.
        "- - -\n\n    [[Code]]\n\n[[Live]]",
        "* * *\n\n    [[Code]]\n\n[[Live]]",
        # A list item can start with at most one blank line.
        "- \n\n    [[Code]]\n\n[[Live]]",
        "> - \n>\n>     [[Code]]\n\n[[Live]]",
        # A non-breaking space is text, so it does not close a fence.
        "```\n[[Code]]\n```\u00a0\n[[Code]]\n```\n[[Live]]",
    ],
)
def test_strip_code_drops_only_the_code(body):
    assert live_links(body) == ["Live"]


@pytest.mark.parametrize(
    "body",
    [
        # Not fences.
        "```x``` is a span\n\n[[Live]]",
        "``` a`b\n\n[[Live]]",
        "``\n\n[[Live]]\n\n``",
        "~~\n\n[[Live]]",
        # Backslashes escape backticks outside code.
        "\\`[[Live]]\\`",
        "\\``[[Live]]\\``",
        # Runs of different lengths never pair up.
        "``[[Live]]`",
        "`[[Live]]``",
        # A span never leaves its block.
        "`open\n\n[[Live]]\n\nclose`",
        "`open\n# [[Live]]\nclose`",
        "`open\n---\n[[Live]]\n---\nclose`",
        "`open\n===\n[[Live]] close`",
        "`open\n- [[Live]]\n- close`",
        "`open\n> [[Live]]\n\nclose`",
        "> `open\n\n[[Live]] close`",
        "- `open\n- [[Live]]`",
        "| a ` b |\n| [[Live]] |\n| c ` d |",
        # A setext underline needs a paragraph above it, and is otherwise plain text.
        "===\n    [[Live]]",
        "--\n    [[Live]]",
        "> =\n>     [[Live]]",
        # An empty item stays open, so its content may be indented.
        "- \n    [[Live]]",
        # Indentation that continues text is not code.
        "Para\n    [[Live]]",
        "   [[Live]]",
        "- item\n    [[Live]]",
        "- item\n\n    [[Live]]",
        "1. item\n\n    [[Live]]",
        "10. item\n\n    [[Live]]",
        "- a\n    - [[Live]]",
        "- a\n\t- [[Live]]",
        "- a\n\n    - [[Live]]",
        "> para\n    [[Live]]",
        "- a\n\n  b\n      [[Live]]",
    ],
)
def test_strip_code_keeps_text_that_only_looks_like_code(body):
    assert live_links(body) == ["Live"]


def test_strip_code_leaves_a_note_without_code_alone():
    text = "# Title\n\nSome [[Link]] text. ^block\n\n- item\n"
    assert strip_code(text) is text


def test_a_fence_in_a_list_item_does_not_hide_the_rest_of_the_note(paths):
    body = "- ```sql\n  select 1\n  ```\n\n[[Target Note]] and [[Missing Note]]"
    add_note(paths, "60 Playbooks/Query.md", body, type="playbook")
    add_note(paths, "10 Concepts/Target Note.md")
    result = run_lint(paths)
    assert rules(result, "Query") == ["broken-link"]
    assert rules(result, "Target Note", "warning") == []


def test_a_line_opening_with_a_span_does_not_hide_a_broken_link(paths):
    add_note(paths, "10 Concepts/Spanned.md", "```inline``` here\n\n[[Does Not Exist]]")
    assert rules(run_lint(paths), "Spanned") == ["broken-link"]


def test_a_line_opening_with_a_span_does_not_hide_a_block_id(paths):
    add_note(paths, "10 Concepts/Target.md", "```x``` here\n\nReal para ^abc123\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Target#^abc123]]")
    assert rules(run_lint(paths), "Linker") == []


def test_escaped_backticks_do_not_hide_a_broken_link(paths):
    add_note(paths, "10 Concepts/Escaped.md", "\\`[[Missing Note]]\\`")
    assert rules(run_lint(paths), "Escaped") == ["broken-link"]


@pytest.mark.parametrize(
    "body",
    [
        "> ```\n> [[Missing Note]]\n> ```",
        "`first [[Missing Note]]\nsecond`",
        "Para.\n\n    [[Missing Note]]",
    ],
)
def test_a_link_in_code_is_not_a_broken_link(paths, body):
    add_note(paths, "10 Concepts/Coded.md", body)
    assert rules(run_lint(paths), "Coded") == []


# Graph


def test_graph_nodes_and_edges_include_frontmatter_links(paths):
    graph = build_graph(load_vault(paths))
    assert len(graph.notes) == 11
    transcript = next(path for path in graph.notes if path.stem == TRANSCRIPT)
    episode = transcript.parents[2] / "Episodes" / "Volts" / "Volts 2024-05-22 Capacity.md"
    assert episode in graph.outbound[transcript]  # only via frontmatter `episode:`
    assert transcript in graph.inbound[episode]


def test_graph_ignores_self_links_and_unresolved_links(paths):
    path = add_note(paths, "10 Concepts/Selfish.md", "[[Selfish]] and [[Nowhere]].")
    graph = build_graph(load_vault(paths))
    assert graph.outbound[path] == set()
    assert graph.inbound[path] == set()


def test_graph_counts_repeated_links_once(paths):
    source = add_note(paths, "10 Concepts/Echo.md", "[[Henry Hub]], [[henry hub]], [[Henry Hub]]")
    graph = build_graph(load_vault(paths))
    assert graph.outbound[source] == {paths.concepts / "Henry Hub.md"}


def test_orphans_have_no_inbound_links_and_home_is_exempt(paths):
    assert [path.stem for path in build_graph(load_vault(paths)).orphans()] == ["Lonely Note"]


def test_a_note_with_only_outbound_links_is_an_orphan(paths):
    add_note(paths, "50 Insights/Unreferenced.md", "See [[Henry Hub]].")
    orphans = build_graph(load_vault(paths)).orphans()
    assert "Unreferenced" in [path.stem for path in orphans]


def test_components_are_weakly_connected_and_largest_first(paths):
    components = build_graph(load_vault(paths)).components()
    assert [len(component) for component in components] == [8, 2, 1]
    assert {path.stem for path in components[1]} == {"Gas Basis", "Henry Hub"}
    assert [path.stem for path in components[2]] == ["Lonely Note"]


def test_a_one_way_link_joins_two_components(paths):
    add_note(paths, "10 Concepts/Connector.md", "[[Henry Hub]] and [[Lonely Note]].")
    assert [len(c) for c in build_graph(load_vault(paths)).components()] == [8, 4]


def test_hubs_rank_by_distinct_neighbours_and_exclude_transcripts(paths):
    hubs = build_graph(load_vault(paths)).hubs()
    assert hubs[0] == ("Locational Marginal Pricing", 5)
    assert hubs[1] == ("Wholesale Markets", 4)
    titles = [title for title, _ in hubs]
    assert TRANSCRIPT not in titles
    assert "Home" in titles  # one neighbour, fewer than the excluded transcript's three


def test_hubs_leave_out_unlinked_notes(paths):
    assert "Lonely Note" not in [title for title, _ in build_graph(load_vault(paths)).hubs()]


def test_bridges_are_notes_whose_removal_splits_a_component(paths):
    assert build_graph(load_vault(paths)).bridges() == [
        ("Locational Marginal Pricing", 3),
        ("Wholesale Markets", 1),
    ]


def test_bridge_score_counts_notes_cut_off_from_the_largest_remainder(paths):
    for index in range(3):
        add_note(paths, f"10 Concepts/Left {index}.md", "[[Middle]]")
        add_note(paths, f"10 Concepts/Right {index}.md", "[[Middle]]")
    add_note(paths, "10 Concepts/Middle.md", "[[Left 0]]")
    bridges = dict(build_graph(load_vault(paths)).bridges())
    assert bridges["Middle"] == 5  # a star: six leaves, one survives as the largest remainder


def test_a_cycle_has_no_bridges(paths):
    for name, target in [("A", "B"), ("B", "C"), ("C", "A")]:
        add_note(paths, f"20 Markets/{name}.md", f"[[{target}]]")
    assert not {"A", "B", "C"} & set(dict(build_graph(load_vault(paths)).bridges()))


def test_graph_analysis_survives_a_chain_deeper_than_the_recursion_limit(paths):
    for index in range(1500):
        add_note(paths, f"20 Markets/Chain {index}.md", f"[[Chain {index + 1}]]")
    add_note(paths, "20 Markets/Chain 1500.md")
    graph = build_graph(load_vault(paths))
    assert len(graph.components()[0]) == 1501
    assert graph.bridges()[0] == ("Chain 750", 750)


def test_system_notes_do_not_touch_the_graph(paths):
    catalog = "\n".join(f"- [[{note.title}]]" for note in load_vault(paths).notes)
    add_note(paths, "90 System/Index.md", catalog, type="system")
    add_note(paths, "90 System/Log.md", "- 2026-01-10 touched [[Lonely Note]]", type="system")
    graph = build_graph(load_vault(paths))
    assert len(graph.notes) == 11
    assert [path.stem for path in graph.orphans()] == ["Lonely Note"]
    assert [len(component) for component in graph.components()] == [8, 2, 1]


def test_graph_cli_writes_the_manifest_and_prints_a_summary(paths):
    result = invoke(graph_command, "run")
    assert result.exit_code == 0
    lines = result.output.splitlines()
    assert "nodes: 11" in lines
    assert any(line.startswith("edges: ") for line in lines)
    assert "orphans: 1 (Lonely Note)" in lines
    assert "components: 3 (8, 2, 1)" in lines
    assert any(line.startswith("hubs: Locational Marginal Pricing (5)") for line in lines)
    assert any(line.startswith("bridges: Locational Marginal Pricing (3)") for line in lines)
    manifest = json.loads((paths.manifests / "graph.json").read_text(encoding="utf-8"))
    assert manifest["summary"]["orphans"] == ["Lonely Note"]
    assert {"path", "title", "type"} <= manifest["nodes"][0].keys()
    assert {"source", "target"} <= manifest["edges"][0].keys()
    assert [len(component) for component in manifest["components"]] == [8, 2, 1]


def test_graph_cli_json_prints_the_summary(paths):
    result = invoke(graph_command, "run", "--json")
    assert result.exit_code == 0
    summary = json.loads(result.output)
    assert summary["nodes"] == 11
    assert summary["components"] == [8, 2, 1]
    assert summary["hubs"][0] == {"title": "Locational Marginal Pricing", "links": 5}
    assert summary["bridges"][0] == {"title": "Locational Marginal Pricing", "cuts_off": 3}


def test_graph_cli_prints_clean_lines_for_an_empty_vault(paths):
    shutil.rmtree(paths.vault)
    result = invoke(graph_command, "run")
    assert result.exit_code == 0
    assert result.output.splitlines() == [
        "nodes: 0",
        "edges: 0",
        "orphans: 0",
        "components: 0",
        "hubs: none",
        "bridges: none",
    ]


def test_every_group_is_mounted_on_the_real_cli():
    from kb.cli import app

    assert {"lint", "search", "graph", "stats"} <= {g.name for g in app.registered_groups}


def test_graph_manifest_is_byte_stable_between_runs(paths):
    invoke(graph_command, "run")
    first = (paths.manifests / "graph.json").read_bytes()
    invoke(graph_command, "run")
    assert (paths.manifests / "graph.json").read_bytes() == first


# Lint


def rules(result, stem, level="error"):
    """Rule names reported for one note, at one level."""
    return sorted(
        issue.rule
        for issue in result.issues
        if issue.level == level and Path(issue.path).stem == stem
    )


def test_the_clean_fixture_vault_has_no_errors(paths):
    result = run_lint(paths)
    assert result.errors == []
    assert result.notes == 11
    assert [(issue.rule, Path(issue.path).stem) for issue in result.warnings] == [
        ("orphan", "Lonely Note")
    ]


def test_an_empty_repo_lints_clean(paths):
    shutil.rmtree(paths.vault)
    result = run_lint(paths)
    assert (result.notes, result.issues) == (0, [])


# Lint: frontmatter


def test_yaml_dates_validate_once_converted_to_iso_strings(paths):
    text = (
        "---\ntype: concept\ntitle: Dated\nstatus: draft\n"
        "created: 2026-01-10\nupdated: 2026-01-11\nas_of: 2026-01-12\n---\n\nBody.\n"
    )
    write_raw(paths, "10 Concepts/Dated.md", text)
    assert rules(run_lint(paths), "Dated") == []


def test_quoted_iso_dates_validate_too(paths):
    text = (
        "---\ntype: concept\ntitle: Quoted\nstatus: draft\n"
        'created: "2026-01-10"\nupdated: "2026-01-11"\n---\n\nBody.\n'
    )
    write_raw(paths, "10 Concepts/Quoted.md", text)
    assert rules(run_lint(paths), "Quoted") == []


def test_a_datetime_is_not_a_date(paths):
    text = (
        "---\ntype: concept\ntitle: Timed\nstatus: draft\n"
        "created: 2026-01-10 09:30:00\nupdated: 2026-01-10\n---\n\nBody.\n"
    )
    write_raw(paths, "10 Concepts/Timed.md", text)
    result = run_lint(paths)
    assert rules(result, "Timed") == ["frontmatter"]
    assert "created" in next(i.message for i in result.errors if "Timed" in i.path)


def test_a_date_in_another_format_is_rejected(paths):
    add_note(paths, "10 Concepts/Slashed.md", created="01/10/2026")
    assert rules(run_lint(paths), "Slashed") == ["frontmatter"]


def test_an_unknown_type_is_rejected(paths):
    add_note(paths, "10 Concepts/Odd.md", type="blog")
    assert rules(run_lint(paths), "Odd") == ["frontmatter"]


def test_a_missing_required_key_is_rejected(paths):
    write_raw(paths, "10 Concepts/Short.md", "---\ntype: concept\ntitle: Short\n---\n\nBody.\n")
    assert rules(run_lint(paths), "Short") == ["frontmatter"] * 3


def test_a_type_specific_required_key_is_rejected(paths):
    add_note(paths, "80 Library/Papers/Thin.md", type="paper", authors=["A"], year=2020)
    assert rules(run_lint(paths), "Thin") == ["frontmatter"] * 2  # importance, fulltext


def test_pillars_validate_through_the_relative_ref_to_the_mining_schema(paths):
    add_note(paths, "10 Concepts/Good.md", pillars=["natural-gas"])
    add_note(paths, "10 Concepts/Bad.md", pillars=["astrology"])
    result = run_lint(paths)
    assert rules(result, "Good") == []
    assert rules(result, "Bad") == ["frontmatter"]


def test_a_note_without_frontmatter_lists_each_missing_key_once(paths):
    write_raw(paths, "10 Concepts/Bare.md", "Just text.\n")
    assert rules(run_lint(paths), "Bare") == ["frontmatter"] * 5


def test_unparseable_frontmatter_is_one_error_and_lint_carries_on(paths):
    write_raw(paths, "10 Concepts/Broken YAML.md", "---\na: [unclosed\n---\n\n[[Nowhere]]\n")
    add_note(paths, "10 Concepts/Next.md", "[[Also Nowhere]]")
    result = run_lint(paths)
    assert rules(result, "Broken YAML") == ["frontmatter"]
    assert rules(result, "Next") == ["broken-link"]


def test_an_impossible_date_is_reported_not_raised(paths):
    write_raw(paths, "10 Concepts/Bad Date.md", "---\ncreated: 2026-13-45\n---\n\nBody.\n")
    assert rules(run_lint(paths), "Bad Date") == ["frontmatter"]


@pytest.mark.parametrize(
    "meta",
    [
        {"type": ["concept"]},
        {"title": 2024},
        {"status": ["solid"]},
        {"aliases": "LMP"},
        {"aliases": [1, 2]},
        {"sources": "[[Nowhere]]"},
        {"as_of": 20260101},
    ],
)
def test_malformed_values_are_schema_errors_not_crashes(paths, meta):
    add_note(paths, "10 Concepts/Malformed.md", **meta)
    assert "frontmatter" in rules(run_lint(paths, stale=True), "Malformed")


# Lint: wikilinks


def test_a_broken_body_link_is_an_error(paths):
    add_note(paths, "10 Concepts/Linker.md", "See [[No Such Note|alias]].")
    result = run_lint(paths)
    assert rules(result, "Linker") == ["broken-link"]
    assert "No Such Note" in next(i.message for i in result.errors)


def test_a_broken_frontmatter_link_is_an_error(paths):
    add_note(paths, "10 Concepts/Linker.md", sources=["[[No Such Paper]]"])
    assert rules(run_lint(paths), "Linker") == ["broken-link"]


def test_links_resolve_case_insensitively_or_by_vault_path(paths):
    body = "[[henry hub]] [[HENRY HUB]] [[10 Concepts/Henry Hub]] [[10 concepts/henry hub.md]]"
    add_note(paths, "10 Concepts/Linker.md", body)
    assert rules(run_lint(paths), "Linker") == []


def test_links_in_code_are_not_checked(paths):
    body = "```\n[[No Such Note]]\n```\n\nInline `[[Also Missing#^x]]`.\n"
    add_note(paths, "10 Concepts/Docs.md", body)
    assert rules(run_lint(paths), "Docs") == []


def test_an_embed_of_an_existing_attachment_is_fine_and_a_missing_one_is_not(paths):
    write_raw(paths, "80 Library/chart.png", "bytes")
    add_note(paths, "10 Concepts/Good.md", "![[chart.png|300]] ![[Chart.PNG]]")
    add_note(paths, "10 Concepts/Bad.md", "![[missing.png]]")
    result = run_lint(paths)
    assert rules(result, "Good") == []
    assert rules(result, "Bad") == ["broken-link"]


def test_a_table_escaped_link_resolves(paths):
    body = f"| [[Henry Hub\\|HH]] | [[{TRANSCRIPT}#^t000115\\|x]] |"
    add_note(paths, "10 Concepts/Table.md", body)
    assert rules(run_lint(paths), "Table") == []


# Lint: anchors


def test_a_block_anchor_needs_the_block_in_the_target_note(paths):
    add_note(paths, "10 Concepts/Good.md", f"[[{TRANSCRIPT}#^t000115|1:15]]")
    add_note(paths, "10 Concepts/Bad.md", f"[[{TRANSCRIPT}#^t999999|nope]]")
    result = run_lint(paths)
    assert rules(result, "Good") == []
    assert rules(result, "Bad") == ["broken-anchor"]


def test_a_block_id_on_a_wrapped_paragraph_counts(paths):
    add_note(paths, "10 Concepts/Target.md", "First line\nsecond line ^wrapped\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Target#^wrapped]] [[target#^WRAPPED]]")
    assert rules(run_lint(paths), "Linker") == []


def test_a_block_id_on_its_own_line_counts(paths):
    add_note(paths, "10 Concepts/Target.md", "> quoted\n\n^standalone\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Target#^standalone]]")
    assert rules(run_lint(paths), "Linker") == []


def test_a_caret_mid_line_is_not_a_block_id(paths):
    add_note(paths, "10 Concepts/Target.md", "Text ^notblock continues here.\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Target#^notblock]]")
    assert rules(run_lint(paths), "Linker") == ["broken-anchor"]


def test_blocks_and_headings_inside_code_do_not_count(paths):
    add_note(paths, "10 Concepts/Target.md", "```\n# Fake Heading\ntext ^fake\n```\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Target#^fake]] [[Target#Fake Heading]]")
    assert rules(run_lint(paths), "Linker") == ["broken-anchor", "broken-anchor"]


def test_a_heading_anchor_must_exist(paths):
    add_note(paths, "10 Concepts/Good.md", "[[Capacity Market#Auctions]]")
    add_note(paths, "10 Concepts/Bad.md", "[[Capacity Market#Nothing Here]]")
    result = run_lint(paths)
    assert rules(result, "Good") == []
    assert rules(result, "Bad") == ["broken-anchor"]


def test_heading_anchors_ignore_case_and_punctuation_as_obsidian_does(paths):
    add_note(paths, "10 Concepts/Target.md", "## PJM: The 2026/27 Auction?\n\n### Sub-part ##\n")
    body = "[[Target#pjm the 2026 27 auction]] [[Target#Sub part]]"
    add_note(paths, "10 Concepts/Linker.md", body)
    assert rules(run_lint(paths), "Linker") == []


@pytest.mark.parametrize(
    "link",
    [
        "[[Target#The LMP formula]]",
        "[[Target#The `LMP` formula]]",
        "[[Target#The `LMP` formula|the formula]]",
        "[[target#the lmp FORMULA]]",
    ],
)
def test_a_heading_with_inline_code_can_be_linked(paths, link):
    add_note(paths, "10 Concepts/Target.md", "## The `LMP` formula\n\nText.\n")
    add_note(paths, "10 Concepts/Linker.md", link)
    assert rules(run_lint(paths), "Linker") == []


def test_a_same_note_anchor_to_a_heading_with_inline_code_counts(paths):
    body = "## The `LMP` formula\n\n[[#The LMP formula]] and [[#The `LMP` formula]]\n"
    add_note(paths, "10 Concepts/Target.md", body)
    assert rules(run_lint(paths), "Target") == []


def test_a_heading_anchor_must_name_what_is_in_the_code_too(paths):
    add_note(paths, "10 Concepts/Target.md", "## The `LMP` formula\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Target#The formula]]")
    assert rules(run_lint(paths), "Linker") == ["broken-anchor"]


def test_a_link_in_inline_code_still_does_not_count(paths):
    add_note(paths, "10 Concepts/Linker.md", "`[[Nothing#Here]]` and [[Capacity Market#Auctions]]")
    assert rules(run_lint(paths), "Linker") == []


@pytest.mark.parametrize(
    ("heading", "anchor"),
    [
        ("Auctions\n========\n", "Auctions"),
        ("Auctions\n--------\n", "Auctions"),
        ("Auctions\n=\n", "Auctions"),
        ("Auctions\n-\n", "Auctions"),
        ("  Auctions  \n   ---  \n", "Auctions"),
        ("Intro.\n\nAuctions\n---\n\nAfter.\n", "Auctions"),
        ("Two line\nheading\n===\n", "Two line heading"),
        ("The `LMP` formula\n---\n", "The LMP formula"),
        ("> Quoted\n> ===\n", "Quoted"),
    ],
)
def test_a_setext_heading_can_be_linked(paths, heading, anchor):
    add_note(paths, "10 Concepts/Target.md", heading)
    add_note(paths, "10 Concepts/Linker.md", f"[[Target#{anchor}]]")
    assert rules(run_lint(paths), "Linker") == []


@pytest.mark.parametrize(
    "body",
    [
        "Fake\n\n---\n",  # A blank line leaves a thematic break.
        "```\nFake\n===\n```\n",
        "Intro.\n\n    Fake\n===\n",
        "- Fake\n---\n",  # The underline does not continue the list item.
        "> Fake\n===\n",  # Nor does it continue the quote, so it is text.
        "Fake\n",
    ],
)
def test_what_only_looks_like_a_setext_heading_is_not_one(paths, body):
    add_note(paths, "10 Concepts/Target.md", body)
    add_note(paths, "10 Concepts/Linker.md", "[[Target#Fake]]")
    assert rules(run_lint(paths), "Linker") == ["broken-anchor"]


def test_a_nested_anchor_can_cross_both_kinds_of_heading(paths):
    add_note(paths, "10 Concepts/Target.md", "One\n===\n\n### The `Two` part\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Target#One#The Two part]]")
    assert rules(run_lint(paths), "Linker") == []


def test_a_nested_heading_anchor_checks_each_level(paths):
    add_note(paths, "10 Concepts/Target.md", "## One\n\n### Two\n")
    add_note(paths, "10 Concepts/Good.md", "[[Target#One#Two]]")
    add_note(paths, "10 Concepts/Bad.md", "[[Target#One#Three]]")
    result = run_lint(paths)
    assert rules(result, "Good") == []
    assert rules(result, "Bad") == ["broken-anchor"]


def test_an_anchor_on_a_broken_link_reports_only_the_link(paths):
    add_note(paths, "10 Concepts/Linker.md", "[[No Such Note#^t000001]]")
    assert rules(run_lint(paths), "Linker") == ["broken-link"]


def test_same_note_anchors_are_checked(paths):
    add_note(paths, "10 Concepts/Good.md", "## Top\n\nText ^here\n\n[[#Top]] [[#^here|there]]")
    add_note(paths, "10 Concepts/Bad.md", "## Top\n\n[[#Missing]] [[#^gone]]")
    result = run_lint(paths)
    assert rules(result, "Good") == []
    assert rules(result, "Bad") == ["broken-anchor", "broken-anchor"]


def test_a_table_escaped_same_note_anchor_is_checked(paths):
    add_note(paths, "10 Concepts/Good.md", "Text ^here\n\n| [[#^here\\|there]] |")
    add_note(paths, "10 Concepts/Bad.md", "| [[#^gone\\|nowhere]] |")
    result = run_lint(paths)
    assert rules(result, "Good") == []
    assert rules(result, "Bad") == ["broken-anchor"]


def test_an_anchor_into_an_attachment_is_not_checked(paths):
    write_raw(paths, "80 Library/report.pdf", "bytes")
    add_note(paths, "10 Concepts/Linker.md", "[[report.pdf#page=3]]")
    assert rules(run_lint(paths), "Linker") == []


def test_a_link_to_a_dashboard_resolves(paths):
    write_raw(paths, "90 System/Dashboards/Episodes.base", "filters:\n")
    add_note(paths, "10 Concepts/Linker.md", "[[Episodes.base|Episodes]] [[Missing.base|Missing]]")
    assert [issue.message for issue in run_lint(paths).errors] == ["[[Missing.base]]"]


def test_the_real_templates_and_dashboards_raise_nothing(paths):
    """Templates hold placeholder frontmatter, and Home links the .base dashboards."""
    vault = Path(__file__).parents[1] / "vault"
    shutil.rmtree(paths.vault)
    shutil.copytree(vault / "90 System", paths.vault / "90 System")
    shutil.copy(vault / "Home.md", paths.vault / "Home.md")

    issues = run_lint(paths).issues

    assert [issue for issue in issues if "Templates" in issue.path] == []
    assert [issue for issue in issues if ".base" in issue.message] == []
    assert "[[Episodes.base|Episodes]]" in read_note(paths.vault / "Home.md").body


# Lint: titles and aliases


def test_titles_differing_only_in_case_are_duplicates(paths):
    add_note(paths, "20 Markets/capacity MARKET.md")
    result = run_lint(paths)
    assert rules(result, "capacity MARKET") == ["duplicate-title"]
    assert rules(result, "Capacity Market") == ["duplicate-title"]


def test_an_alias_cannot_be_another_notes_title(paths):
    add_note(paths, "10 Concepts/Clash.md", aliases=["henry HUB"])
    result = run_lint(paths)
    assert rules(result, "Clash") == ["alias-collision"]
    assert "Henry Hub" in next(i.message for i in result.errors)


def test_an_alias_may_repeat_its_own_title_or_differ(paths):
    add_note(paths, "10 Concepts/Calm.md", aliases=["calm", "Something Else"])
    assert rules(run_lint(paths), "Calm") == []


def test_a_title_must_match_the_file_stem(paths):
    add_note(paths, "10 Concepts/File Name.md", title="Different Title")
    assert rules(run_lint(paths), "File Name") == ["title-mismatch"]


def test_a_title_check_is_case_sensitive(paths):
    add_note(paths, "10 Concepts/File Name.md", title="file name")
    assert rules(run_lint(paths), "File Name") == ["title-mismatch"]


@pytest.mark.parametrize(
    ("stem", "title"),
    [
        ("PJM Capacity 2026", 'PJM: "Capacity" [2026]'),
        ("Who What", "Who/What?"),
        ("Order 1920 A", "Order #1920|A"),
    ],
)
def test_a_title_may_hold_characters_the_file_name_cannot(paths, stem, title):
    add_note(paths, f"10 Concepts/{stem}.md", title=title)
    assert rules(run_lint(paths), stem) == []


def test_a_long_title_matches_its_truncated_stem(paths):
    title = "word " * 40
    stem = safe_title(title)
    add_note(paths, f"10 Concepts/{stem}.md", title=title)
    assert rules(run_lint(paths), stem) == []


# Lint: provenance


@pytest.mark.parametrize("status", ["solid", "verified"])
def test_a_solid_note_needs_sources_or_a_citation(paths, status):
    add_note(paths, "10 Concepts/Claimy.md", "Plain claim.", status=status)
    assert rules(run_lint(paths), "Claimy") == ["provenance"]


def test_seed_and_draft_notes_need_no_provenance(paths):
    add_note(paths, "10 Concepts/Rough.md", "Plain claim.", status="seed")
    add_note(paths, "10 Concepts/Rougher.md", "Plain claim.", status="draft")
    result = run_lint(paths)
    assert rules(result, "Rough") == []
    assert rules(result, "Rougher") == []


@pytest.mark.parametrize("note_type", ["moc", "system", "transcript"])
def test_structural_note_types_need_no_provenance(paths, note_type):
    extra = {}
    if note_type == "transcript":
        extra = {
            "show": "[[Volts]]",
            "date": date(2024, 1, 1),
            "episode": "[[Volts 2024-05-22 Capacity]]",
            "transcript_source": "publisher-rss",
        }
    add_note(paths, "10 Concepts/Struct.md", "Text.", type=note_type, status="solid", **extra)
    assert rules(run_lint(paths), "Struct") == []


def test_listed_sources_satisfy_provenance(paths):
    add_note(
        paths,
        "10 Concepts/Sourced.md",
        "Plain claim.",
        status="solid",
        sources=["[[Schweppe 1988 Spot Pricing]]"],
    )
    assert rules(run_lint(paths), "Sourced") == []


def test_a_citation_to_a_transcript_block_satisfies_provenance(paths):
    body = f"Claim. [[{TRANSCRIPT}#^t000115|Volts 1:15]]"
    add_note(paths, "10 Concepts/Cited.md", body, status="verified")
    assert rules(run_lint(paths), "Cited") == []


def test_a_link_to_a_source_note_satisfies_provenance(paths):
    body = "Claim. [[Schweppe 1988 Spot Pricing]]"
    add_note(paths, "10 Concepts/Cited.md", body, status="solid")
    assert rules(run_lint(paths), "Cited") == []


def test_a_link_to_a_concept_is_not_a_citation(paths):
    add_note(paths, "10 Concepts/Linked.md", "See [[Henry Hub]].", status="solid")
    assert rules(run_lint(paths), "Linked") == ["provenance"]


def test_a_block_link_into_a_concept_is_not_a_citation(paths):
    add_note(paths, "10 Concepts/Linked.md", "[[Capacity Market#^auction-note]]", status="solid")
    assert rules(run_lint(paths), "Linked") == ["provenance"]


def test_a_markdown_link_to_a_primary_document_satisfies_provenance(paths):
    body = "Demand rose. [EIA monthly](https://www.eia.gov/electricity/monthly/)"
    add_note(paths, "10 Concepts/Cited.md", body, status="solid")
    assert rules(run_lint(paths), "Cited") == []


@pytest.mark.parametrize(
    "body",
    [
        "Bare https://www.eia.gov/ address.",
        "Relative [notes](notes.md) link.",
        "Image ![chart](https://www.eia.gov/chart.png) only.",
        "In code `[EIA](https://www.eia.gov/)` only.",
    ],
)
def test_other_urls_are_not_citations(paths, body):
    add_note(paths, "10 Concepts/Uncited.md", body, status="solid")
    assert rules(run_lint(paths), "Uncited") == ["provenance"]


def test_a_citation_in_code_does_not_count(paths):
    body = "Example: `[[Schweppe 1988 Spot Pricing]]`"
    add_note(paths, "10 Concepts/Coded.md", body, status="solid")
    assert rules(run_lint(paths), "Coded") == ["provenance"]


# Lint: warnings


def test_orphans_warn_and_do_not_fail(paths):
    result = run_lint(paths)
    assert rules(result, "Lonely Note", "warning") == ["orphan"]
    assert result.errors == []


def link_from(paths, count, target):
    for index in range(count):
        add_note(paths, f"10 Concepts/Linker {index}.md", f"[[{target}]]")


def test_a_seed_linked_from_five_notes_warns(paths):
    add_note(paths, "10 Concepts/Popular.md", status="seed")
    link_from(paths, 5, "Popular")
    assert rules(run_lint(paths), "Popular", "warning") == ["seed-hub"]


def test_a_seed_linked_from_four_notes_is_fine(paths):
    add_note(paths, "10 Concepts/Popular.md", status="seed")
    link_from(paths, 4, "Popular")
    assert rules(run_lint(paths), "Popular", "warning") == []


def test_repeated_links_from_one_note_count_once_for_a_seed(paths):
    add_note(paths, "10 Concepts/Popular.md", status="seed")
    add_note(paths, "10 Concepts/Fan.md", "[[Popular]] " * 9)
    assert rules(run_lint(paths), "Popular", "warning") == []


def test_a_non_seed_linked_from_five_notes_is_fine(paths):
    add_note(paths, "10 Concepts/Popular.md", status="draft")
    link_from(paths, 5, "Popular")
    assert rules(run_lint(paths), "Popular", "warning") == []


def test_stale_notes_warn_only_when_asked(paths):
    add_note(paths, "10 Concepts/Aged.md", as_of=date(2026, 1, 1))
    today = date(2026, 12, 1)
    assert rules(run_lint(paths, today=today), "Aged", "warning") == ["orphan"]
    assert rules(run_lint(paths, stale=True, today=today), "Aged", "warning") == ["orphan", "stale"]


@pytest.mark.parametrize(("age", "expected"), [(180, []), (181, ["stale"])])
def test_stale_means_older_than_180_days(paths, age, expected):
    add_note(paths, "10 Concepts/Aged.md", "[[Aged]]", as_of=date(2026, 1, 1))
    link_from(paths, 1, "Aged")
    today = date.fromordinal(date(2026, 1, 1).toordinal() + age)
    assert rules(run_lint(paths, stale=True, today=today), "Aged", "warning") == expected


def test_a_quoted_as_of_is_checked_for_staleness(paths):
    add_note(paths, "10 Concepts/Aged.md", as_of="2026-01-01")
    link_from(paths, 1, "Aged")
    result = run_lint(paths, stale=True, today=date(2026, 12, 1))
    assert rules(result, "Aged", "warning") == ["stale"]


def test_an_as_of_with_a_time_is_checked_for_staleness(paths):
    text = (
        "---\ntype: concept\ntitle: Timed\nstatus: draft\ncreated: 2026-01-10\n"
        "updated: 2026-01-10\nas_of: 2026-01-01 09:30:00\n---\n\n[[Timed]]\n"
    )
    write_raw(paths, "10 Concepts/Timed.md", text)
    link_from(paths, 1, "Timed")
    result = run_lint(paths, stale=True, today=date(2026, 12, 1))
    assert rules(result, "Timed", "warning") == ["stale"]


def test_stale_warnings_do_not_fail_the_run(paths):
    add_note(paths, "10 Concepts/Aged.md", as_of=date(2020, 1, 1))
    assert run_lint(paths, stale=True).errors == []


# Lint: scope and CLI


def test_globs_limit_what_is_reported_but_not_what_links_resolve_against(paths):
    add_note(paths, "10 Concepts/Bad.md", "[[Nowhere]] [[Schweppe 1988 Spot Pricing]]")
    add_note(paths, "20 Markets/Also Bad.md", "[[Nowhere]]")
    result = run_lint(paths, globs=["10 Concepts/*"])
    assert result.notes == 6
    assert rules(result, "Bad") == ["broken-link"]
    assert rules(result, "Also Bad") == []


def test_several_globs_add_up(paths):
    add_note(paths, "10 Concepts/Bad.md", "[[Nowhere]]")
    add_note(paths, "20 Markets/Also Bad.md", "[[Nowhere]]")
    result = run_lint(paths, globs=["10 Concepts/B*", "20 Markets/*"])
    assert result.notes == 2
    assert len(result.errors) == 2


def test_a_duplicate_outside_the_glob_still_fails_the_note_inside_it(paths):
    add_note(paths, "20 Markets/henry hub.md")
    result = run_lint(paths, globs=["20 Markets/*"])
    assert rules(result, "henry hub") == ["duplicate-title"]
    assert rules(result, "Henry Hub") == []


def test_lint_cli_exits_zero_on_warnings_alone(paths):
    result = invoke(lint_command, "run")
    assert result.exit_code == 0
    assert result.output.splitlines()[-1] == "lint: 11 notes, 0 errors, 1 warnings"


def test_lint_cli_exits_one_on_errors_with_one_line_per_issue(paths):
    add_note(paths, "10 Concepts/Bad.md", "[[Nowhere]]")
    result = invoke(lint_command, "run")
    assert result.exit_code == 1
    lines = result.output.splitlines()
    assert len(lines) == 4  # broken link, two orphans, summary
    assert lines[0] == "error broken-link 10 Concepts/Bad.md: [[Nowhere]]"
    assert lines[-1] == "lint: 12 notes, 1 errors, 2 warnings"


def test_lint_cli_json_splits_errors_and_warnings(paths):
    add_note(paths, "10 Concepts/Bad.md", "[[Nowhere]]")
    result = invoke(lint_command, "run", "--json")
    assert result.exit_code == 1
    report = json.loads(result.output)
    assert report["notes"] == 12
    assert report["errors"] == [
        {
            "level": "error",
            "rule": "broken-link",
            "path": "10 Concepts/Bad.md",
            "message": "[[Nowhere]]",
        }
    ]
    assert {issue["rule"] for issue in report["warnings"]} == {"orphan"}


def test_lint_cli_passes_stale_and_repeated_path_options(paths):
    add_note(paths, "10 Concepts/Aged.md", as_of=date(2020, 1, 1))
    add_note(paths, "20 Markets/Bad.md", "[[Nowhere]]")
    add_note(paths, "60 Playbooks/Also Bad.md", "[[Nowhere]]")
    result = invoke(
        lint_command, "run", "--stale", "--path", "10 Concepts/A*", "--path", "20 Markets/*"
    )
    assert result.exit_code == 1
    assert "warning stale 10 Concepts/Aged.md" in result.output
    assert "error broken-link 20 Markets/Bad.md" in result.output
    assert "60 Playbooks" not in result.output


@pytest.fixture
def bad_note(paths):
    """A note that must fail lint: a broken link, and solid with no citation."""
    return add_note(paths, "10 Concepts/Bad Note.md", "[[Nowhere]]", status="solid")


def assert_lints_only_bad_note(result):
    assert result.exit_code == 1
    assert "error broken-link 10 Concepts/Bad Note.md: [[Nowhere]]" in result.output
    assert "error provenance 10 Concepts/Bad Note.md" in result.output
    assert "no-match" not in result.output


@pytest.mark.parametrize(
    "value",
    [
        "10 Concepts/Bad Note.md",
        "./10 Concepts/Bad Note.md",
        "10 Concepts/Bad Note",
        "10 concepts/bad note.md",
        "vault/10 Concepts/Bad Note.md",
        "./vault/10 Concepts/Bad Note.md",
        "vault/10 Concepts/Bad Note",
        "Bad Note.md",
        "Bad Note",
        "bad note",
        "[[Bad Note]]",
        "[[bad note|Alias]]",
        "[[Bad Note#^block]]",
        "![[Bad Note]]",
        "10 Concepts",
        "10 Concepts/",
        "10 concepts",
        "vault/10 Concepts",
        "./vault/10 Concepts/",
        "vault",
        "vault/",
        "10 Concepts/Bad*",
        "vault/10 Concepts/Bad*",
    ],
)
def test_lint_path_finds_a_note_however_it_is_spelled(paths, bad_note, value):
    assert_lints_only_bad_note(invoke(lint_command, "run", "--path", value))


def test_lint_path_accepts_absolute_paths(paths, bad_note):
    assert_lints_only_bad_note(invoke(lint_command, "run", "--path", str(bad_note)))
    assert_lints_only_bad_note(invoke(lint_command, "run", "--path", str(bad_note.parent)))
    assert_lints_only_bad_note(invoke(lint_command, "run", "--path", f"{bad_note.parent}/B*"))


def test_lint_path_accepts_an_absolute_path_through_a_symlink(paths, bad_note, tmp_path):
    alias = tmp_path / "alias"
    alias.symlink_to(paths.root)
    value = str(alias / "vault" / "10 Concepts" / "Bad Note.md")
    assert_lints_only_bad_note(invoke(lint_command, "run", "--path", value))


def test_lint_path_accepts_a_path_from_the_working_directory(paths, bad_note, monkeypatch):
    (paths.root / "data").mkdir(exist_ok=True)
    monkeypatch.chdir(paths.root / "data")
    value = "../vault/10 Concepts/Bad Note.md"
    assert_lints_only_bad_note(invoke(lint_command, "run", "--path", value))


def test_lint_path_reads_a_vault_relative_path_from_inside_a_vault_folder(
    paths, bad_note, monkeypatch
):
    monkeypatch.chdir(paths.concepts)
    value = "10 Concepts/Bad Note.md"
    assert_lints_only_bad_note(invoke(lint_command, "run", "--path", value))


def test_lint_path_reports_a_clean_note_as_clean(paths, bad_note):
    result = invoke(lint_command, "run", "--path", "Henry Hub")
    assert result.exit_code == 0
    assert result.output.splitlines() == ["lint: 1 notes, 0 errors, 0 warnings"]


def test_a_lint_folder_stops_at_the_folder_boundary(paths):
    add_note(paths, "10 Concepts Extra/Elsewhere.md", "[[Nowhere]]")
    result = invoke(lint_command, "run", "--path", "10 Concepts")
    assert result.exit_code == 0
    assert "Elsewhere" not in result.output


@pytest.mark.parametrize(
    "value",
    [
        "No Such Note",
        "No Such Note.md",
        "vault/10 Concepts/No Such Note.md",
        "[[No Such Note]]",
        "20 Markets/*",
        "/nowhere/Bad Note.md",
        "../Bad Note.md",
        "schemas",
        "80 Library/chart.png",
        "90 System/Templates/Concept.md",
    ],
)
def test_lint_path_fails_closed_when_it_matches_no_note(paths, bad_note, value):
    write_raw(paths, "80 Library/chart.png", "bytes")
    write_raw(paths, "90 System/Templates/Concept.md", "Template.\n")
    result = invoke(lint_command, "run", "--path", value)
    assert result.exit_code == 1
    assert result.output.splitlines() == [
        f"error no-match {value}: matches no note",
        "lint: 0 notes, 1 errors, 0 warnings",
    ]


def test_one_unmatched_lint_path_fails_a_run_whose_other_paths_are_clean(paths):
    result = invoke(lint_command, "run", "--path", "Henry Hub", "--path", "Typo")
    assert result.exit_code == 1
    assert result.output.splitlines() == [
        "error no-match Typo: matches no note",
        "lint: 1 notes, 1 errors, 0 warnings",
    ]


def test_a_lint_path_miss_appears_in_the_json_report(paths):
    result = invoke(lint_command, "run", "--json", "--path", "Typo")
    assert result.exit_code == 1
    assert json.loads(result.output)["errors"] == [
        {"level": "error", "path": "Typo", "rule": "no-match", "message": "matches no note"}
    ]


def test_lint_path_reaches_an_unreadable_note(paths, unreadable):
    result = invoke(lint_command, "run", "--path", "Gone.md")
    assert result.exit_code == 1
    assert "error unreadable " in result.output
    assert "no-match" not in result.output


# Search


@pytest.fixture
def indexed(paths):
    build_index(paths)
    return paths


def titles_of(hits):
    return [hit.title for hit in hits]


def test_an_index_row_stores_the_note_fields(indexed):
    with sqlite3.connect(indexed.search_db) as connection:
        row = connection.execute(
            "SELECT title, aliases, type, pillars, path, block FROM docs WHERE title = ?",
            ("Locational Marginal Pricing",),
        ).fetchone()
    assert row == (
        "Locational Marginal Pricing",
        "LMP | Nodal Pricing",
        "concept",
        "wholesale-design",
        "10 Concepts/Locational Marginal Pricing.md",
        None,
    )


def test_search_stems_with_the_porter_tokenizer(indexed):
    assert "Capacity Market" in titles_of(search("auctioning", paths=indexed))


def test_search_ignores_case(indexed):
    assert "Capacity Market" in titles_of(search("AUCTIONS", paths=indexed))


def test_search_requires_every_term(indexed):
    assert search("auctions curtailment", paths=indexed) == []


def test_search_terms_may_match_across_title_and_body(indexed):
    assert titles_of(search("henry benchmark", paths=indexed)) == ["Henry Hub"]


def test_search_returns_nothing_for_an_unknown_word(indexed):
    assert search("zzzzqqq", paths=indexed) == []


def test_frontmatter_is_not_indexed(indexed):
    assert search("frontmatteronlyword", paths=indexed) == []


def test_aliases_are_searchable(indexed):
    hits = search("nodal", paths=indexed)
    assert titles_of(hits)[0] == "Locational Marginal Pricing"


def test_a_title_match_outranks_body_mentions(paths):
    add_note(paths, "10 Concepts/Curtailment.md", "Short.")
    for index in range(5):
        add_note(paths, f"20 Markets/Mention {index}.md", "curtailment curtailment here")
    build_index(paths)
    assert titles_of(search("curtailment", paths=paths))[0] == "Curtailment"


def test_an_alias_match_outranks_body_mentions(paths):
    add_note(paths, "10 Concepts/Economic Dispatch.md", "Short.", aliases=["Redispatch"])
    for index in range(5):
        add_note(paths, f"20 Markets/Mention {index}.md", "redispatch redispatch here")
    build_index(paths)
    assert titles_of(search("redispatch", paths=paths))[0] == "Economic Dispatch"


def test_a_title_match_on_a_long_note_outranks_short_body_mentions(paths):
    filler = " ".join(f"filler{index % 50}" for index in range(5000))
    add_note(paths, "70 Field Guides/Interconnection Guide.md", filler)
    for index in range(20):
        add_note(paths, f"20 Markets/Mention {index}.md", "interconnection comes up here")
    build_index(paths)
    assert titles_of(search("interconnection", paths=paths))[0] == "Interconnection Guide"


def test_a_transcript_hit_deep_links_to_its_paragraph(indexed):
    hits = search("curtailment", paths=indexed)
    assert len(hits) == 1
    hit = hits[0]
    assert (hit.type, hit.title, hit.block) == ("transcript", TRANSCRIPT, "t000115")
    assert hit.link == f"[[{TRANSCRIPT}#^t000115|1:15]]"


def test_a_transcript_snippet_drops_the_timestamp_and_bold_markup(indexed):
    snippet = search("curtailment", paths=indexed)[0].snippet
    assert snippet.startswith("Jesse Jenkins: **Curtailment** rises")


def test_a_wrapped_transcript_paragraph_is_indexed_whole(indexed):
    hit = search("stalls", paths=indexed)[0]
    assert hit.block == "t000115"
    assert "entry" in hit.snippet


def test_each_transcript_paragraph_is_its_own_row(indexed):
    blocks = [hit.block for hit in search("david roberts", paths=indexed)]
    assert sorted(blocks) == ["t000000", "t000230"]


def test_a_transcript_title_does_not_flood_results_with_its_paragraphs(indexed):
    hits = search("volts capacity transcript", paths=indexed)
    assert [hit.block for hit in hits if hit.title == TRANSCRIPT] == [None]


def test_untimed_paragraph_ids_deep_link_too(paths):
    meta = {
        "type": "transcript",
        "show": "[[Volts]]",
        "date": date(2024, 1, 1),
        "episode": "[[Volts 2024-05-22 Capacity]]",
        "transcript_source": "publisher-web",
    }
    add_note(paths, "80 Library/Untimed (Transcript).md", "One idea here. ^p0001", **meta)
    build_index(paths)
    hit = search("idea", paths=paths)[0]
    assert hit.block == "p0001"
    assert hit.link == "[[Untimed (Transcript)#^p0001|¶1]]"


def test_a_placeholder_timeline_hit_links_untimed(paths):
    meta = {
        "type": "transcript",
        "show": "[[Columbia Energy Exchange]]",
        "date": date(2025, 10, 21),
        "episode": "[[Columbia 2025-10-21 Energy Weapon]]",
        "transcript_source": "publisher-rss",
        "timing": "placeholder",
    }
    add_note(paths, "80 Library/Placeholder (Transcript).md", "An energy weapon. ^t000105", **meta)
    build_index(paths)
    hit = search("weapon", paths=paths)[0]
    assert hit.block == "t000105"
    assert hit.link == "[[Placeholder (Transcript)#^t000105|untimed]]"


def test_a_snippet_marks_the_match_and_stays_on_one_line(paths):
    add_note(paths, "10 Concepts/Wrapped.md", "First line.\n\nSecond line about ampacity.\n\nEnd.")
    build_index(paths)
    snippet = search("ampacity", paths=paths)[0].snippet
    assert "**ampacity**" in snippet
    assert "\n" not in snippet


def test_a_non_transcript_hit_has_no_block(indexed):
    hit = search("auctions", paths=indexed)[0]
    assert hit.block is None
    assert hit.link == "[[Capacity Market]]"


def test_a_block_id_in_an_ordinary_note_stays_note_level(indexed):
    assert search("forward clearing", paths=indexed)[0].block is None


def test_search_filters_by_type(indexed):
    hits = search("pricing", type_="paper", paths=indexed)
    assert titles_of(hits) == ["Schweppe 1988 Spot Pricing"]


def test_search_filters_by_pillar(indexed):
    assert titles_of(search("market", pillar="capacity-adequacy", paths=indexed)) == [
        "Capacity Market"
    ]


def test_the_pillar_filter_matches_whole_ids(paths):
    add_note(paths, "10 Concepts/Grid.md", "ampacity", pillars=["grid-fundamentals"])
    build_index(paths)
    assert search("ampacity", pillar="grid", paths=paths) == []
    assert len(search("ampacity", pillar="grid-fundamentals", paths=paths)) == 1


EPISODE = "Volts 2024-06-01 Limits"
PODCAST_META = {"show": "[[Volts]]", "date": date(2024, 6, 1)}


def add_episode(paths, episode_pillars, **transcript_meta):
    """Add an episode and its transcript, laid out as `kb render` writes them."""
    add_note(
        paths,
        f"80 Library/Podcasts/Episodes/Volts/{EPISODE}.md",
        "Episode notes.",
        type="episode",
        pillars=episode_pillars,
        **PODCAST_META,
    )
    meta = {"episode": f"[[{EPISODE}]]"} | transcript_meta
    add_note(
        paths,
        f"80 Library/Podcasts/Transcripts/Volts/{EPISODE} (Transcript).md",
        "**[00:01:02]** **Host:** Ampacity sets the limit. ^t000102",
        type="transcript",
        transcript_source="publisher-rss",
        **PODCAST_META,
        **meta,
    )


def test_a_transcript_paragraph_takes_the_pillars_of_its_episode(paths):
    add_episode(paths, ["capacity-adequacy", "generation"])
    build_index(paths)
    for pillar in ("capacity-adequacy", "generation"):
        hits = search("ampacity", pillar=pillar, paths=paths)
        assert [(hit.type, hit.block) for hit in hits] == [("transcript", "t000102")]
    assert search("ampacity", pillar="natural-gas", paths=paths) == []


def test_a_transcript_type_filter_works_with_a_pillar(paths):
    add_episode(paths, ["capacity-adequacy"])
    build_index(paths)
    hits = search("ampacity", type_="transcript", pillar="capacity-adequacy", paths=paths)
    assert [hit.block for hit in hits] == ["t000102"]


def test_a_transcript_note_row_takes_the_pillars_too(paths):
    add_episode(paths, ["capacity-adequacy"])
    build_index(paths)
    hits = search("transcript", pillar="capacity-adequacy", paths=paths)
    assert [(hit.title, hit.block) for hit in hits] == [(f"{EPISODE} (Transcript)", None)]


def test_a_transcripts_own_pillars_win_over_its_episodes(paths):
    add_episode(paths, ["capacity-adequacy"], pillars=["generation"])
    build_index(paths)
    assert search("ampacity", pillar="capacity-adequacy", paths=paths) == []
    assert len(search("ampacity", pillar="generation", paths=paths)) == 1


def test_only_transcripts_inherit_from_an_episode_field(paths):
    add_episode(paths, ["capacity-adequacy"])
    add_note(paths, "50 Insights/Takeaway.md", "ampacity", episode=f"[[{EPISODE}]]")
    build_index(paths)
    titles = titles_of(search("ampacity", pillar="capacity-adequacy", paths=paths))
    assert "Takeaway" not in titles


@pytest.mark.parametrize("episode", ["[[Nowhere]]", "no link at all", ["[[Nowhere]]"], 7, None])
def test_a_transcript_with_no_usable_episode_has_no_pillars(paths, episode):
    add_episode(paths, ["capacity-adequacy"], episode=episode)
    build_index(paths)
    assert search("ampacity", pillar="capacity-adequacy", paths=paths) == []
    assert [hit.block for hit in search("ampacity", paths=paths)] == ["t000102"]


def test_pillars_reach_the_transcripts_of_a_rendered_library(tmp_path, monkeypatch):
    root = tmp_path / "rendered"
    shutil.copytree(Path(__file__).parent / "fixtures" / "render", root)
    shutil.copytree(SCHEMAS, root / "schemas")
    monkeypatch.setenv("KB_ROOT", str(root))
    rendered = get_paths()
    render_vault(rendered, today=date(2026, 11, 1))
    build_index(rendered)
    hits = search("auction", type_="transcript", pillar="capacity-adequacy", paths=rendered)
    assert "t000102" in [hit.block for hit in hits]


def test_search_respects_the_limit(paths):
    for index in range(5):
        add_note(paths, f"20 Markets/Mention {index}.md", "ampacity")
    build_index(paths)
    assert len(search("ampacity", limit=2, paths=paths)) == 2


@pytest.mark.parametrize(
    "query",
    [
        '"',
        '""',
        '"unterminated',
        "*",
        "pricing*",
        "(",
        ")",
        "(pricing",
        "pricing)",
        "{",
        "}",
        "^pricing",
        "-pricing",
        "+pricing",
        "pricing:",
        ":",
        "title:pricing",
        "body:",
        "AND",
        "OR",
        "NOT",
        "NEAR",
        "NEAR(a b)",
        "pricing AND",
        "NOT pricing",
        "pricing OR",
        "a NEAR/2 b",
        "'",
        "pricing'",
        "%",
        "\\",
        "\x00",
        "pric\x00ing",
        "   ",
        "",
        "--",
        ";DROP TABLE docs;",
        "_",
        "___",
        "pricing _",
        "_ pricing",
        "\u0301",
        "\u00b2",
        "\U0001f50b",
    ],
)
def test_fts_syntax_in_a_query_cannot_crash_it(indexed, query):
    assert isinstance(search(query, paths=indexed), list)


def test_fts_operators_are_searched_as_plain_words(paths):
    add_note(paths, "10 Concepts/Logic.md", "supply and demand")
    build_index(paths)
    assert titles_of(search("supply AND demand", paths=paths)) == ["Logic"]
    assert search("supply OR nothing", paths=paths) == []


def test_a_hyphenated_query_is_a_phrase(paths):
    add_note(paths, "10 Concepts/Ahead.md", "The day-ahead market clears.")
    add_note(paths, "10 Concepts/Apart.md", "Ahead of the day we plan.")
    build_index(paths)
    assert titles_of(search("day-ahead", paths=paths)) == ["Ahead"]


def test_sanitize_query_leaves_only_quoted_words():
    assert sanitize_query('day-ahead "LMP" (price*') == '"day ahead" "LMP" "price"'
    assert sanitize_query("!!! ???") == ""


def test_rebuilding_replaces_old_content(paths):
    path = add_note(paths, "10 Concepts/Temporary.md", "ampacity")
    build_index(paths)
    path.unlink()
    build_index(paths)
    assert search("ampacity", paths=paths) == []


def temp_files(paths):
    return list(paths.cache.glob(".search.db.*.tmp"))


def test_a_failed_rebuild_keeps_the_old_index_and_leaves_no_temp_file(paths, monkeypatch):
    build_index(paths)
    add_note(paths, "10 Concepts/New.md", "ampacity")

    def explode(*_):
        raise RuntimeError("killed mid-build")

    monkeypatch.setattr("kb.search._rows", explode)
    with pytest.raises(RuntimeError):
        build_index(paths)
    assert temp_files(paths) == []
    assert "Capacity Market" in titles_of(search("auctions", paths=paths))
    assert search("ampacity", paths=paths) == []


def test_a_rebuild_clears_the_temp_file_of_a_killed_run(paths):
    build_index(paths)
    leftover = paths.cache / ".search.db.killed.tmp"
    leftover.write_text("partial", encoding="utf-8")
    build_index(paths)
    assert temp_files(paths) == []


def test_a_rebuild_leaves_the_temp_file_of_a_live_rebuild_alone(paths, monkeypatch):
    building = threading.Event()
    resume = threading.Event()
    failures = []

    def paused_rows(*arguments):
        if threading.current_thread().name == "first" and not resume.is_set():
            building.set()
            resume.wait(10)
        return _rows(*arguments)

    def rebuild():
        try:
            build_index(paths)
        except BaseException as error:
            failures.append(error)

    monkeypatch.setattr("kb.search._rows", paused_rows)
    first = threading.Thread(target=rebuild, name="first")
    second = threading.Thread(target=rebuild, name="second")
    first.start()
    assert building.wait(10)
    second.start()
    second.join(0.3)  # Long enough for an unguarded rebuild to clear away the first's temp file.
    add_note(paths, "10 Concepts/Late.md", "ampacity")
    resume.set()
    first.join(10)
    second.join(10)
    assert failures == []
    assert temp_files(paths) == []
    assert titles_of(search("ampacity", paths=paths)) == ["Late"]  # The waiting run read it afresh.


def test_a_run_killed_mid_build_blocks_nothing_and_leaves_nothing(paths):
    script = (
        "import time\n"
        "import kb.search\n"
        "kb.search._rows = lambda *_: time.sleep(600)\n"
        "kb.search.build_index()\n"
    )
    process = subprocess.Popen([sys.executable, "-c", script])
    try:
        deadline = time.monotonic() + 30
        while not temp_files(paths):
            assert process.poll() is None
            assert time.monotonic() < deadline
            time.sleep(0.02)
    finally:
        process.kill()
        process.wait()
    assert build_index(paths).notes == 11
    assert temp_files(paths) == []


def test_one_bad_note_does_not_abort_the_index(paths):
    write_raw(paths, "10 Concepts/Broken YAML.md", "---\na: [unclosed\n---\n\nampacity\n")
    add_note(paths, "10 Concepts/Fine.md", "ampacity")
    report = build_index(paths)
    assert [Path(path).stem for path in report.skipped] == ["Broken YAML"]
    assert titles_of(search("ampacity", paths=paths)) == ["Fine"]


def test_index_reports_notes_and_rows(paths):
    report = build_index(paths)
    assert report.notes == 11
    assert report.rows == 14  # one row per note, plus three transcript paragraphs


def test_search_cli_prints_score_type_title_block_and_snippet(indexed):
    result = invoke(search_command, "query", "curtailment")
    assert result.exit_code == 0
    lines = result.output.splitlines()
    assert len(lines) == 1
    columns = lines[0].split("  ")
    assert float(columns[0]) >= 0
    assert columns[1:4] == ["transcript", TRANSCRIPT, "^t000115"]
    assert "**Curtailment**" in columns[4]


def test_search_cli_omits_the_block_column_for_ordinary_notes(indexed):
    line = invoke(search_command, "query", "auctions").output.splitlines()[0]
    columns = line.split("  ")
    assert columns[1:3] == ["concept", "Capacity Market"]
    assert len(columns) == 4  # score, type, title, snippet


def test_search_cli_json_has_the_deep_link(indexed):
    result = invoke(search_command, "query", "curtailment", "--json")
    assert result.exit_code == 0
    hit = json.loads(result.output)[0]
    assert hit["block"] == "t000115"
    assert hit["link"] == f"[[{TRANSCRIPT}#^t000115|1:15]]"
    assert hit["path"].endswith(f"{TRANSCRIPT}.md")
    assert {"score", "type", "title", "snippet"} <= hit.keys()


def test_search_cli_passes_filters_and_limit(indexed):
    args = ["query", "pricing", "--type", "paper", "--pillar", "wholesale-design", "--limit", "1"]
    result = invoke(search_command, *args)
    assert result.exit_code == 0
    assert len(result.output.splitlines()) == 1
    assert "Schweppe" in result.output


def test_search_cli_says_when_a_pillar_filter_left_out_unfiled_matches(paths):
    add_note(paths, "10 Concepts/Filed.md", "ampacity", pillars=["generation"])
    add_note(paths, "10 Concepts/Unfiled.md", "ampacity")
    build_index(paths)
    result = invoke(search_command, "query", "ampacity", "--pillar", "generation")
    lines = result.output.splitlines()
    assert "Filed" in lines[0]
    assert lines[1:] == ["note: 1 matches have no pillars, so --pillar left them out"]


def test_search_cli_gives_the_notice_when_the_filter_leaves_nothing(paths):
    add_note(paths, "10 Concepts/Unfiled.md", "ampacity")
    build_index(paths)
    result = invoke(search_command, "query", "ampacity", "--pillar", "generation")
    assert result.output.splitlines() == [
        "no results",
        "note: 1 matches have no pillars, so --pillar left them out",
    ]


def test_search_cli_counts_unfiled_transcript_paragraphs(paths):
    add_episode(paths, [])
    build_index(paths)
    args = ["query", "ampacity", "--type", "transcript", "--pillar", "generation"]
    assert "note: 1 matches" in invoke(search_command, *args).output


def test_the_pillar_notice_keeps_json_output_parseable(paths):
    add_note(paths, "10 Concepts/Unfiled.md", "ampacity")
    build_index(paths)
    result = invoke(search_command, "query", "ampacity", "--pillar", "generation", "--json")
    assert json.loads(result.stdout) == []
    assert "note: 1 matches" in result.stderr


def test_the_pillar_notice_ignores_system_notes(paths):
    add_note(paths, "90 System/Index.md", "ampacity", type="system")
    add_note(paths, "10 Concepts/Filed.md", "ampacity", pillars=["generation"])
    build_index(paths)
    result = invoke(search_command, "query", "ampacity", "--pillar", "generation")
    assert "note:" not in result.output


def test_search_cli_gives_no_notice_without_a_pillar_filter(paths):
    add_note(paths, "10 Concepts/Unfiled.md", "ampacity")
    build_index(paths)
    assert "note:" not in invoke(search_command, "query", "ampacity").output


def test_search_cli_gives_no_notice_for_a_query_of_no_words(indexed):
    result = invoke(search_command, "query", "!!!", "--pillar", "generation")
    assert result.output.splitlines() == ["no results"]


def test_search_cli_reports_no_results_cleanly(indexed):
    result = invoke(search_command, "query", "zzzzqqq")
    assert (result.exit_code, result.output.strip()) == (0, "no results")


def test_search_cli_fails_clearly_without_an_index(paths):
    result = invoke(search_command, "query", "anything")
    assert result.exit_code == 1
    assert "kb search index" in result.output


def test_search_cli_builds_the_index(paths):
    result = invoke(search_command, "index")
    assert result.exit_code == 0
    assert result.output.strip() == "index: 11 notes, 14 rows, 0 skipped"
    assert paths.search_db.exists()


def test_search_cli_lists_skipped_notes_then_a_summary(paths):
    write_raw(paths, "10 Concepts/Broken YAML.md", "---\na: [unclosed\n---\n\nx\n")
    lines = invoke(search_command, "index").output.splitlines()
    assert lines == ["skip 10 Concepts/Broken YAML.md", "index: 11 notes, 14 rows, 1 skipped"]


# Stats


TODAY = date(2026, 11, 1)


def test_replace_regions_touches_only_what_is_between_the_markers():
    text = f"before\n{STATS_START}\nold\n{STATS_END}\nafter\n"
    assert replace_regions(text, "new") == f"before\n{STATS_START}\n\nnew\n\n{STATS_END}\nafter\n"


def test_replace_regions_refreshes_every_region():
    region = f"{STATS_START}\nold\n{STATS_END}"
    updated = replace_regions(f"{region}\nmiddle\n{region}\n", "new")
    assert updated.count("new") == 2
    assert "old" not in updated
    assert "middle" in updated


def test_replace_regions_leaves_backslashes_in_content_alone():
    text = f"{STATS_START}\n{STATS_END}"
    assert "a\\1b" in replace_regions(text, "a\\1b")


@pytest.mark.parametrize(
    "text",
    [
        "no markers at all",
        f"only a start {STATS_START}",
        f"only an end {STATS_END}",
        f"{STATS_END} reversed {STATS_START}",
        f"{STATS_START} two starts {STATS_START} one end {STATS_END}",
    ],
)
def test_replace_regions_refuses_markers_it_cannot_trust(text):
    assert replace_regions(text, "new") is None


def test_refresh_rewrites_home_only_between_the_markers(paths):
    home = paths.vault / "Home.md"
    before, _, rest = home.read_text(encoding="utf-8").partition(STATS_START)
    _, _, after = rest.partition(STATS_END)
    refresh(paths, today=TODAY)
    text = home.read_text(encoding="utf-8")
    assert text.startswith(before + STATS_START)
    assert text.endswith(STATS_END + after)
    assert "old stats" not in text
    assert "11 notes" in text


def test_refresh_preserves_exact_bytes_outside_the_markers(paths):
    home = paths.vault / "Home.md"
    head = "---\r\ntitle: Home\r\n---\r\n\r\n# Home   \r\n\t"
    tail = "\r\nCaf\u00e9   \r\n\r\nno trailing newline"
    home.write_bytes(f"{head}{STATS_START}x{STATS_END}{tail}".encode())
    refresh(paths, today=TODAY)
    data = home.read_bytes()
    assert data.startswith(head.encode())
    assert data.endswith(tail.encode())


def test_refresh_reports_home_stats_by_type(paths):
    refresh(paths, today=TODAY)
    text = (paths.vault / "Home.md").read_text(encoding="utf-8")
    assert "concept 5" in text
    assert "transcript 1" in text
    assert "1 orphans" in text
    assert "3 components" in text


def test_refresh_skips_a_missing_home_without_creating_it(paths):
    home = paths.vault / "Home.md"
    home.unlink()
    report = refresh(paths, today=TODAY)
    assert report.home == "missing"
    assert not home.exists()
    assert (paths.system / "Index.md").exists()


def test_refresh_never_edits_a_home_without_markers(paths):
    home = paths.vault / "Home.md"
    home.write_text("# Home\n\nNo markers yet.\n", encoding="utf-8")
    report = refresh(paths, today=TODAY)
    assert report.home == "no markers"
    assert home.read_text(encoding="utf-8") == "# Home\n\nNo markers yet.\n"


def test_the_index_is_a_catalog_by_type_with_one_line_per_note(paths):
    refresh(paths, today=TODAY)
    text = (paths.system / "Index.md").read_text(encoding="utf-8")
    assert "## concept (5)" in text
    assert "- [[Locational Marginal Pricing]] · solid · wholesale-design" in text
    assert "- [[Volts]] · draft" in text
    assert text.index("## moc") < text.index("## concept") < text.index("## paper")


def test_the_index_gives_only_counts_for_episodes_and_transcripts(paths):
    refresh(paths, today=TODAY)
    text = (paths.system / "Index.md").read_text(encoding="utf-8")
    assert "Episodes: 1" in text
    assert "Transcripts: 1" in text
    assert "[[Volts 2024-05-22 Capacity" not in text


def test_the_index_is_valid_and_lints_clean(paths):
    refresh(paths, today=TODAY)
    assert rules(run_lint(paths), "Index") == []


def test_generated_notes_spell_out_their_dates(paths):
    refresh(paths, today=TODAY)
    append_log(paths, "first", today=TODAY)
    for name in ("Index.md", "Log.md"):
        text = (paths.system / name).read_text(encoding="utf-8")
        assert "created: 2026-11-01\nupdated: 2026-11-01\n" in text


def test_the_index_does_not_claim_to_be_owned_by_kb_render(paths):
    refresh(paths, today=TODAY)
    assert "generated" not in read_note(paths.system / "Index.md").meta


def test_the_index_does_not_list_itself(paths):
    refresh(paths, today=TODAY)
    refresh(paths, today=TODAY)
    assert "[[Index]]" not in (paths.system / "Index.md").read_text(encoding="utf-8")


def test_an_untyped_note_still_appears_in_the_index(paths):
    write_raw(paths, "10 Concepts/Mystery.md", "No frontmatter.\n")
    refresh(paths, today=TODAY)
    text = (paths.system / "Index.md").read_text(encoding="utf-8")
    assert "## untyped (1)" in text
    assert "- [[Mystery]]" in text


def test_a_note_with_a_malformed_type_still_appears_in_the_index(paths):
    add_note(paths, "10 Concepts/Listy.md", type=["concept"], pillars="not-a-list")
    refresh(paths, today=TODAY)
    assert "- [[Listy]]" in (paths.system / "Index.md").read_text(encoding="utf-8")


def test_the_index_keeps_its_created_date(paths):
    refresh(paths, today=date(2026, 1, 1))
    add_note(paths, "10 Concepts/New.md")
    refresh(paths, today=date(2026, 2, 2))
    note = read_note(paths.system / "Index.md")
    assert note.meta["created"] == date(2026, 1, 1)
    assert note.meta["updated"] == date(2026, 2, 2)


def test_an_unchanged_refresh_rewrites_nothing(paths):
    refresh(paths, today=date(2026, 1, 1))
    index = (paths.system / "Index.md").read_bytes()
    home = (paths.vault / "Home.md").read_bytes()
    report = refresh(paths, today=date(2026, 2, 2))
    assert (paths.system / "Index.md").read_bytes() == index
    assert (paths.vault / "Home.md").read_bytes() == home
    assert report.home == "unchanged"


def test_the_generated_index_leaves_orphans_and_components_alone(paths):
    refresh(paths, today=TODAY)
    summary = build_graph(load_vault(paths))
    assert [path.stem for path in summary.orphans()] == ["Lonely Note"]
    assert [len(component) for component in summary.components()] == [8, 2, 1]


def test_log_creates_a_valid_note_with_a_dated_line(paths):
    append_log(paths, "ran the first sync", today=TODAY)
    text = (paths.system / "Log.md").read_text(encoding="utf-8")
    assert text.endswith("- 2026-11-01 ran the first sync\n")
    assert rules(run_lint(paths), "Log") == []


def test_log_appends_without_touching_earlier_bytes(paths):
    append_log(paths, "first", today=TODAY)
    log = paths.system / "Log.md"
    log.write_bytes(log.read_bytes() + b"hand note\n")
    before = log.read_bytes()
    append_log(paths, "second", today=date(2026, 11, 2))
    assert log.read_bytes() == before + b"- 2026-11-02 second\n"


def test_log_starts_a_new_line_after_a_hand_edit_without_one(paths):
    append_log(paths, "first", today=TODAY)
    log = paths.system / "Log.md"
    log.write_bytes(log.read_bytes().rstrip(b"\n"))
    append_log(paths, "second", today=TODAY)
    assert log.read_text(encoding="utf-8").endswith("- 2026-11-01 first\n- 2026-11-01 second\n")


def test_log_keeps_one_message_on_one_line(paths):
    append_log(paths, "line one\nline two", today=TODAY)
    text = (paths.system / "Log.md").read_text(encoding="utf-8")
    assert text.endswith("- 2026-11-01 line one line two\n")


def test_stats_cli_refreshes_and_reports(paths):
    result = invoke(stats_command, "run")
    assert result.exit_code == 0
    assert result.output.splitlines() == ["home: updated", "index: 11 notes"]


def test_stats_cli_gives_a_notice_when_home_is_missing(paths):
    (paths.vault / "Home.md").unlink()
    result = invoke(stats_command, "run")
    assert result.exit_code == 0
    assert result.output.splitlines()[0] == "home: missing, skipped"


def test_stats_cli_gives_a_notice_when_home_has_no_markers(paths):
    (paths.vault / "Home.md").write_text("# Home\n", encoding="utf-8")
    result = invoke(stats_command, "run")
    assert result.exit_code == 0
    assert result.output.splitlines()[0] == "home: no markers, skipped"


def test_stats_cli_log_appends_todays_line(paths):
    result = invoke(stats_command, "log", "synced feeds")
    assert result.exit_code == 0
    text = (paths.system / "Log.md").read_text(encoding="utf-8")
    assert text.endswith(f"- {date.today().isoformat()} synced feeds\n")


# One bad path must not stop a run


def deny(path, mode=0o000):
    if os.geteuid() == 0:
        pytest.skip("root ignores file permissions")
    path.chmod(mode)


def dangling_symlink(paths):
    (paths.concepts / "Gone.md").symlink_to(paths.concepts / "Nothing There.md")


def symlink_loop(paths):
    link = paths.concepts / "Gone.md"
    link.symlink_to(link)


def permission_denied(paths):
    deny(add_note(paths, "10 Concepts/Gone.md"))


def folder_without_search_permission(paths):
    deny(add_note(paths, "15 Sealed/Gone.md").parent, 0o600)


@pytest.fixture(
    params=[dangling_symlink, symlink_loop, permission_denied, folder_without_search_permission]
)
def unreadable(request, paths):
    request.param(paths)
    yield
    sealed = paths.vault / "15 Sealed"
    if request.param is folder_without_search_permission:
        sealed.chmod(0o755)  # pytest cannot clear it out of tmp_path otherwise


def stems(relative_paths):
    return [Path(path).stem for path in relative_paths]


def test_lint_fails_on_an_unreadable_note_and_checks_the_rest(paths, unreadable):
    add_note(paths, "20 Markets/Next.md", "[[Nowhere]]")
    result = run_lint(paths)
    assert rules(result, "Gone") == ["unreadable"]
    assert rules(result, "Next") == ["broken-link"]


def test_a_link_into_an_unreadable_note_adds_no_second_error(paths, unreadable):
    add_note(paths, "20 Markets/Linker.md", "[[Gone#^block]]")
    assert rules(run_lint(paths), "Linker") == []


def test_the_graph_leaves_out_an_unreadable_note(paths, unreadable):
    summary = write_report(paths)
    assert summary["nodes"] == 11
    assert stems(summary["unreadable"]) == ["Gone"]


def test_stats_leave_an_unreadable_note_out_of_the_catalog(paths, unreadable):
    report = refresh(paths, today=TODAY)
    assert report.notes == 11
    assert stems(report.skipped) == ["Gone"]
    assert "[[Gone]]" not in (paths.system / "Index.md").read_text(encoding="utf-8")


def test_a_first_index_build_survives_an_unreadable_note(paths, unreadable):
    report = build_index(paths)
    assert stems(report.skipped) == ["Gone"]
    assert "Capacity Market" in titles_of(search("auctions", paths=paths))


@pytest.mark.parametrize(
    ("command", "arguments"),
    [(search_command, ["index"]), (graph_command, ["run"]), (stats_command, ["run"])],
)
def test_a_batch_cli_names_what_it_skipped_and_succeeds(paths, unreadable, command, arguments):
    result = invoke(command, *arguments)
    assert result.exit_code == 0
    skipped = [line for line in result.output.splitlines() if line.startswith("skip ")]
    assert stems(skipped) == ["Gone"]


def test_lint_cli_exits_one_on_an_unreadable_note(paths, unreadable):
    result = invoke(lint_command, "run")
    assert result.exit_code == 1
    assert "error unreadable " in result.output


@pytest.mark.parametrize("parse_error", [None, ValueError("bad frontmatter")])
def test_a_note_deleted_while_a_run_reads_it_is_skipped(paths, monkeypatch, parse_error):
    doomed = add_note(paths, "10 Concepts/Gone.md")

    def read(path):
        if path != doomed:
            return read_note(path)
        path.unlink()
        if parse_error:
            raise parse_error
        return read_note(path)

    monkeypatch.setattr("kb.graph.read_note", read)
    assert stems(build_index(paths).skipped) == ["Gone"]
    assert paths.search_db.exists()


def test_a_directory_named_like_a_note_is_just_a_folder(paths):
    (paths.concepts / "Folder.md").mkdir()
    add_note(paths, "10 Concepts/Folder.md/Inside.md", "[[Henry Hub]]")
    result = run_lint(paths)
    assert result.errors == []
    assert result.notes == 12
    assert write_report(paths)["unreadable"] == []
    assert build_index(paths).skipped == []
    assert refresh(paths, today=TODAY).skipped == []


@pytest.mark.parametrize("key", ["content", "handler", "1", "null"])
def test_a_frontmatter_key_the_parser_rejects_fails_only_that_note(paths, key):
    write_raw(paths, "10 Concepts/Odd Key.md", f"---\n{key}: x\n---\n\nBody.\n")
    add_note(paths, "10 Concepts/Next.md", "[[Nowhere]]")
    result = run_lint(paths)
    assert rules(result, "Odd Key") == ["frontmatter"]
    assert rules(result, "Next") == ["broken-link"]
    assert stems(build_index(paths).skipped) == ["Odd Key"]


def test_refresh_skips_a_home_it_cannot_read(paths):
    deny(paths.vault / "Home.md")
    report = refresh(paths, today=TODAY)
    assert report.home == "unreadable"
    assert (paths.system / "Index.md").exists()


def test_refresh_never_rewrites_a_home_that_is_not_utf8(paths):
    home = paths.vault / "Home.md"
    home.write_bytes(b"\xff\xfe not text")
    assert refresh(paths, today=TODAY).home == "unreadable"
    assert home.read_bytes() == b"\xff\xfe not text"


def test_stats_cli_gives_a_notice_when_home_is_unreadable(paths):
    (paths.vault / "Home.md").write_bytes(b"\xff\xfe not text")
    result = invoke(stats_command, "run")
    assert result.exit_code == 0
    assert "home: unreadable, skipped" in result.output.splitlines()
