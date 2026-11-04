"""Tests for episode selection: what is worth transcribing and mining."""

import re
import time
from collections import Counter
from datetime import date, timedelta
from itertools import permutations
from pathlib import Path

import pytest
import typer
import yaml
from typer.testing import CliRunner

from kb.commands import select as select_command
from kb.config import Paths, get_paths
from kb.feeds import parse_feed
from kb.io import read_jsonl_dicts, write_jsonl
from kb.models import Episode, Show
from kb.selection import (
    RelevanceTerm,
    RelevanceTerms,
    build_selection,
    load_terms,
    score_episode,
)

TODAY = date(2026, 11, 1)
# More than six years back, so these episodes earn no recency bonus.
OLD = date(2018, 1, 1)


def make_show(show_id="volts", tier="core", relevance_filter=False):
    return Show(id=show_id, name=show_id.title(), tier=tier, relevance_filter=relevance_filter)


def make_episode(
    episode_id="ep",
    show_id="volts",
    title=None,
    description="",
    on=OLD,
    duration_sec=3600,
):
    return Episode(
        id=episode_id,
        show_id=show_id,
        guid=f"guid-{episode_id}",
        title=title or episode_id,
        date=on,
        duration_sec=duration_sec,
        description=description,
    )


def make_terms(*pairs):
    return RelevanceTerms(terms=[RelevanceTerm(term=term, weight=weight) for term, weight in pairs])


def scored(terms, title="A chat", description=""):
    episode = make_episode(title=title, description=description)
    return score_episode(episode, make_show(), terms, TODAY)


def keyword_score(terms, title="A chat", description=""):
    return scored(terms, title, description).keyword_score


def keyword_total(terms, title="A chat", description=""):
    return scored(terms, title, description).keyword_total


@pytest.mark.parametrize(("tier", "expected"), [("core", 3.0), ("extended", 1.5), ("watch", 0.5)])
def test_tier_sets_the_base_score(tier, expected):
    scored = score_episode(make_episode(), make_show(tier=tier), make_terms(), TODAY)
    assert scored.score == expected


@pytest.mark.parametrize(
    ("published", "bonus"),
    [
        (TODAY, 2.0),
        (TODAY + timedelta(days=30), 2.0),  # a feed with a future date earns no extra
        (date(2023, 11, 1), 1.0),  # three years old, halfway down the line
        (date(2020, 11, 1), 0.0),  # six years old
        (date(2012, 1, 1), 0.0),  # never negative
    ],
)
def test_recency_bonus_falls_linearly_to_zero_at_six_years(published, bonus):
    scored = score_episode(make_episode(on=published), make_show(tier="watch"), make_terms(), TODAY)
    assert scored.score == pytest.approx(0.5 + bonus, abs=0.01)


def test_title_hit_is_worth_three_description_hits():
    terms = make_terms(("PJM", 1.5))
    assert keyword_score(terms, title="PJM prices") == 4.5
    assert keyword_score(terms, description="PJM prices") == 1.5


def test_each_further_hit_counts_for_less_than_the_one_before():
    terms = make_terms(("PJM", 2.0), ("FERC", 2.0), ("ERCOT", 2.0))
    assert keyword_score(terms, description="PJM") == 2.0
    assert keyword_score(terms, description="PJM, FERC") == pytest.approx(2.0 + 1.3)
    assert keyword_score(terms, description="PJM, FERC, ERCOT") == pytest.approx(2.0 + 1.3 + 0.845)


def test_hits_across_title_and_description_rank_together_with_the_strongest_first():
    terms = make_terms(("FERC", 0.5), ("PJM", 1.0), ("ERCOT", 2.0))
    assert keyword_score(terms, title="PJM prices", description="FERC order") == pytest.approx(
        3.0 + 0.5 * 0.65
    )
    assert keyword_score(terms, title="FERC order", description="ERCOT, PJM") == pytest.approx(
        2.0 + 1.5 * 0.65 + 1.0 * 0.65**2
    )


def test_the_order_of_the_registry_does_not_change_a_score():
    pairs = [("PJM", 2.0), ("FERC", 1.0), ("ERCOT", 0.5)]
    orders = (make_terms(*order) for order in permutations(pairs))
    assert len({keyword_score(terms, description="PJM, FERC, ERCOT") for terms in orders}) == 1


def test_a_term_in_both_fields_scores_in_each():
    terms = make_terms(("PJM", 1.0))
    assert keyword_score(terms, title="PJM", description="PJM") == pytest.approx(3.0 + 0.65)


def test_more_hits_score_higher_where_a_flat_sum_would_have_met_the_cap():
    # Five hits at 2.0 reach 10, so a flat sum could not tell any of these apart.
    words = ["PJM", "ERCOT", "FERC", "MISO", "CAISO", "NYISO", "SPP", "NERC"]
    terms = make_terms(*((word, 2.0) for word in words))
    scores = [keyword_score(terms, description=" ".join(words[:count])) for count in range(5, 9)]
    assert scores == sorted(set(scores))
    assert scores[-1] < 10


def test_the_total_counts_every_hit_in_full():
    terms = make_terms(("PJM", 1.0), ("FERC", 1.0), ("ERCOT", 1.0))
    assert keyword_total(terms, title="PJM", description="FERC, ERCOT") == 5.0


def test_repeating_a_term_within_a_field_does_not_raise_the_score():
    assert keyword_score(make_terms(("PJM", 1.0)), description="PJM PJM PJM") == 1.0


def test_aliases_of_one_term_count_once():
    terms = RelevanceTerms(
        terms=[RelevanceTerm(term="capacity market", weight=1.0, aliases=["BRA", "RPM"])]
    )
    assert keyword_score(terms, description="The capacity market, BRA and RPM") == 1.0


def test_keyword_score_is_capped_at_ten_within_the_total():
    terms = make_terms(("PJM", 2.0), ("FERC", 2.0), ("ERCOT", 2.0))
    episode = make_episode(title="PJM, FERC and ERCOT")
    result = score_episode(episode, make_show(tier="core"), terms, TODAY)
    assert result.keyword_score == 10
    assert result.score == 13.0


@pytest.mark.parametrize(
    ("term", "text", "expected"),
    [
        # Short acronyms are exact and case-sensitive.
        ("PJM", "Inside PJM", True),
        ("PJM", "PJM's auction", True),
        ("ERCOT", "Texas (ERCOT) today", True),
        ("PJM", "pjm auction", False),
        ("MISO", "Miso soup at home", False),
        ("MISO", "MISOs", False),
        ("LMP", "XLMP report", False),
        ("GETs", "He gets it", False),
        ("RECs", "Book recs", False),
        ("ISO-NE", "ISO-NE auction", True),
        ("ISO-NE", "iso-ne auction", False),
        ("45Y", "The 45Y credit", True),
        ("45Y", "145Y", False),
        # Phrases ignore case and stop at word boundaries.
        ("capacity market", "The Capacity Market Explained", True),
        ("capacity market", "capacity marketplace", False),
        ("Henry Hub", "HENRY HUB prices", True),
        ("tolling", "Patrolling the fence", False),
        ("tolling", "Tolling a battery", True),
        # A phrase also covers its plural and its hyphenated and closed-up spellings.
        ("data center", "Data centers everywhere", True),
        ("data center", "data-center demand", True),
        ("data center", "datacenter demand", True),
        ("interconnection queue", "interconnection\nqueue", True),
        # \b never matches after a closing parenthesis.
        ("202(c)", "DOE orders under 202(c)", True),
        ("202(c)", "The 202(c) orders", True),
        ("202(c)", "A 1202(c) filing", False),
    ],
)
def test_term_matching(term, text, expected):
    assert (keyword_score(make_terms((term, 1.0)), title=text) > 0) is expected


def test_reasons_name_what_contributed():
    terms = make_terms(("PJM", 1.0), ("FERC", 1.0), ("ERCOT", 1.0))
    episode = make_episode(title="PJM prices", description="A FERC order")
    reasons = score_episode(episode, make_show(tier="watch"), terms, TODAY).reasons
    assert "tier:watch" in reasons
    assert "title:PJM" in reasons
    assert "desc:FERC" in reasons
    assert not any("ERCOT" in reason for reason in reasons)


def test_html_markup_in_a_description_is_not_scored():
    terms = make_terms(("capacity market", 1.0), ("PG&E", 2.0))
    assert keyword_score(terms, description='<a href="/capacity-market">Notes</a>') == 0
    assert keyword_score(terms, description="<p>Rates at PG&amp;E</p>") == 2.0


