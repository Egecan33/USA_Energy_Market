"""Tests for taxonomy autolinking: matching rules, every exclusion, and idempotence."""

import time

import pytest
import typer
import yaml
from typer.testing import CliRunner

from kb import autolink
from kb.autolink import autolink_text, build_alias_index
from kb.commands import link as link_command
from kb.config import get_paths
from kb.notes import render_note
from kb.registry import Concept, Entity, Taxonomy, load_taxonomy

TAXONOMY = Taxonomy(
    concepts=[
        Concept(name="Locational Marginal Pricing", aliases=["LMP", "nodal pricing"]),
        Concept(name="Capacity Market", aliases=["capacity auction"]),
        Concept(name="Market"),
        Concept(name="Capacity", aliases=["ICAP"], no_autolink=["capacity"]),
        Concept(name="Section 45Y/48E", aliases=["45Y"]),
    ],
    entities=[
        Entity(name="PJM Interconnection", kind="market", aliases=["PJM"]),
        Entity(name="ERCOT", kind="market", aliases=["Texas grid"]),
        Entity(name="ISO New England", kind="market", aliases=["ISO-NE"]),
    ],
)
INDEX = build_alias_index(TAXONOMY)


def link(text: str, self_title: str = "Some Note") -> str:
    return autolink_text(text, INDEX, self_title)[0]


def test_alias_links_to_the_canonical_note_and_keeps_the_matched_text():
    assert autolink_text("Prices use LMP here.", INDEX, "Note") == (
        "Prices use [[Locational Marginal Pricing|LMP]] here.",
        1,
    )


def test_text_identical_to_the_canonical_name_needs_no_label():
    assert link("ERCOT is isolated.") == "[[ERCOT]] is isolated."


def test_case_insensitive_match_keeps_the_original_casing_as_label():
    assert link("The capacity market clears.") == (
        "The [[Capacity Market|capacity market]] clears."
    )


def test_longest_match_wins_over_a_contained_shorter_alias():
    assert link("A market and a capacity market.") == (
        "A [[Market|market]] and a [[Capacity Market|capacity market]]."
    )


@pytest.mark.parametrize("text", ["lmp prices", "Lmp prices", "LMPs rise", "XLMP rises", "LMP2"])
def test_short_aliases_are_case_sensitive_and_whole_word(text):
    assert link(text) == text


def test_five_characters_is_still_a_short_alias():
    assert link("ercot") == "ercot"


def test_six_characters_is_a_long_alias():
    assert link("iso-ne") == "[[ISO New England|iso-ne]]"


@pytest.mark.parametrize("text", ["capacity marketing", "supermarket", "markets"])
def test_long_aliases_are_whole_word(text):
    assert link(text) == text


def test_punctuation_counts_as_a_word_boundary():
    assert link("(PJM's market)") == "([[PJM Interconnection|PJM]]'s [[Market|market]])"


def test_no_autolink_terms_stay_plain_but_other_aliases_link():
    assert link("Capacity and ICAP.") == "Capacity and [[Capacity|ICAP]]."


def test_no_autolink_ignores_case():
    index = build_alias_index(Taxonomy(concepts=[Concept(name="Basis", no_autolink=["BASIS"])]))
    assert autolink_text("Basis risk", index, "Note") == ("Basis risk", 0)


def test_titles_with_forbidden_characters_link_to_the_sanitized_note_title():
    assert link("Section 45Y/48E credits.") == "[[Section 45Y 48E|Section 45Y/48E]] credits."
    assert link("The 45Y credit.") == "The [[Section 45Y 48E|45Y]] credit."


def test_only_the_first_mention_in_a_section_is_linked():
    assert link("PJM and PJM again.") == "[[PJM Interconnection|PJM]] and PJM again."


def test_each_h2_section_gets_its_own_first_mention():
    text = "PJM intro.\n\n## One\n\nPJM here. PJM.\n\n## Two\n\nPJM there.\n"
    assert link(text) == (
        "[[PJM Interconnection|PJM]] intro.\n\n## One\n\n"
        "[[PJM Interconnection|PJM]] here. PJM.\n\n## Two\n\n"
        "[[PJM Interconnection|PJM]] there.\n"
    )