@pytest.mark.parametrize(
    "markup",
    [
        "<a\nhref='/capacity-market'>Notes</a>",
        '<img src="/capacity-market.png"/>',
        '<div data-topic="capacity market"><br/></div>',
        "<section class=capacity-market>Notes</section>",
    ],
)
def test_markup_left_in_a_stored_field_is_not_scored(markup):
    assert keyword_score(make_terms(("capacity market", 1.0)), description=markup) == 0


def stored_by_feeds(*tags):
    """One episode exactly as kb feeds would store it, from the bytes of a feed item."""
    item = "<guid>g</guid><pubDate>Mon, 03 Jun 2024 10:00:00 GMT</pubDate>" + "".join(tags)
    xml = f"<rss><channel><item>{item}</item></channel></rss>".encode()
    return parse_feed(xml, make_show(), "https://feed.example/rss", {}).episodes[0]


INEQUALITY_NOTES = (
    "<description><![CDATA[<p>When reserves fall &lt; 6%, prices spike in PJM.</p>"
    "<p>We cover ERCOT, FERC and NERC.</p>"
    "<p>Scarcity adders can push LMP &gt; $1000/MWh.</p>]]></description>"
)


def test_text_between_inequality_signs_in_stored_show_notes_is_scored():
    # feeds stores text, so these signs are real. Read as HTML, all between them is one tag.
    episode = stored_by_feeds("<title>A chat</title>", INEQUALITY_NOTES)
    assert "We cover ERCOT" in episode.description
    terms = make_terms(("ERCOT", 1.0), ("FERC", 2.0))
    assert score_episode(episode, make_show(), terms, TODAY).keyword_total == 3.0


def test_a_filtered_show_keeps_show_notes_with_inequality_signs():
    episode = stored_by_feeds("<title>A chat</title>", INEQUALITY_NOTES)
    shows = [make_show(relevance_filter=True)]
    assert select([episode], shows, make_terms(("FERC", 3.0))) == [episode.id]


def test_text_between_inequality_signs_in_a_title_is_scored():
    title = "Is LCOE < LMP? PJM, ERCOT and FERC say prices > cost"
    assert keyword_score(make_terms(("ERCOT", 1.0)), title=title) == 3.0


@pytest.mark.parametrize(
    "text",
    [
        "Reserves < 6% while ERCOT prices > $1000",
        "Reserves <6% while ERCOT prices >$1000",
        "gas<coal and ERCOT power>gas",  # the first sign is followed by what could be a tag name
        "x<y while ERCOT z>w",
    ],
)
def test_inequality_signs_do_not_read_as_tags(text):
    assert keyword_score(make_terms(("ERCOT", 1.0)), description=text) == 1.0


def select(episodes, shows=None, terms=None, budget_hours=1000.0, max_per_show=None, since=None):
    selected = build_selection(
        episodes,
        shows or [make_show()],
        terms or make_terms(),
        budget_hours,
        max_per_show,
        since,
        TODAY,
    )
    return [item.episode.id for item in selected]


def test_selection_runs_from_highest_score_to_lowest():
    shows = [make_show("core", "core"), make_show("watch", "watch")]
    episodes = [
        make_episode("watch-old", "watch"),  # 0.5
        make_episode("core-keyword", "core", title="PJM prices"),  # 3.0 + 3.0
        make_episode("core-plain", "core"),  # 3.0
        make_episode("watch-recent", "watch", on=TODAY),  # 0.5 + 2.0
    ]
    assert select(episodes, shows, make_terms(("PJM", 1.0))) == [
        "core-keyword",
        "core-plain",
        "watch-recent",
        "watch-old",
    ]


@pytest.mark.parametrize(
    ("duration_sec", "kept"), [(479, False), (480, True), (None, True), (0, True)]
)
def test_episodes_shorter_than_eight_minutes_are_excluded(duration_sec, kept):
    assert select([make_episode(duration_sec=duration_sec)]) == (["ep"] if kept else [])


@pytest.mark.parametrize(
    "title",
    ["Trailer", "Season 3 Trailer", "TRAILER: Meet the hosts", "(trailer) A new show"],
)
def test_trailers_are_excluded(title):
    assert select([make_episode(title=title)]) == []


@pytest.mark.parametrize(
    "title",
    [
        "RERUN: The PJM Auction",
        "The PJM Auction (Re-run)",
        "Replay: Grid 101",
        "Encore: Grid 101",
        "An Encore Episode on Grid 101",
        "Rebroadcast: Grid 101",
        "Re-broadcast - Grid 101",
        "Best of 2023: Grid 101",
        "The Best Of Volts",
        "[REPLAY] Grid 101",
        "Grid 101 - Rebroadcast",
        "Grid 101 | Encore",
        "Encore Presentation: Grid 101",
        "Volts: Best of 2023",
        # A qualifier before the word.
        "Summer Rerun: How PJM Works",
        "Holiday Encore: The Texas Freeze",
        "Weekend Replay: Grid 101",
        "Classic Rerun - Grid 101",
        "Friday Replay | Grid 101",
        "Listener Favorite Rerun: Grid 101",
        "Grid 101 (Summer Reruns)",
        "Grid 101 - Holiday Encore",
        "Ep 45 Rerun",
        "Ep. 45 Rerun",
        "Episode 45 Rerun",
        "#45 Rerun",
        "E45 Encore",
        "S3E12 Rerun",
        "Grid News Ep 45 Rerun",
        "Labor Day Rerun: How PJM Works",
        "Memorial Day Encore: Grid 101",
        "New Year's Encore: Grid 101",
        "New Year Replay: Grid 101",
        "Year-End Rerun: Grid 101",
        "Flashback Rerun: Grid 101",
        "Evergreen Replay: Grid 101",
        "Season 2 Rerun",
        "S2 Rerun: Grid 101",
        # A word after it that makes it a label.
        "Encore Broadcast: Grid 101",
        "Encore Special: Grid 101",
        "Rerun Week: Grid 101",
        # Provenance after the word.
        "How PJM Works (Rebroadcast from 2021)",
        "How PJM Works (Rerun of Episode 12)",
        "How PJM Works [Replay, first aired May 2021]",
        "How PJM Works (Encore with a new introduction)",
        "How PJM Works - Rerun from 2021",
        "Rerun of Episode 12: How PJM Works",
        "Rerun of Ep. 12: How PJM Works",
        "Rerun of #12: How PJM Works",
        "Replay of Our 2021 Interview With Jigar Shah",
        "Rerun from 2021: How PJM Works",
        "Rerun 2021: How PJM Works",
        "Rerun Ep 12: How PJM Works",
        "Encore From the Archives: The Texas Freeze",
        "Rerun, originally aired in 2021: How PJM Works",
        "Summer Rerun from 2021: How PJM Works",
        'Replay of "The Texas Freeze"',
        "Rerun of “How PJM Works”",
        # A separator other than a colon, a bar, a bracket or a dash.
        "Encore! The Texas Freeze",
        "Encore. The Texas Freeze",
        "Rerun... How PJM Works",
        "Rerun / How PJM Works",
        "Rerun; How PJM Works",
        "Rerun • How PJM Works",
        "Rerun ~ How PJM Works",
        "Rerun >> How PJM Works",
        "Rerun 🔁 How PJM Works",
        "**Rerun** How PJM Works",
        "Why did Texas freeze? Rerun",
        "<b>Rerun</b>: How PJM Works",
        "Rerun &#8211; How PJM Works",  # the dash exists only once the reference is decoded
        # The two-word marker.
        "Best-of: Grid 101",
        "Best-Of 2023",
        "Best of: Grid 101",
        "Our Best of 2023",
        "Grid News Best of 2023",
        "Summer Best Of: Grid 101",
        "Holiday Best-of: Grid 101",
        "Grid 101 - Best-of",
        "Year-End Best-Of: Grid 101",
        "2023 Best Of: Grid 101",
        "A Best-Of Episode: Grid 101",
        "Our Best of Edition",
    ],
)
def test_reruns_marked_in_the_title_are_excluded(title):
    assert select([make_episode(title=title)]) == []


@pytest.mark.parametrize(
    "title",
    [
        "Hydrogen tube trailers on the highway",
        "Trailblazers of solar",
        "Rerouting power around congestion",
        "Best practices for queue reform",
        "The best of both worlds: solar plus storage",
        "The Best of Both Worlds: Solar Plus Storage",
        "Making the best of a bad queue",
        "enCore Energy and the uranium restart",
        "Why PJM must rerun its auction",
        "Rerun the auction? PJM's next move",
        "Coal's encore",
        "Instant replay of the Texas freeze",
        # Punctuation that carries a sentence on, or joins a word, does not end a label.
        "Rerun? The PJM auction question",
        "Rerun, reform or repeal: the auction debate",
        "Encore's uranium restart",
        "Encore & Energy Fuels: the uranium restart",
        "Encore.org and climate jobs",
        "Replay-proof telemetry for substations",
        # An everyday noun before the word is a headline. Only the closed list is a label.
        "The PJM auction rerun: what happens next",
        "Capacity Auction Rerun: What FERC Ordered",
        "Nuclear's Encore: Restarting Palisades",
        "A spring encore for offshore wind",
        "The summer rerun of the PJM auction",
        "Instant Replay: How NERC Reads the Data",
        "Order 2023 Replay: What Stuck",
        # The word in a sentence, with no sign of where an episode came from.
        "Why FERC ordered a rerun (and what it means)",
        "Rerun of the PJM auction",
        "Replay attacks on grid software",
        "Encore for coal: the comeback",
        "Why did PJM rerun? Replay the tape",
        "Rerun week after week: the PJM auction",
        "Election Day in PJM: a rerun?",
        "Season 2 of the capacity auction",
        # The two-word marker in ordinary English.
        "Best-of-breed batteries for the grid",
        "Best of breed: batteries for the grid",
        "The best-of-both-worlds tariff",
        "Why this year's bids were the best of a bad lot",
        "Best of all, it is cheap",
        "Best of luck to FERC",
        "The Best of Times for Solar",
        "Solar is the best of the renewables",
    ],
)
def test_ordinary_titles_are_not_mistaken_for_trailers_or_reruns(title):
    assert select([make_episode(title=title)]) == ["ep"]


def test_a_hostile_title_is_classified_in_linear_time():
    # Titles are untrusted and uncapped. A regex that backtracks here takes 19 seconds.
    started = time.perf_counter()
    select([make_episode(title="(" * 20_000)])
    assert time.perf_counter() - started < 5


def test_a_rerun_marker_outside_the_title_does_not_exclude():
    assert select([make_episode(description="A replay of our 2019 talk")]) == ["ep"]


@pytest.mark.parametrize(
    "title",
    ["Volts Rerun: How PJM Works", "volts encore - Grid 101", "Volts Best of 2023"],
)
def test_a_show_name_before_the_marker_counts_as_the_start_of_the_title(title):
    assert select([make_episode(title=title)], [make_show()]) == []


def test_a_show_name_holding_a_marker_does_not_mark_its_own_titles():
    episode = make_episode(show_id="encore", title="Encore: How PJM Works")
    assert select([episode], [make_show("encore")]) == ["ep"]


def test_a_trailer_is_found_through_leftover_markup():
    assert select([make_episode(title="<b>Trailer</b>")]) == []


@pytest.mark.parametrize(("weight", "kept"), [(2.9, False), (3.0, True)])
def test_filtered_show_needs_a_keyword_score_of_three(weight, kept):
    episode = make_episode(description="PJM prices")
    shows = [make_show(relevance_filter=True)]
    assert select([episode], shows, make_terms(("PJM", weight))) == (["ep"] if kept else [])


def test_a_filtered_show_counts_every_hit_in_full():
    # Diminishing returns rank episodes. Whether an episode is on topic at all is a plain sum.
    episode = make_episode(description="PJM, FERC, ERCOT")
    terms = make_terms(("PJM", 1.0), ("FERC", 1.0), ("ERCOT", 1.0))
    assert select([episode], [make_show(relevance_filter=True)], terms) == ["ep"]


def test_unfiltered_show_keeps_an_episode_with_no_keywords():
    assert select([make_episode()], [make_show()], make_terms(("PJM", 1.0))) == ["ep"]


def test_since_keeps_episodes_from_that_date_onward():
    episodes = [
        make_episode("before", on=date(2023, 12, 31)),
        make_episode("on", on=date(2024, 1, 1)),
        make_episode("after", on=date(2024, 1, 2)),
    ]
    assert select(episodes, since=date(2024, 1, 1)) == ["after", "on"]


def test_an_episode_from_a_show_outside_the_registry_is_skipped():
    assert select([make_episode("orphan", "gone"), make_episode("kept")]) == ["kept"]


CROSS_POST_SHOWS = [make_show("core", "core"), make_show("watch", "watch")]


def cross_post_pair(core_title, watch_title, gap_days=3, core_sec=3600, watch_sec=3600):
    """One episode on a core show and a watch show. Tier makes the core copy score higher."""
    published = date(2024, 3, 1)
    watch_date = published + timedelta(gap_days)
    return [
        make_episode("watch-copy", "watch", watch_title, on=watch_date, duration_sec=watch_sec),
        make_episode("core-copy", "core", core_title, on=published, duration_sec=core_sec),
    ]


@pytest.mark.parametrize(
    ("core_title", "watch_title"),
    [
        ("Why PJM's Prices Spiked!", "why pjm's prices spiked"),  # same once normalized
        (
            "How Data Centers Are Reshaping the PJM Power Market",
            "How Data Centers Are Reshaping PJM Power Markets",
        ),  # token_set_ratio 94.9
        (
            "The Future of Nuclear Power in America",
            "The Interchange: The Future of Nuclear Power in America",
        ),  # a show prefix
    ],
)
def test_a_cross_post_keeps_only_the_higher_scoring_copy(core_title, watch_title):
    episodes = cross_post_pair(core_title, watch_title)
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy"]


def test_a_title_escaped_twice_still_matches_its_cross_post():
    # CDATA around an entity leaves it in the parsed title, where it would split the word.
    episodes = cross_post_pair("What&#8217;s next for PJM", "What's next for PJM")
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy"]


def test_titles_that_differ_between_inequality_signs_are_not_cross_posts():
    episodes = cross_post_pair(
        "Prices < cost in PJM, why auctions > everything else",
        "Prices < cost in Texas, how batteries > everything else",
    )
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy", "watch-copy"]


def test_a_title_on_three_shows_keeps_one_copy():
    shows = [*CROSS_POST_SHOWS, make_show("extended", "extended")]
    episodes = [
        *cross_post_pair("Grid news", "Grid news"),
        make_episode("extended-copy", "extended", "Grid news", on=date(2024, 3, 2)),
    ]
    assert select(episodes, shows) == ["core-copy"]


def test_a_tied_cross_post_keeps_the_same_copy_whatever_the_input_order():
    copies = [
        make_episode("b-copy", "core", "Grid news", on=date(2024, 3, 1)),
        make_episode("a-copy", "other", "Grid news", on=date(2024, 3, 1)),
    ]
    shows = [make_show("core", "core"), make_show("other", "core")]
    for ordering in permutations(copies):
        assert select(list(ordering), shows) == ["a-copy"]


def test_score_not_tier_decides_which_cross_post_copy_survives():
    episodes = [
        make_episode("core-copy", "core", "Grid news", on=date(2024, 3, 1)),
        make_episode("watch-copy", "watch", "Grid news", "PJM and more", on=date(2024, 3, 2)),
    ]
    assert select(episodes, CROSS_POST_SHOWS, make_terms(("PJM", 5.0))) == ["watch-copy"]


def test_titles_below_the_similarity_threshold_are_both_kept():
    # token_set_ratio 90.1
    episodes = cross_post_pair(
        "How batteries earn money in Texas", "How battery owners earn money in Texas"
    )
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy", "watch-copy"]


@pytest.mark.parametrize(
    ("core_title", "watch_title", "expected"),
    [
        # token_set_ratio 92.7, just over the line.
        (
            "Inside the fight over Texas grid reliability",
            "Inside the battle over Texas grid reliability",
            ["core-copy"],
        ),
        # token_set_ratio 91.8, just under it.
        (
            "How batteries earn money in Texas",
            "How batteries make money in Texas",
            ["core-copy", "watch-copy"],
        ),
    ],
)
def test_the_similarity_line_sits_at_ninety_two(core_title, watch_title, expected):
    assert select(cross_post_pair(core_title, watch_title), CROSS_POST_SHOWS) == expected


SIMILAR_TITLE_PAIR = (  # token_set_ratio 94.9
    "How Data Centers Are Reshaping the PJM Power Market",
    "How Data Centers Are Reshaping PJM Power Markets",
)