def test_h3_does_not_start_a_new_section():
    text = "## One\n\nPJM.\n\n### Sub\n\nPJM.\n"
    assert link(text) == "## One\n\n[[PJM Interconnection|PJM]].\n\n### Sub\n\nPJM.\n"


def test_an_existing_link_counts_as_the_first_mention_wherever_it_sits():
    text = "PJM before [[PJM Interconnection|the RTO]] and PJM after."
    assert link(text) == text


def test_an_existing_link_with_an_anchor_counts_as_a_mention():
    text = "[[PJM Interconnection#History]] then PJM."
    assert link(text) == text


def test_an_existing_link_only_counts_in_its_own_section():
    text = "[[PJM Interconnection]]\n\n## Next\n\nPJM.\n"
    assert link(text) == "[[PJM Interconnection]]\n\n## Next\n\n[[PJM Interconnection|PJM]].\n"


def test_a_note_never_links_to_itself():
    assert link("PJM and LMP.", "PJM Interconnection") == (
        "PJM and [[Locational Marginal Pricing|LMP]]."
    )


def test_self_check_ignores_case_and_blocks_shorter_aliases_inside_the_own_name():
    assert link("The capacity market.", "capacity market") == "The capacity market."


def test_frontmatter_is_never_touched():
    text = "---\ntitle: PJM\naliases: [LMP]\n---\n\nPJM body.\n"
    assert link(text) == (
        "---\ntitle: PJM\naliases: [LMP]\n---\n\n[[PJM Interconnection|PJM]] body.\n"
    )


def test_rendered_frontmatter_is_never_touched():
    text = render_note({"title": "PJM", "status": "seed"}, "Body")
    assert link(text) == text


@pytest.mark.parametrize(
    "text",
    [
        "# PJM",
        "## PJM",
        "###### PJM",
        "  ## PJM",
        "> ## PJM",
        "- ## PJM",
        "1. # PJM",
        "## PJM ##",
        "PJM\n===",
        "PJM\n---",
    ],
)
def test_headings_are_never_touched(text):
    assert link(text) == text


def test_a_hash_with_no_space_is_a_tag_not_a_heading_and_is_left_alone():
    assert link("#PJM topic") == "#PJM topic"
    assert link("See #PJM and PJM.") == "See #PJM and [[PJM Interconnection|PJM]]."


@pytest.mark.parametrize(
    "text",
    [
        "```\nPJM\n```\n",
        "```python\nPJM\n```\n",
        "~~~\nPJM\n~~~\n",
        "````\n```\nPJM\n```\n````\n",
        "- item\n\n  ```\n  PJM\n  ```\n",
        "```\nPJM never closed\n",
    ],
)
def test_fenced_code_is_never_touched(text):
    assert link(text) == text


def test_text_after_a_closed_fence_is_linked():
    assert link("```\nPJM\n```\nPJM\n") == "```\nPJM\n```\n[[PJM Interconnection|PJM]]\n"


def test_an_h2_inside_a_fence_does_not_start_a_section():
    text = "PJM\n\n```\n## Not a heading\n```\n\nPJM\n"
    assert link(text) == "[[PJM Interconnection|PJM]]\n\n```\n## Not a heading\n```\n\nPJM\n"


@pytest.mark.parametrize("text", ["`PJM`", "the `PJM` tag", "``PJM ` x``", "`` `PJM` ``"])
def test_inline_code_is_never_touched(text):
    assert link(text) == text


def test_an_unmatched_backtick_does_not_hide_the_rest_of_the_paragraph():
    assert link("a ` b PJM") == "a ` b [[PJM Interconnection|PJM]]"


def test_a_backtick_does_not_pair_across_a_paragraph_break():
    assert link("a ` b\n\nPJM ` c") == "a ` b\n\n[[PJM Interconnection|PJM]] ` c"


@pytest.mark.parametrize(
    "text",
    [
        "https://example.com/PJM/data",
        "see http://pjm.com/PJM?x=PJM now",
        "www.example.com/PJM",
        "<https://example.com/PJM>",
        "ftp://host/PJM",
    ],
)
def test_urls_are_never_touched(text):
    assert link(text) == text