@pytest.mark.parametrize(
    ("core_title", "watch_title"), [("Grid news", "Grid news"), SIMILAR_TITLE_PAIR]
)
@pytest.mark.parametrize(
    ("gap_days", "merged"), [(14, True), (-14, True), (15, False), (-15, False)]
)
def test_cross_posts_must_fall_within_fourteen_days(core_title, watch_title, gap_days, merged):
    episodes = cross_post_pair(core_title, watch_title, gap_days)
    expected = ["core-copy"] if merged else ["core-copy", "watch-copy"]
    assert select(episodes, CROSS_POST_SHOWS) == expected


# Each pair is two real episodes with titles that look alike. Losing a real episode is worse than
# transcribing a duplicate, so a similar title alone never merges anything.
DISTINCT_EPISODES_WITH_SIMILAR_TITLES = [
    (
        "What the PJM capacity auction means for data centers",
        "What the MISO capacity auction means for data centers",
    ),
    ("Why PJM needs new gas plants now", "Why PJM needs new nuclear plants now"),
    (
        "Why offshore wind is failing in New England",
        "Why offshore wind is failing in New York",
    ),
    ("Jigar Shah", "Jigar Shah on the Loan Programs Office"),
]
UNKNOWN_SECONDS = [None, 0, 86_400]  # missing, or too broken to believe


@pytest.mark.parametrize(("core_title", "watch_title"), DISTINCT_EPISODES_WITH_SIMILAR_TITLES)
@pytest.mark.parametrize(
    ("core_sec", "watch_sec"),
    [
        (3600, 3900),
        *((3600, unknown) for unknown in UNKNOWN_SECONDS),
        *((unknown, 3600) for unknown in UNKNOWN_SECONDS),
        (None, None),
    ],
)
def test_similar_titles_stay_apart_unless_both_lengths_are_known_and_agree(
    core_title, watch_title, core_sec, watch_sec
):
    episodes = cross_post_pair(core_title, watch_title, core_sec=core_sec, watch_sec=watch_sec)
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy", "watch-copy"]


@pytest.mark.parametrize(("core_title", "watch_title"), DISTINCT_EPISODES_WITH_SIMILAR_TITLES)
def test_similar_titles_of_matching_length_merge_even_when_the_episodes_differ(
    core_title, watch_title
):
    # The limit of the rule: nothing here tells these apart from a real cross-post.
    episodes = cross_post_pair(core_title, watch_title, core_sec=3600, watch_sec=3700)
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy"]


def three_episodes_around_one_short_title(*lengths):
    published = date(2024, 3, 1)
    short, permits, merchant = lengths
    return [
        make_episode("short", "core", "Transmission", on=published, duration_sec=short),
        make_episode(
            "permits",
            "a",
            "Transmission permitting after Loper",
            on=published,
            duration_sec=permits,
        ),
        make_episode(
            "merchant",
            "b",
            "The merchant transmission business",
            on=published,
            duration_sec=merchant,
        ),
    ]


SHORT_TITLE_SHOWS = [
    make_show("core", "core"),
    make_show("a", "extended"),
    make_show("b", "extended"),
]


@pytest.mark.parametrize(
    "lengths", [(1800, 2400, 3000), (None, None, None), (1800, None, 3000), (0, 86_400, 3000)]
)
def test_one_short_title_does_not_remove_each_episode_containing_it(lengths):
    episodes = three_episodes_around_one_short_title(*lengths)
    assert len(select(episodes, SHORT_TITLE_SHOWS)) == 3


def test_a_short_title_removes_the_episodes_that_also_match_its_length():
    # The limit of the rule again. token_set_ratio scores 100 for a title inside another title.
    episodes = three_episodes_around_one_short_title(3600, 3600, 3700)
    assert select(episodes, SHORT_TITLE_SHOWS) == ["short"]


@pytest.mark.parametrize(
    ("core_sec", "watch_sec"),
    [
        (None, None),
        *((3600, unknown) for unknown in UNKNOWN_SECONDS),
        *((unknown, 3600) for unknown in UNKNOWN_SECONDS),
    ],
)
def test_equal_titles_merge_when_a_length_is_unknown(core_sec, watch_sec):
    episodes = cross_post_pair("Grid news!", "grid news", core_sec=core_sec, watch_sec=watch_sec)
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy"]


def test_equal_titles_with_lengths_that_disagree_are_both_kept():
    episodes = cross_post_pair("Data Centers", "Data Centers", core_sec=1500, watch_sec=2057)
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy", "watch-copy"]


@pytest.mark.parametrize(
    ("core_title", "watch_title"), [("Grid news", "Grid news"), SIMILAR_TITLE_PAIR]
)
@pytest.mark.parametrize(
    ("core_sec", "watch_sec", "merged"),
    [
        (600, 780, True),  # 180 seconds, which is more than 5 percent of a short episode
        (600, 781, False),
        (781, 600, False),
        (7200, 7578, True),  # 5 percent of the longer length is 378.9 seconds
        (7200, 7579, False),
        (7579, 7200, False),
    ],
)
def test_lengths_agree_within_the_larger_of_three_minutes_and_five_percent(
    core_title, watch_title, core_sec, watch_sec, merged
):
    episodes = cross_post_pair(core_title, watch_title, core_sec=core_sec, watch_sec=watch_sec)
    expected = ["core-copy"] if merged else ["core-copy", "watch-copy"]
    assert select(episodes, CROSS_POST_SHOWS) == expected


SHOWS_WITH_A_THIRD_NAME = [
    *CROSS_POST_SHOWS,
    make_show("third-show", "watch").model_copy(update={"name": "Third Show"}),
]


@pytest.mark.parametrize(
    ("core_title", "watch_title"),
    [
        ("Grid news", "Core: Grid news"),  # the other copy's show
        ("Watch: Grid news", "Grid news"),  # its own show
        ("Watch - Grid news", "Core | Grid news"),  # both, however they are punctuated
        ("Third Show: Grid news", "Grid news"),  # a registered show that carries neither copy
    ],
)
def test_equal_titles_ignore_a_leading_show_name(core_title, watch_title):
    episodes = cross_post_pair(core_title, watch_title, core_sec=None, watch_sec=None)
    assert select(episodes, SHOWS_WITH_A_THIRD_NAME) == ["core-copy"]


@pytest.mark.parametrize(
    ("core_title", "watch_title"),
    [
        ("Watchdogs Grid news", "Grid news"),  # a longer word that opens with the name
        ("Grid news: Watch", "Grid news"),  # the name, but not leading
        ("Open Circuit: Grid news", "Grid news"),  # a prefix, but no registered show's name
    ],
)
def test_only_a_leading_registered_show_name_is_ignored(core_title, watch_title):
    episodes = cross_post_pair(core_title, watch_title, core_sec=None, watch_sec=None)
    assert select(episodes, SHOWS_WITH_A_THIRD_NAME) == ["core-copy", "watch-copy"]


def test_a_title_that_is_only_a_show_name_is_still_a_title():
    episodes = cross_post_pair("Core", "Core", core_sec=None, watch_sec=None)
    assert select(episodes, CROSS_POST_SHOWS) == ["core-copy"]


def test_a_show_name_is_ignored_for_equality_and_not_for_similarity():
    # Without its name this title is "weekly", which token_set_ratio finds inside the other.
    shows = [
        *CROSS_POST_SHOWS,
        make_show("oil", "watch").model_copy(update={"name": "Oil Markets"}),
    ]
    episodes = cross_post_pair("Oil Markets Weekly", "Weekly energy recap")
    assert select(episodes, shows) == ["core-copy", "watch-copy"]


def test_one_show_repeating_a_title_is_not_a_cross_post():
    episodes = [
        make_episode("week-1", title="Weekly news roundup", on=date(2024, 3, 8)),
        make_episode("week-2", title="Weekly news roundup", on=date(2024, 3, 1)),
    ]
    assert select(episodes) == ["week-1", "week-2"]


def edition(episode_id, extension, title="BESS revenues in ERCOT", duration_sec=2771, **fields):
    episode = make_episode(episode_id, title=title, duration_sec=duration_sec, **fields)
    url = f"https://podcast.example.com/deliveries/{episode_id}.{extension}?d=token"
    return episode.model_copy(update={"audio_url": url})


@pytest.mark.parametrize("order", [("video", "audio"), ("audio", "video")])
def test_a_video_edition_gives_way_to_its_audio_edition(order):
    editions = {"video": edition("ep-video", "mp4"), "audio": edition("ep-audio", "mp3")}
    assert select([editions[name] for name in order]) == ["ep-audio"]


def test_a_video_edition_with_no_audio_twin_is_kept():
    assert select([edition("ep-video", "mp4")]) == ["ep-video"]


@pytest.mark.parametrize(
    "audio_fields",
    [
        {"duration_sec": 2137},
        {"duration_sec": None},
        {"title": "BESS revenues in CAISO"},
        {"on": date(2018, 1, 2)},
    ],
)
def test_editions_must_share_date_title_and_known_length(audio_fields):
    episodes = [edition("ep-video", "mp4"), edition("ep-audio", "mp3", **audio_fields)]
    assert sorted(select(episodes)) == ["ep-audio", "ep-video"]


def test_two_audio_files_of_one_title_are_both_kept():
    episodes = [edition("ep-a", "mp3"), edition("ep-b", "m4a")]
    assert sorted(select(episodes)) == ["ep-a", "ep-b"]


def test_titles_that_normalize_to_nothing_are_not_cross_posts():
    assert select(cross_post_pair("???", "!!!"), CROSS_POST_SHOWS) == ["core-copy", "watch-copy"]


def test_an_excluded_copy_does_not_suppress_the_other_copy():
    core_copy, watch_copy = cross_post_pair("Grid news", "Grid news")[::-1]
    short_core_copy = core_copy.model_copy(update={"duration_sec": 300})
    assert select([short_core_copy, watch_copy], CROSS_POST_SHOWS) == ["watch-copy"]


def test_a_copy_dropped_by_the_show_cap_does_not_suppress_the_other_copy():
    episodes = [
        make_episode("core-top", "core", "PJM prices", on=date(2024, 3, 1)),
        *cross_post_pair("Grid news", "Grid news"),
    ]
    selected = select(episodes, CROSS_POST_SHOWS, make_terms(("PJM", 1.0)), max_per_show=1)
    assert selected == ["core-top", "watch-copy"]


def by_falling_score(*durations):
    """Episodes in one show whose dates make each score lower than the one before."""
    return [
        make_episode(f"ep{index}", on=date(2026, 1, 28 - index), duration_sec=duration)
        for index, duration in enumerate(durations, start=1)
    ]


def test_budget_stops_at_the_first_episode_that_does_not_fit():
    episodes = by_falling_score(3600, 7200, 1800)
    assert select(episodes, budget_hours=2.0) == ["ep1"]


def test_budget_can_be_filled_exactly():
    assert select(by_falling_score(3600, 3600, 3600), budget_hours=2.0) == ["ep1", "ep2"]


@pytest.mark.parametrize(("budget_hours", "count"), [(1.49, 1), (1.5, 2), (2.25, 3)])
def test_an_unknown_duration_costs_forty_five_minutes(budget_hours, count):
    episodes = by_falling_score(None, None, None)
    assert len(select(episodes, budget_hours=budget_hours)) == count


@pytest.mark.parametrize(("budget_hours", "kept"), [(0.74, False), (0.75, True)])
def test_a_zero_duration_costs_the_same_as_an_unknown_one(budget_hours, kept):
    assert select(by_falling_score(0), budget_hours=budget_hours) == (["ep1"] if kept else [])


def test_a_garbage_duration_is_budgeted_as_unknown_instead_of_ending_the_fill():
    # 10,000 hours: a feed reporting milliseconds. Taken at face value it would stop the fill.
    episodes = by_falling_score(3600, 36_000_000, 1800)
    assert select(episodes, budget_hours=2.25) == ["ep1", "ep2", "ep3"]


@pytest.mark.parametrize(
    ("duration_sec", "budget_hours", "kept"),
    [
        (12 * 3600, 11.9, False),  # plausible, so it costs its full length
        (12 * 3600, 12.0, True),
        (12 * 3600 + 1, 0.75, True),  # past the line, so it costs forty-five minutes
    ],
)
def test_lengths_above_twelve_hours_are_budgeted_as_unknown(duration_sec, budget_hours, kept):
    assert select(by_falling_score(duration_sec), budget_hours=budget_hours) == (
        ["ep1"] if kept else []
    )


def test_a_zero_budget_selects_nothing():
    assert select(by_falling_score(3600), budget_hours=0.0) == []


def test_a_duplicate_too_long_for_the_budget_left_does_not_stop_the_budget():
    copies = cross_post_pair("Grid news", "Grid news")
    filler = make_episode("filler", "watch", on=date(2023, 1, 1), duration_sec=1800)
    assert select([*copies, filler], CROSS_POST_SHOWS, budget_hours=1.5) == [
        "core-copy",
        "filler",
    ]


def test_an_episode_over_the_show_cap_does_not_stop_the_budget():
    shows = [make_show("a", "core"), make_show("b", "watch")]
    episodes = [
        make_episode("a1", "a", on=date(2026, 1, 2)),
        make_episode("a2", "a", on=date(2026, 1, 1), duration_sec=36000),
        make_episode("b1", "b"),
    ]
    assert select(episodes, shows, budget_hours=2.0, max_per_show=1) == ["a1", "b1"]


def test_max_per_show_keeps_each_shows_top_episodes():
    shows = [make_show("a", "core"), make_show("b", "watch")]
    episodes = [
        make_episode("a1", "a", on=date(2026, 1, 3)),
        make_episode("a2", "a", on=date(2026, 1, 2)),
        make_episode("a3", "a", on=date(2026, 1, 1)),
        make_episode("b1", "b", on=date(2026, 1, 3)),
    ]
    assert select(episodes, shows, max_per_show=2) == ["a1", "a2", "b1"]


def test_without_max_per_show_a_show_has_no_limit():
    assert len(select(by_falling_score(3600, 3600, 3600))) == 3


def test_ties_order_newest_first_then_by_id_whatever_the_input_order():
    # All past the six-year line in one show, so every score is exactly 3.0.
    episodes = [
        make_episode("b", on=date(2018, 1, 1)),
        make_episode("a", on=date(2018, 1, 1)),
        make_episode("c", on=date(2019, 1, 1)),
    ]
    for ordering in permutations(episodes):
        assert select(list(ordering)) == ["c", "a", "b"]


@pytest.fixture
def kb(tmp_path, monkeypatch):
    """A temp repo with one core show, one watch show and one term."""
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    paths = get_paths()
    paths.registry.mkdir(parents=True)
    paths.catalog.mkdir(parents=True)
    shows = [
        {"id": "volts", "name": "Volts", "tier": "core"},
        {"id": "gridtalk", "name": "Grid Talk", "tier": "watch"},
    ]
    (paths.registry / "podcasts.yaml").write_text(yaml.safe_dump({"shows": shows}), "utf-8")
    terms = [{"term": "PJM", "weight": 1.0}]
    (paths.registry / "relevance.yaml").write_text(yaml.safe_dump({"terms": terms}), "utf-8")
    return paths


def write_catalog(paths, show_id, *episodes):
    write_jsonl(paths.catalog_episodes / f"{show_id}.jsonl", episodes)


def stock_catalog(paths):
    """Scores, all past the recency line: v-pjm 6.0, v-chat 3.0, g-chat 0.5."""
    write_catalog(
        paths,
        "volts",
        make_episode("v-chat", "volts"),
        make_episode("v-pjm", "volts", "PJM prices"),
    )
    write_catalog(paths, "gridtalk", make_episode("g-chat", "gridtalk"))


def run_cli(*args, color=False):
    parent = typer.Typer()
    parent.callback()(lambda: None)
    parent.add_typer(select_command.app, name=select_command.NAME)
    return CliRunner().invoke(parent, ["select", *args], color=color)


def selected_ids(paths):
    return [row["episode_id"] for row in read_jsonl_dicts(paths.selection)]


def test_run_writes_each_row_with_its_rank_and_reasons(kb):
    stock_catalog(kb)
    assert run_cli("run").exit_code == 0
    rows = read_jsonl_dicts(kb.selection)
    assert rows[0] == {
        "rank": 1,
        "episode_id": "v-pjm",
        "show_id": "volts",
        "date": "2018-01-01",
        "title": "PJM prices",
        "duration_sec": 3600,
        "score": 6.0,
        "reasons": ["tier:core", "title:PJM", "keywords:3", "recency:0.00"],
    }
    assert [(row["rank"], row["episode_id"]) for row in rows] == [
        (1, "v-pjm"),
        (2, "v-chat"),
        (3, "g-chat"),
    ]