@pytest.mark.parametrize(
    "text",
    [
        "[[Other|PJM]]",
        "![[PJM chart]]",
        "[[PJM]]",
        "[PJM](https://example.com)",
        "[PJM](notes/pjm.md)",
        "![PJM map](map.png)",
        "[PJM][ref]",
    ],
)
def test_existing_links_are_never_touched(text):
    assert link(text) == text


@pytest.mark.parametrize(
    "text",
    [
        "[[#How PJM runs auctions]]",
        "[[#^a1|LMP detail]]",
        "![[#PJM]]",
        "Jump to [[#How PJM runs auctions]] or [[#^a1|LMP detail]].",
        "[[|PJM]]",
    ],
)
def test_links_with_no_target_are_never_touched(text):
    assert link(text) == text


def test_a_same_note_link_in_a_table_keeps_its_escaped_pipe():
    text = "| a |\n|---|\n| [[#^a1\\|LMP detail]] |\n"
    assert link(text) == text


def test_a_same_note_link_is_not_a_mention():
    assert link("[[#PJM]] and PJM") == "[[#PJM]] and [[PJM Interconnection|PJM]]"


@pytest.mark.parametrize(
    "text",
    [
        "[Tariff](https://example.com/docs/tariff_(2024)-PJM-attachment.pdf)",
        "[Tariff](docs/tariff_(2024)-PJM.pdf)",
        "[Tariff](docs/a_(b_(c))-PJM.pdf)",
        "[Tariff](docs/(a)(b)-PJM.pdf)",
        "![PJM map](maps/map_(2024)-PJM.png)",
        "[Tariff](docs/a\\)-PJM.pdf)",
        '[Tariff](docs/a.pdf "The PJM (2024) tariff")',
    ],
)
def test_parentheses_in_a_link_destination_are_never_touched(text):
    assert link(text) == text


@pytest.mark.parametrize(
    "text",
    [
        "[the study of\nPJM auctions](https://example.com/x)",
        "> [the study of\n> PJM auctions](https://example.com/x)",
        "[the study of\nPJM auctions][ref]",
        "[a [nested\nPJM] label](https://example.com/x)",
        "[PJM auctions](\n  https://example.com/x\n)",
        '[PJM auctions](docs/x.pdf\n  "The PJM tariff")',
    ],
)
def test_a_link_wrapped_across_lines_is_never_touched(text):
    assert link(text) == text


@pytest.mark.parametrize(
    ("text", "linked"),
    [
        ("[open\n\nPJM](x)", "[open\n\n[[PJM Interconnection|PJM]]](x)"),
        ("> [open\n>\n> PJM](x)", "> [open\n>\n> [[PJM Interconnection|PJM]]](x)"),
        ("[a](b\n\nPJM c)", "[a](b\n\n[[PJM Interconnection|PJM]] c)"),
    ],
)
def test_a_link_does_not_cross_a_paragraph_break(text, linked):
    assert link(text) == linked


def test_text_after_a_link_with_parentheses_is_linked():
    assert link("[a](b_(c)) and PJM") == "[a](b_(c)) and [[PJM Interconnection|PJM]]"


def test_a_wrapped_bracket_with_no_destination_is_prose():
    assert link("[see\nPJM] for more") == "[see\n[[PJM Interconnection|PJM]]] for more"


@pytest.mark.parametrize(
    "text", ["<!-- PJM -->", "a <!-- PJM\n\nLMP --> b", "<!-- PJM never closed\n"]
)
def test_html_comments_are_never_touched(text):
    assert link(text) == text


def test_text_after_an_html_comment_is_linked():
    assert link("<!-- x --> PJM") == "<!-- x --> [[PJM Interconnection|PJM]]"


@pytest.mark.parametrize(
    "text",
    [
        '<a href="https://example.com">PJM</a>',
        "<code>PJM</code>",
        "<CODE>PJM</CODE>",
        "<pre>\nPJM\n\nPJM\n</pre>",
    ],
)
def test_html_links_and_code_are_never_touched(text):
    assert link(text) == text