def test_run_reads_sponsor_patterns_from_the_registry(kb):
    terms = {"terms": [{"term": "PJM", "weight": 1.0}], "sponsor_patterns": ["brought to you by"]}
    (kb.registry / "relevance.yaml").write_text(yaml.safe_dump(terms), "utf-8")
    copy = "Volts is brought to you by a PJM trader."
    write_catalog(kb, "volts", make_episode("v-chat", "volts", description=copy))
    assert run_cli("run").exit_code == 0
    assert "desc:PJM" not in read_jsonl_dicts(kb.selection)[0]["reasons"]


def test_run_reports_how_much_it_selected(kb):
    stock_catalog(kb)
    output = run_cli("run", "--budget-hours", "2").output
    assert "2 of 3" in output
    assert "2.0" in output


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (["--budget-hours", "2"], ["v-pjm", "v-chat"]),
        (["--max-per-show", "1"], ["v-pjm", "g-chat"]),
        (["--show", "gridtalk"], ["g-chat"]),
        (["--show", "gridtalk", "--show", "volts"], ["v-pjm", "v-chat", "g-chat"]),
    ],
)
def test_run_flags_limit_the_selection(kb, args, expected):
    stock_catalog(kb)
    assert run_cli("run", *args).exit_code == 0
    assert selected_ids(kb) == expected


def test_run_since_drops_older_episodes(kb):
    write_catalog(
        kb,
        "volts",
        make_episode("v-old", "volts", on=date(2023, 12, 31)),
        make_episode("v-new", "volts", on=date(2024, 1, 1)),
    )
    assert run_cli("run", "--since", "2024-01-01").exit_code == 0
    assert selected_ids(kb) == ["v-new"]


def test_run_measures_recency_from_today(kb):
    write_catalog(kb, "volts", make_episode("v-today", "volts", on=date.today()))
    assert run_cli("run").exit_code == 0
    assert "recency:2.00" in read_jsonl_dicts(kb.selection)[0]["reasons"]


def test_run_budget_defaults_to_six_hundred_hours(kb):
    write_catalog(kb, "volts", *(make_episode(f"v{index}", "volts") for index in range(601)))
    assert run_cli("run").exit_code == 0
    assert len(selected_ids(kb)) == 600


def test_run_ignores_a_show_with_no_catalog_yet(kb):
    write_catalog(kb, "volts", make_episode("v-chat", "volts"))
    assert run_cli("run").exit_code == 0
    assert selected_ids(kb) == ["v-chat"]


def test_run_skips_unreadable_catalog_lines_and_says_how_many(kb):
    write_catalog(kb, "volts", make_episode("v-before", "volts"))
    with (kb.catalog_episodes / "volts.jsonl").open("ab") as stream:
        stream.write(b"\n")  # a blank line is not damage
        stream.write(b'{"id": "cut off\n')
        stream.write(b'{"id": "missing-the-other-fields"}\n')
        stream.write(b"\xff\xfe not utf-8\n")
        stream.write(make_episode("v-after", "volts").model_dump_json().encode() + b"\n")
    result = run_cli("run")
    assert result.exit_code == 0
    assert selected_ids(kb) == ["v-after", "v-before"]
    assert "3" in result.output.splitlines()[0]


def test_a_line_separator_inside_a_title_does_not_split_the_catalog_line(kb):
    write_catalog(kb, "volts", make_episode("v-chat", "volts", "Grid\u2028news"))
    result = run_cli("run")
    assert selected_ids(kb) == ["v-chat"]
    assert "1 of 1" in result.output


def test_run_without_a_catalog_keeps_the_previous_selection(kb):
    kb.selection.write_text("previous\n", "utf-8")
    assert run_cli("run").exit_code == 1
    assert kb.selection.read_text("utf-8") == "previous\n"


def test_run_without_terms_keeps_the_previous_selection(kb):
    stock_catalog(kb)
    (kb.registry / "relevance.yaml").unlink()
    kb.selection.write_text("previous\n", "utf-8")
    assert run_cli("run").exit_code == 1
    assert kb.selection.read_text("utf-8") == "previous\n"


def test_run_rejects_an_unknown_show_without_writing(kb):
    stock_catalog(kb)
    result = run_cli("run", "--show", "volts", "--show", "gone")
    assert result.exit_code == 1
    assert "gone" in result.output
    assert not kb.selection.exists()


def test_a_run_killed_while_writing_keeps_the_previous_selection(kb, monkeypatch):
    stock_catalog(kb)
    kb.selection.write_text("previous\n", "utf-8")

    def killed(*_args):
        raise KeyboardInterrupt

    monkeypatch.setattr("kb.io.os.replace", killed)
    assert run_cli("run").exit_code != 0
    assert kb.selection.read_text("utf-8") == "previous\n"
    assert [path.name for path in kb.catalog.iterdir() if path.is_file()] == ["selection.jsonl"]


def test_rerunning_over_the_same_catalog_writes_the_same_file(kb):
    stock_catalog(kb)
    run_cli("run")
    first = kb.selection.read_bytes()
    run_cli("run")
    assert kb.selection.read_bytes() == first


def timed_run():
    started = time.perf_counter()
    result = run_cli("run")
    return result, time.perf_counter() - started


def test_a_title_of_angle_brackets_does_not_stall_the_run(kb):
    # feeds caps no title, so a feed can store this. Reading it as HTML takes about 19 seconds.
    hostile = make_episode("v-hostile", "volts", "<" * 150_000)
    write_catalog(kb, "volts", make_episode("v-chat", "volts"), hostile)
    result, seconds = timed_run()
    assert result.exit_code == 0
    assert seconds < 5


def test_two_very_long_titles_do_not_stall_cross_post_matching(kb):
    # token_set_ratio is quadratic as well: about 17 seconds on a pair this long.
    words = range(75_000)
    write_catalog(kb, "volts", make_episode("v-long", "volts", " ".join(f"v{n}" for n in words)))
    write_catalog(
        kb, "gridtalk", make_episode("g-long", "gridtalk", " ".join(f"g{n}" for n in words))
    )
    result, seconds = timed_run()
    assert result.exit_code == 0
    assert seconds < 5


def test_many_descriptions_of_angle_brackets_do_not_stall_the_run(kb):
    # feeds caps the length of a description, but not how many episodes can carry one.
    hostile = (make_episode(f"v{n}", "volts", description="<" * 20_000) for n in range(100))
    write_catalog(kb, "volts", *hostile)
    result, seconds = timed_run()
    assert result.exit_code == 0
    assert seconds < 5


@pytest.mark.parametrize("field", ["title", "description"])
def test_a_reference_too_long_for_int_does_not_abort_the_run(kb, field):
    hostile = make_episode("v-hostile", "volts", **{field: f"&#{'9' * 5000}; PJM"})
    write_catalog(kb, "volts", make_episode("v-chat", "volts"), hostile)
    assert run_cli("run").exit_code == 0
    assert sorted(selected_ids(kb)) == ["v-chat", "v-hostile"]


def test_show_prints_one_line_per_item_top_first_then_a_summary(kb):
    stock_catalog(kb)
    run_cli("run")
    result = run_cli("show")
    assert result.exit_code == 0
    lines = result.output.splitlines()
    assert len(lines) == 4
    assert "PJM prices" in lines[0]
    assert "v-chat" in lines[1]
    assert "g-chat" in lines[2]
    assert "3 of 3" in lines[3]


def test_show_limit_truncates_the_list(kb):
    stock_catalog(kb)
    run_cli("run")
    lines = run_cli("show", "--limit", "1").output.splitlines()
    assert len(lines) == 2
    assert "PJM prices" in lines[0]
    assert "1 of 3" in lines[1]


def test_show_limit_defaults_to_thirty(kb):
    write_catalog(kb, "volts", *(make_episode(f"v{index}", "volts") for index in range(31)))
    run_cli("run")
    assert len(run_cli("show").output.splitlines()) == 31


def test_show_keeps_a_multiline_title_on_one_line(kb):
    write_catalog(kb, "volts", make_episode("v-lines", "volts", "First line\nsecond line"))
    run_cli("run")
    lines = run_cli("show").output.splitlines()
    assert len(lines) == 2
    assert "First line second line" in lines[0]


def test_show_prints_markup_in_a_title_verbatim(kb):
    write_catalog(kb, "volts", make_episode("v-markup", "volts", "[red]Grid[/red] news"))
    run_cli("run")
    assert "[red]Grid[/red] news" in run_cli("show").output


def test_show_gives_a_feed_no_control_over_the_terminal(kb):
    title = "<title>Grid&#27;]0;owned by feed&#7;&#27;[2J&#27;[H&#27;[8m news</title>"
    episode = stored_by_feeds(title)
    assert "\x1b" in episode.title
    write_catalog(kb, "volts", episode)
    run_cli("run")
    # color=True stops click removing escape sequences, so this is what a terminal would receive.
    output = run_cli("show", color=True).output
    assert "news" in output
    assert all(char.isprintable() or char == "\n" for char in output)


@pytest.mark.parametrize("control", ["\x00", "\x07", "\x1b", "\x7f", "\x9b", "\x9d", "‮", "⁦"])
def test_show_replaces_each_kind_of_control_character(kb, control):
    write_catalog(kb, "volts", make_episode("v-chat", "volts", f"Grid{control}[2J news"))
    run_cli("run")
    assert "Grid [2J news" in run_cli("show", color=True).output


def test_show_cuts_a_very_long_title_short(kb):
    write_catalog(kb, "volts", make_episode("v-long", "volts", "word " * 30_000))
    run_cli("run")
    lines = run_cli("show").output.splitlines()
    assert len(lines) == 2
    assert len(lines[0]) < 200
    assert lines[0].endswith("...")


def test_show_prints_a_title_of_ordinary_length_whole(kb):
    title = "A long but ordinary title " * 4 + "that ends here"
    assert len(title) == 118
    write_catalog(kb, "volts", make_episode("v-chat", "volts", title))
    run_cli("run")
    assert title in run_cli("show").output


def test_show_without_a_selection_fails(kb):
    assert run_cli("show").exit_code == 1


REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def registry_terms():
    return load_terms(Paths(REPO_ROOT))


def test_the_registry_holds_at_least_150_terms(registry_terms):
    assert len(registry_terms.terms) >= 150


def test_every_registry_term_belongs_to_a_pillar_and_every_pillar_has_terms(registry_terms):
    architecture = (REPO_ROOT / "docs" / "architecture.md").read_text("utf-8")
    pillars = set(re.findall(r"^\| `([a-z-]+)` \|", architecture, re.MULTILINE))
    assert len(pillars) == 20
    assert {term.pillar for term in registry_terms.terms} == pillars


def test_every_registry_weight_is_positive(registry_terms):
    assert all(term.weight > 0 for term in registry_terms.terms)


def test_no_spelling_is_registered_twice(registry_terms):
    # Two entries for one spelling would score a single mention twice.
    spellings = Counter(
        form.casefold() for term in registry_terms.terms for form in (term.term, *term.aliases)
    )
    assert [form for form, count in spellings.items() if count > 1] == []


@pytest.mark.parametrize(
    "text",
    [
        "PJM",
        "ERCOT",
        "capacity market",
        "interconnection queue",
        "FERC",
        "LMP",
        "Henry Hub",
        "tolling",
        "tax equity",
        "data center",
        "202(c)",
    ],
)
def test_the_registry_knows_the_named_examples(registry_terms, text):
    assert keyword_total(registry_terms, title=f"On {text} today") >= 3


@pytest.mark.parametrize(
    ("pillar", "title"),
    [
        ("grid-fundamentals", "How economic dispatch and the merit order work"),
        ("wholesale-design", "Scarcity pricing and ancillary services"),
        ("capacity-adequacy", "Why resource adequacy is getting harder"),
        ("regional-markets", "Can CAISO and EDAM stitch the West together?"),
        ("transmission-interconnection", "Reconductoring and Order 1920"),
        ("regulation-institutions", "Inside a Pennsylvania rate case"),
        ("utilities-finance", "How rate base drives the regulated utility model"),
        ("generation", "The gas turbine backlog"),
        ("storage-flexibility", "How virtual power plants earn money"),
        ("demand-load-growth", "The large load tariff fight"),
        ("natural-gas", "Waha prices go negative again"),
        ("oil-refined-products", "OPEC, Cushing and the crack spread"),
        ("coal-nuclear-fuel", "HALEU and the enrichment bottleneck"),
        ("environmental-markets", "RINs, RECs and hourly matching"),
        ("federal-policy-tax", "What the FEOC rules mean for 45X"),
        ("trading-risk", "Trading spark spreads and FTRs"),
        ("project-finance-development", "Structuring a PPA with tax equity"),
        ("retail-affordability", "Net metering and the rising electric bill"),
        ("reliability-resilience", "What NERC learned from Winter Storm Elliott"),
        ("data-analytics", "Reading the EIA data with gridstatus"),
    ],
)
def test_an_on_topic_title_from_each_pillar_clears_the_show_filter(registry_terms, pillar, title):
    assert keyword_total(registry_terms, title=title) >= 3


@pytest.mark.parametrize(
    "title",
    [
        "Should you max out your Roth IRA?",
        "Return to office and the RTO debate",
        "How covid transmission works",
        "The Fed's next rate hike",
        "Olive oil fraud in Italy",
        "The Apple Watch patent fight at the ITC",
        "Off the grid in Montana",
        "The best power forwards in the NBA",
        "Watching the solar eclipse",
        "Housing affordability in Austin",
        "Tariffs, soybeans and the trade war",
        "Nuclear deterrence after the Cold War",
        "Miso soup at home",
        "Ira Glass on storytelling",
        "Why your phone battery dies so fast",
        "Hedging your bets on the election",
        "Talent wars in Silicon Valley",
        "Time to power up your morning routine",
        "Retail competition from Amazon",
        "The egg price spike",
        "A media blackout in Moscow",
        "Virtual trading apps for teenagers",
        "Demand growth in China's auto market",
        "The forward curve for interest rates",
        "Section 232 tariffs on steel",
        "Local opposition to a new stadium",
        "The market monitor on Wall Street",
        "Why the cost of service keeps rising at restaurants",
    ],
)
def test_an_off_topic_title_stays_below_the_show_filter(registry_terms, title):
    assert keyword_total(registry_terms, title=title) < 3


# Each of these came from a real feed, and each is about a subject the registry scores.
SPONSOR_COPY = [
    "Catalyst is brought to you by EnergyHub. EnergyHub helps utilities build next-generation "
    "virtual power plants that unlock reliable flexibility at every level of the grid.",
    "Catalyst is supported by Scale Microgrids, the distributed energy company dedicated to "
    "transforming the way modern energy infrastructure is designed.",
    "The Carbon Copy is supported by Scale Microgrids, the distributed energy company.",
    "This episode of Catalyst is brought to you by Sungrow, for utility-scale solar inverters.",
    "This podcast\xa0is brought to you by\xa0CPower\xa0Energy Management, a demand response firm.",
    "﻿This episode is brought to you by Public, for battery storage investors.",
    "The Uptime Wind Energy Podcast is brought to you by Weather Guard Lightning Tech.",
    "The Solar Podcast is brought to you by Continental Energy Solutions.",
    "Today's episode is sponsored by GridBeyond, which manages battery storage for grid operators.",
    "This week’s episode is sponsored by Nextracker, for solar power plants.",
    "This Monetary Matters episode is brought to you by a uranium ETF.",
    "This podcast is powered by Axpo, an international leader in renewable energy.",
    "This series is made possible thanks to the support of a nuclear energy grant.",
    "This event was made possible thanks to the support of our strategic sponsors in natural gas.",
    "Political Climate is presented by ClearPath, working to advance American energy policy.",
    "Open Circuit is supported by Kraken, the only proven operating system for utilities.",
    "Cleaning Up is proud to be supported by its Leadership Circle, from solar to offshore wind.",
    "Sea Change is made possible with major support from the Gulf Research Program on LNG.",
    '"Arsenal of Clean Energy" is made possible by Third Way, for clean energy jobs.',
    "Support for Catalyst comes from Climate Positive, a podcast on clean energy investing.",
    "Support for this podcast and all of Clear Commodity Network comes from a uranium miner.",
    "Thanks to our sponsor, Mission Solar Energy. Find out more about solar cells and modules.",
    "A big thanks to our 3 Minerals & Royalties Podcast Sponsors: Permian operators and more.",
    "Learn more about our sponsor for this episode NTEC, a coal mining company.",
    "Our Platinum Presenting Sponsor for SunCast is CPS America, for solar power!",
    "Episode Sponsor: U92 Energy Corp, a uranium explorer.",
    "Sponsored by Aurora Energy Research, for analysis of global electricity markets.",
    "This is a partner episode, brought to you by Powin. Powin is pushing energy storage forward.",
    "This is partner content, brought to you by FlexGen, which integrates battery energy storage.",
    "This is a partner podcast episode, brought to you by DNV, on utility electrification.",
    "This episode was produced in partnership with LG Energy Solution, the energy storage firm.",
    "Register here for Transition-AI in Boston. Use promo code LATITUDEPODS10 on your data center "
    "ticket.",
    "Get your ticket to Latitude Media’s Flex Summit in Austin on load flexibility.",
    "Sign up for Latitude Media’s Frontier Forum, on the market for clean energy tax credits.",
    "Subscribe to Latitude Media’s newsletter for weekly updates on clean energy.",
    "Learn more about how GridX delivers time-of-use rates, helping utilities harness flexibility.",
]