def test_text_after_an_html_link_is_linked():
    assert link('<a href="x">y</a> PJM') == '<a href="x">y</a> [[PJM Interconnection|PJM]]'


def test_an_unclosed_html_link_hides_nothing_after_its_tag():
    assert link('<a href="x"> PJM') == '<a href="x"> [[PJM Interconnection|PJM]]'


def test_html_tag_attributes_are_never_touched():
    assert link('<span title="PJM">x</span>') == '<span title="PJM">x</span>'


@pytest.mark.parametrize("text", ["Some text ^PJM", "Some text ^LMP  ", "^PJM"])
def test_block_ids_are_never_touched(text):
    assert link(text) == text


def test_a_caret_mid_line_is_not_a_block_id():
    assert link("a ^PJM b") == "a ^[[PJM Interconnection|PJM]] b"


def test_table_cells_escape_the_link_pipe():
    text = "| Market | Note |\n|---|---|\n| PJM | LMP |\n"
    assert link(text) == (
        "| [[Market]] | Note |\n|---|---|\n"
        "| [[PJM Interconnection\\|PJM]] | [[Locational Marginal Pricing\\|LMP]] |\n"
    )


def test_table_without_outer_pipes_still_escapes():
    text = "a | b\n--- | ---\nPJM | c\n"
    assert link(text) == "a | b\n--- | ---\n[[PJM Interconnection\\|PJM]] | c\n"


def test_table_ends_at_a_blank_line():
    text = "| a |\n|---|\n| b |\n\nPJM\n"
    assert link(text) == "| a |\n|---|\n| b |\n\n[[PJM Interconnection|PJM]]\n"


def test_a_line_with_a_pipe_outside_a_table_keeps_a_plain_pipe():
    assert link("x | PJM\n") == "x | [[PJM Interconnection|PJM]]\n"


def test_an_escaped_link_in_a_table_counts_as_a_mention():
    text = "| [[PJM Interconnection\\|the RTO]] |\n|---|\n| PJM |\n"
    assert link(text) == text


def test_no_links_returns_the_text_unchanged_with_a_zero_count():
    assert autolink_text("Nothing to see.", INDEX, "Note") == ("Nothing to see.", 0)


def test_an_empty_taxonomy_changes_nothing():
    assert autolink_text("PJM", build_alias_index(Taxonomy()), "Note") == ("PJM", 0)


def test_a_name_outranks_another_entrys_alias():
    index = build_alias_index(
        Taxonomy(
            concepts=[Concept(name="Alpha", aliases=["Beta Term"]), Concept(name="Beta Term")],
        )
    )
    assert autolink_text("Beta Term", index, "Note")[0] == "[[Beta Term]]"


KITCHEN_SINK = """---
title: PJM
---

PJM and LMP intro, then PJM again, and the capacity market too.

## First

The capacity market and the market. <!-- PJM --> `LMP` https://x.com/PJM

| Zone | Price |
|---|---|
| PJM | LMP |
| PJM | ICAP |

```
PJM
```

ICAP once, ICAP twice ^t000123

## Second

[[Locational Marginal Pricing|prices]] and LMP, LMP, iso-ne and ISO-NE.
"""


def test_applying_autolink_twice_changes_nothing():
    once, count = autolink_text(KITCHEN_SINK, INDEX, "Some Note")
    assert count > 0
    assert autolink_text(once, INDEX, "Some Note") == (once, 0)


def test_kitchen_sink_output_is_exactly_as_specified():
    assert link(KITCHEN_SINK) == """---
title: PJM
---

[[PJM Interconnection|PJM]] and [[Locational Marginal Pricing|LMP]] intro, then PJM again, \
and the [[Capacity Market|capacity market]] too.

## First

The [[Capacity Market|capacity market]] and the [[Market|market]]. <!-- PJM --> `LMP` \
https://x.com/PJM

| Zone | Price |
|---|---|
| [[PJM Interconnection\\|PJM]] | [[Locational Marginal Pricing\\|LMP]] |
| PJM | [[Capacity\\|ICAP]] |

```
PJM
```

ICAP once, ICAP twice ^t000123

## Second

[[Locational Marginal Pricing|prices]] and LMP, LMP, [[ISO New England|iso-ne]] and ISO-NE.
"""


@pytest.fixture
def vault(tmp_path, monkeypatch):
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    paths = get_paths()
    paths.registry.mkdir(parents=True)
    (paths.registry / "taxonomy.yaml").write_text(
        yaml.safe_dump(
            {"entities": [{"name": "PJM Interconnection", "kind": "market", "aliases": ["PJM"]}]}
        ),
        encoding="utf-8",
    )
    return paths


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def run_cli(*args):
    parent = typer.Typer()
    parent.callback()(lambda: None)
    parent.add_typer(link_command.app, name=link_command.NAME)
    return CliRunner().invoke(parent, ["link", "run", *args])


def test_cli_links_notes_and_reports_a_summary(vault):
    note = write(vault.concepts / "Note.md", "---\ntitle: Note\n---\n\nPJM\n")
    result = run_cli()
    assert result.exit_code == 0
    assert note.read_text(encoding="utf-8") == (
        "---\ntitle: Note\n---\n\n[[PJM Interconnection|PJM]]\n"
    )
    assert result.output.splitlines()[-1] == "link: 1 notes changed, 1 links added, 0 errors"


def test_cli_never_touches_transcripts_or_the_system_folder(vault):
    transcript = write(vault.lib_transcripts / "Show" / "T.md", "PJM\n")
    system = write(vault.system / "Index.md", "PJM\n")
    result = run_cli()
    assert result.exit_code == 0
    assert transcript.read_text(encoding="utf-8") == "PJM\n"
    assert system.read_text(encoding="utf-8") == "PJM\n"


def test_cli_exclusions_hold_even_when_a_path_glob_names_them(vault):
    transcript = write(vault.lib_transcripts / "Show" / "T.md", "PJM\n")
    run_cli("--path", "80 Library/**/*.md")
    assert transcript.read_text(encoding="utf-8") == "PJM\n"


def test_cli_does_not_link_a_note_to_itself(vault):
    note = write(vault.markets / "PJM Interconnection.md", "PJM\n")
    run_cli()
    assert note.read_text(encoding="utf-8") == "PJM\n"


def test_cli_dry_run_reports_but_writes_nothing(vault):
    note = write(vault.concepts / "Note.md", "PJM\n")
    result = run_cli("--dry-run")
    assert result.exit_code == 0
    assert note.read_text(encoding="utf-8") == "PJM\n"
    assert "10 Concepts/Note.md: 1" in result.output
    assert result.output.splitlines()[-1] == "link: 1 notes changed, 1 links added, 0 errors"


def test_cli_path_globs_are_relative_to_the_vault_and_repeatable(vault):
    first = write(vault.concepts / "One.md", "PJM\n")
    second = write(vault.markets / "Two.md", "PJM\n")
    third = write(vault.insights / "Three.md", "PJM\n")
    run_cli("--path", "10 Concepts/*.md", "--path", "20 Markets/*.md")
    assert "[[" in first.read_text(encoding="utf-8")
    assert "[[" in second.read_text(encoding="utf-8")
    assert third.read_text(encoding="utf-8") == "PJM\n"


def test_cli_second_run_changes_nothing(vault):
    write(vault.concepts / "Note.md", "PJM\n")
    run_cli()
    result = run_cli()
    assert result.output.splitlines() == ["link: 0 notes changed, 0 links added, 0 errors"]


def test_cli_one_unreadable_note_does_not_abort_the_batch(vault):
    bad = vault.concepts / "Bad.md"
    bad.parent.mkdir(parents=True)
    bad.write_bytes(b"\xff\xfe not utf-8")
    good = write(vault.concepts / "Good.md", "PJM\n")
    result = run_cli()
    assert result.exit_code == 1
    assert "[[" in good.read_text(encoding="utf-8")
    assert result.output.splitlines()[-1] == "link: 1 notes changed, 1 links added, 1 errors"


# Matching across overlaps