@pytest.mark.parametrize("copy", SPONSOR_COPY)
def test_sponsor_copy_scores_nothing(registry_terms, copy):
    assert keyword_score(RelevanceTerms(terms=registry_terms.terms), description=copy) > 0
    assert keyword_score(registry_terms, description=copy) == 0


@pytest.mark.parametrize(
    "prose",
    [
        "Sour crude prices are supported by a myriad of factors, from OPEC to refinery runs.",
        "A renewable energy project supported by local officials and the Biden administration.",
        "Stock valuations were also supported by the Inflation Reduction Act.",
        "The Xe-100 is powered by proprietary TRISO-X fuel for a small modular reactor.",
        "The company runs on PPAs. Powered by wind, this transmission line will carry more energy.",
        "This is the fifth project funded through a wind power program.",
        "Why is all life powered by proton gradients? And why is a battery not?",
        "He leads Cipher. Cipher is supported by Breakthrough Energy, and covers nuclear power.",
        "On the bill today. Sponsored by the senator, it would impose a carbon tax.",
        "We spoke with the co-sponsor of the bill on the Inflation Reduction Act.",
        "Project sponsors want a final investment decision on the LNG terminal.",
        "The opportunities presented by the energy transition, and the risks presented by PJM.",
        "Supported by 13 offices across nine countries, it owns a stake in Vistra.",
        "Global support for medium sour grades has come from OPEC supply cuts.",
        "Today's show is brought to you live from the University of Oklahoma, on natural gas.",
        "In this episode, produced in partnership with GridX, we discuss demand flexibility.",
        "In this episode, Shayle talks to a partner at Energy Impact Partners about nuclear power.",
        "Built in partnership with Georgia Power, the campus needs a gas turbine.",
        "Why PPAs matter: sign up here for more. DataOne was fined for running gas turbines.",
        "How to code a battery dispatch model that bids in ERCOT.",
        "Learn more about how a cooperative utility pioneered energy storage.",
        "Learn more about how NREL is celebrating the incredible strides made over the past "
        "year in renewable energy research and innovation!",
        "Studies show the rally in natural gas was supported by exports.",
        "Its Series B in geothermal was funded by a utility.",
        # One sentence ends and the next begins, so "podcast ... sponsored by" is not one phrase.
        "They join us in the podcast studio to discuss LNG. Their firm is sponsored by a fund.",
    ],
)
def test_ordinary_prose_about_support_and_sponsors_still_scores(registry_terms, prose):
    assert keyword_score(registry_terms, description=prose) > 0


@pytest.mark.parametrize("ending", [". ", "! ", '? ” ', '." '])
def test_sponsor_subject_cannot_cross_a_sentence_boundary(registry_terms, ending):
    description = (
        f"The podcast covers LNG{ending}Their firm is sponsored by a fund. "
        "This episode is sponsored by Foo, which sells HVDC cable."
    )
    hits = desc_hits(registry_terms, description)
    assert "LNG" in hits
    assert "HVDC" not in hits


@pytest.mark.parametrize("name", ["Factor This", "Factor This!"])
def test_punctuation_in_the_registered_show_name_does_not_hide_a_sponsor(registry_terms, name):
    show = Show(id="factor-this", name=name, tier="extended")
    terms = make_terms(("PJM", 2.0), ("microgrid", 1.5))
    terms.sponsor_patterns = registry_terms.sponsor_patterns
    episode = make_episode(
        show_id=show.id,
        description="We cover the PJM capacity auction. " * 6
        + "\nThis episode of Factor This! is sponsored by Heila Technologies, a Kohler Company."
        + "\nHeila is changing the way complex microgrids are managed and operated.",
    )
    result = score_episode(episode, show, terms, TODAY)
    assert "desc:PJM" in result.reasons
    assert "desc:microgrid" not in result.reasons


NOTES = "We cover the PJM capacity auction."


def desc_hits(terms, description):
    reasons = scored(terms, description=description).reasons
    return {reason.removeprefix("desc:") for reason in reasons if reason.startswith("desc:")}


def test_sponsor_copy_goes_from_its_sentence_to_the_end_of_its_paragraph(registry_terms):
    hits = desc_hits(
        registry_terms,
        f"{NOTES} This episode is brought to you by Foo. Foo sells HVDC cable.\nThe ERCOT story.",
    )
    assert {"PJM", "ERCOT"} <= hits
    assert "HVDC" not in hits


LONG_NOTES = " ".join([NOTES] * 6)


@pytest.mark.parametrize(
    "line", ["This episode of Shift Key is sponsored by …", "This episode is sponsored by Foo."]
)
def test_a_short_sponsor_line_after_the_notes_takes_the_ad_beneath_it(registry_terms, line):
    description = f"{LONG_NOTES}\n\n{line}\n\nFoo sells HVDC cable.\n\nThe ERCOT story."
    hits = desc_hits(registry_terms, description)
    assert {"PJM", "ERCOT"} <= hits
    assert "HVDC" not in hits


def test_a_short_sponsor_line_above_the_notes_leaves_them_alone(registry_terms):
    hits = desc_hits(
        registry_terms, f"This is a partner episode, brought to you by Bloom Energy.\n\n{NOTES}"
    )
    assert "PJM" in hits


def test_a_short_sponsor_line_under_a_hook_leaves_the_notes_beneath_it(registry_terms):
    # The second paragraph is the summary of the episode, not the rest of the ad.
    description = f"A new episode.\n\nThis episode is sponsored by Foo.\n\n{LONG_NOTES}"
    assert "PJM" in desc_hits(registry_terms, description)


def test_ads_that_open_a_description_do_not_take_the_notes_after_them(registry_terms):
    first_ad = "This episode is brought to you by Foo, a very fine firm indeed. " * 5
    description = f"{first_ad}\n\nThis episode is sponsored by Bar.\n\n{NOTES}"
    assert "PJM" in desc_hits(registry_terms, description)


LONG_AD = "This episode is brought to you by Foo, which sells " + "very good HVDC cable " * 10


def test_a_long_sponsor_paragraph_leaves_the_paragraph_after_it(registry_terms):
    hits = desc_hits(registry_terms, f"{LONG_NOTES}\n\n{LONG_AD}\n\nThe ERCOT story.")
    assert "ERCOT" in hits
    assert "HVDC" not in hits


def test_a_heading_over_a_sponsor_paragraph_takes_no_more_than_that_paragraph(registry_terms):
    description = f"{LONG_NOTES}\n\nThanks to our sponsors:\n\n{LONG_AD}\n\nThe ERCOT story."
    hits = desc_hits(registry_terms, description)
    assert {"PJM", "ERCOT"} <= hits
    assert "HVDC" not in hits


def test_sponsor_words_in_a_title_are_kept(registry_terms):
    assert keyword_score(registry_terms, title="Brought to you by PJM") > 0


def test_no_sponsor_patterns_keep_every_paragraph():
    assert keyword_score(make_terms(("PJM", 1.0)), description="Brought to you by PJM") == 1.0


def test_a_filtered_show_does_not_clear_its_filter_on_sponsor_copy(registry_terms):
    episode = make_episode(
        title="The hidden history of California oil wells",
        description="Catalyst is brought to you by EnergyHub, for virtual power plants, "
        "demand response and distributed energy.",
    )
    shows = [make_show(relevance_filter=True)]
    assert select([episode], shows, registry_terms) == []


@pytest.mark.parametrize(
    "hostile",
    [
        "the episode " * 1_800,
        "episode " * 2_500,
        "This Is A Show " * 1_300,
        "our " * 5_000,
        "A " * 10_000,
        "support for " * 1_600,
        "sentence. " * 2_000 + "brought to you by Foo",
        "(" * 20_000,
    ],
)
def test_many_hostile_descriptions_do_not_stall_the_sponsor_patterns(registry_terms, hostile):
    # feeds caps the length of a description, but not how many episodes can carry one.
    patterns_alone = RelevanceTerms(sponsor_patterns=registry_terms.sponsor_patterns)
    started = time.perf_counter()
    for _ in range(50):
        keyword_score(patterns_alone, description=hostile)
    assert time.perf_counter() - started < 5