def test_a_repeated_long_match_never_falls_back_to_a_contained_shorter_alias():
    assert link("A capacity market, a capacity market, a market.") == (
        "A [[Capacity Market|capacity market]], a capacity market, a [[Market|market]]."
    )


OVERLAPPING = build_alias_index(
    Taxonomy(
        concepts=[
            Concept(name="Energy"),
            Concept(name="Energy Market"),
            Concept(name="Market Clearing Price"),
        ]
    )
)


def test_the_longest_match_wins_even_when_a_shorter_one_starts_earlier():
    assert autolink_text("The energy market clearing price.", OVERLAPPING, "Note")[0] == (
        "The [[Energy|energy]] [[Market Clearing Price|market clearing price]]."
    )


def test_an_overlap_stays_stable_on_a_second_pass():
    once = autolink_text("The energy market clearing price.", OVERLAPPING, "Note")[0]
    assert autolink_text(once, OVERLAPPING, "Note") == (once, 0)


def test_the_longest_of_two_terms_starting_together_wins():
    index = build_alias_index(
        Taxonomy(concepts=[Concept(name="Spark Spread"), Concept(name="Spark Spread Option")])
    )
    assert autolink_text("A spark spread option.", index, "Note")[0] == (
        "A [[Spark Spread Option|spark spread option]]."
    )


def test_a_later_longer_term_beats_an_earlier_shorter_one_it_overlaps():
    index = build_alias_index(
        Taxonomy(concepts=[Concept(name="Energy Market"), Concept(name="Market Clearing Price")])
    )
    assert autolink_text("The energy market clearing price.", index, "Note")[0] == (
        "The energy [[Market Clearing Price|market clearing price]]."
    )


def test_the_sanitized_title_is_itself_a_mention():
    assert link("Section 45Y 48E credits.") == "[[Section 45Y 48E]] credits."


def test_a_blocked_name_also_blocks_its_sanitized_title():
    index = build_alias_index(
        Taxonomy(concepts=[Concept(name="Section 45Y/48E", no_autolink=["Section 45Y/48E"])])
    )
    assert autolink_text("Section 45Y 48E", index, "Note") == ("Section 45Y 48E", 0)


@pytest.mark.parametrize("alias", ["", "   ", "a|b", "x[y]", "--"])
def test_an_alias_that_cannot_be_a_link_label_is_ignored(alias):
    index = build_alias_index(Taxonomy(concepts=[Concept(name="Term", aliases=[alias])]))
    text = f"plain {alias} text"
    assert autolink_text(text, index, "Note") == (text, 0)


def test_an_alias_may_start_and_end_with_punctuation():
    index = build_alias_index(
        Taxonomy(concepts=[Concept(name="Section 202", aliases=["202(c)", "(c)(1) order"])])
    )
    assert autolink_text("Under 202(c) today.", index, "Note")[0] == (
        "Under [[Section 202|202(c)]] today."
    )
    assert autolink_text("The (c)(1) order.", index, "Note")[0] == (
        "The [[Section 202|(c)(1) order]]."
    )


def test_an_alias_starting_with_punctuation_still_needs_a_word_boundary():
    index = build_alias_index(Taxonomy(concepts=[Concept(name="Order", aliases=["(c)(1) order"])]))
    text = "Section202(c)(1) order"
    assert autolink_text(text, index, "Note") == (text, 0)


def test_a_match_does_not_span_lines():
    assert link("a capacity\nmarket here") == "a capacity\n[[Market|market]] here"


# Headings and sections


def test_a_setext_h2_starts_a_section():
    assert link("PJM\n\nNext\n---\n\nPJM\n") == (
        "[[PJM Interconnection|PJM]]\n\nNext\n---\n\n[[PJM Interconnection|PJM]]\n"
    )


def test_a_setext_h1_does_not_start_a_section():
    assert link("PJM\n\nNext\n===\n\nPJM\n") == "[[PJM Interconnection|PJM]]\n\nNext\n===\n\nPJM\n"


def test_every_line_of_a_multi_line_setext_heading_is_protected():
    assert link("PJM\nand LMP\n---\n") == "PJM\nand LMP\n---\n"


def test_a_thematic_break_is_not_a_heading_and_starts_no_section():
    assert link("PJM\n\n---\n\nPJM\n") == "[[PJM Interconnection|PJM]]\n\n---\n\nPJM\n"


def test_a_quoted_h2_starts_no_section():
    assert link("PJM\n\n> ## Quoted\n\nPJM\n") == (
        "[[PJM Interconnection|PJM]]\n\n> ## Quoted\n\nPJM\n"
    )


def test_a_rule_with_no_closing_rule_is_not_frontmatter():
    assert link("---\nPJM\n") == "---\n[[PJM Interconnection|PJM]]\n"


# Protected regions


def test_a_link_inside_code_is_not_a_mention():
    assert link("`[[PJM Interconnection]]` and PJM") == (
        "`[[PJM Interconnection]]` and [[PJM Interconnection|PJM]]"
    )


def test_a_link_inside_a_comment_is_not_a_mention():
    assert link("<!-- [[PJM Interconnection]] --> PJM") == (
        "<!-- [[PJM Interconnection]] --> [[PJM Interconnection|PJM]]"
    )


def test_a_link_in_frontmatter_is_not_a_mention():
    assert link('---\nsources: ["[[PJM Interconnection]]"]\n---\n\nPJM\n') == (
        '---\nsources: ["[[PJM Interconnection]]"]\n---\n\n[[PJM Interconnection|PJM]]\n'
    )


def test_a_comment_opener_inside_inline_code_hides_nothing():
    assert link("`<!--` and PJM") == "`<!--` and [[PJM Interconnection|PJM]]"


def test_a_backtick_inside_a_comment_opens_no_code_span():
    assert link("<!-- ` --> PJM ` x") == "<!-- ` --> [[PJM Interconnection|PJM]] ` x"


def test_a_comment_opener_inside_a_fence_hides_nothing_after_it():
    assert link("```\n<!--\n```\n\nPJM\n") == "```\n<!--\n```\n\n[[PJM Interconnection|PJM]]\n"


@pytest.mark.parametrize(
    "text",
    [
        "> ```\n> PJM\n> ```\n",
        "- ```\n  PJM\n  ```\n",
        "1. ~~~\n   PJM\n   ~~~\n",
    ],
)
def test_fences_in_quotes_and_list_items_are_never_touched(text):
    assert link(text) == text


def test_three_backticks_on_one_line_are_inline_code_not_a_fence():
    assert link("``` PJM ``` and PJM") == "``` PJM ``` and [[PJM Interconnection|PJM]]"


@pytest.mark.parametrize(
    "text",
    [
        "Visit PJM.com today",
        "Visit PJM.COM today",
        "Write to info@PJM.com",
        "Data from PJM.org/markets",
        "[PJM]: notes/pjm.md 'PJM'",
        "Text[^PJM]",
    ],
)
def test_domains_link_definitions_and_footnote_markers_are_never_touched(text):
    assert link(text) == text


def test_footnote_text_is_prose():
    assert link("[^1]: PJM filing.") == "[^1]: [[PJM Interconnection|PJM]] filing."


def test_a_bracketed_word_is_prose():
    assert link("[PJM] said so.") == "[[[PJM Interconnection|PJM]]] said so."


# Tables


def test_a_table_inside_a_quote_escapes_the_pipe():
    assert link("> | a |\n> |---|\n> | PJM |\n") == (
        "> | a |\n> |---|\n> | [[PJM Interconnection\\|PJM]] |\n"
    )


def test_a_quoted_table_ends_at_a_quoted_blank_line():
    assert link("> | a |\n> |---|\n> | b |\n>\n> PJM\n") == (
        "> | a |\n> |---|\n> | b |\n>\n> [[PJM Interconnection|PJM]]\n"
    )


def test_a_heading_right_after_a_table_ends_it_and_starts_a_section():
    assert link("| a |\n|---|\n| PJM |\n## PJM\n\nPJM\n") == (
        "| a |\n|---|\n| [[PJM Interconnection\\|PJM]] |\n## PJM\n\n[[PJM Interconnection|PJM]]\n"
    )


def test_a_delimiter_row_with_no_header_is_not_a_table():
    assert link("|---|\nPJM\n") == "|---|\n[[PJM Interconnection|PJM]]\n"


def test_an_identical_name_in_a_table_needs_no_pipe():
    assert link("| ERCOT |\n|---|\n") == "| [[ERCOT]] |\n|---|\n"


# Idempotence


@pytest.mark.parametrize(
    "text",
    [
        "PJM\n\nNext\n---\n\nPJM\n",
        "| PJM |\n|---|\n| PJM |\n| LMP |\n\nLMP and PJM\n",
        "> | a |\n> |---|\n> | PJM |\n",
        "`[[PJM Interconnection]]` and PJM",
        "PJM before [[PJM Interconnection|x]]",
        "The capacity market and the market, the capacity market and the market.",
        "[PJM] and [[PJM Interconnection|PJM]]",
        "## PJM\n\nPJM\n\n## PJM\n\nPJM\n",
        "| [[PJM Interconnection|broken]] |\n|---|\n| PJM |\n",
        "Prices rose[^1]PJM acted, and PJM later agreed.",
        "[x]PJM acted, and PJM later agreed.",
        "[a\nb](c_(d)-PJM) and PJM, then PJM",
        "[[#PJM]] and PJM, then PJM",
        "LMP#---.com^a1:PJM",
        "ERCOT#www.PJM- and more",
        "the capacity market#capacity market",
        "[^open PJM and then PJM",
    ],
)
def test_a_second_pass_changes_nothing(text):
    once = autolink_text(text, INDEX, "Some Note")[0]
    assert autolink_text(once, INDEX, "Some Note") == (once, 0)


def test_unbalanced_markup_cannot_blow_up_matching():
    text = "[" * 3000 + "`" * 3000 + "\n".join(["line | with a pipe"] * 3000)
    assert autolink_text(text, INDEX, "Note") == (text, 0)


@pytest.mark.parametrize(
    "text",
    [
        "a." * 25000,
        "a-" * 25000,
        "a.b-" * 12500,
        "[a](b (c) " * 5000,
        "[a](b " * 8000,
        "[a\n" * 12000,
        "http-" * 10000,
    ],
)
def test_a_long_run_of_almost_markup_cannot_stall_matching(text):
    started = time.monotonic()
    autolink_text(text, INDEX, "Note")
    assert time.monotonic() - started < 5


# CLI edge cases


def test_cli_a_glob_cannot_reach_outside_the_vault(vault):
    outside = write(vault.registry / "Outside.md", "PJM\n")
    result = run_cli("--path", "../registry/*.md")
    assert outside.read_text(encoding="utf-8") == "PJM\n"
    assert result.output.splitlines() == ["link: 0 notes changed, 0 links added, 0 errors"]


def test_cli_an_absolute_glob_is_a_usage_error(vault):
    assert run_cli("--path", "/etc/*.md").exit_code == 2


def test_cli_does_not_rewrite_a_note_with_nothing_to_link(vault):
    note = write(vault.concepts / "Note.md", "Nothing here.\n")
    before = note.stat().st_mtime_ns
    run_cli()
    assert note.stat().st_mtime_ns == before


def test_cli_a_killed_run_resumes_where_it_stopped(vault, monkeypatch):
    first = write(vault.concepts / "A.md", "PJM\n")
    second = write(vault.concepts / "B.md", "PJM\n")
    real_write = autolink.atomic_write_text
    calls = []

    def write_once_then_die(path, text):
        if calls:
            raise KeyboardInterrupt
        calls.append(path)
        real_write(path, text)

    monkeypatch.setattr(autolink, "atomic_write_text", write_once_then_die)
    with pytest.raises(KeyboardInterrupt):
        autolink.link_note(first, build_alias_index(load_taxonomy()))
        autolink.link_note(second, build_alias_index(load_taxonomy()))
    monkeypatch.setattr(autolink, "atomic_write_text", real_write)

    assert second.read_text(encoding="utf-8") == "PJM\n"
    result = run_cli()
    assert result.output.splitlines()[-1] == "link: 1 notes changed, 1 links added, 0 errors"
    assert "[[" in second.read_text(encoding="utf-8")
