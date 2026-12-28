"""NYISO's published settlement examples, reproduced from the dated rule table.

Page numbers are PDF pages of the Energy Marketplace slides of NYISO's market orientation
course (October 2026), opened on 2026-12-28. The URL is in src/usgrid/rules/nyiso.yaml.
"""

from datetime import date

import pytest

from usgrid import rules
from usgrid import settlement_nyiso as n

DAY = date(2026, 10, 20)
ENERGY = "nyiso.energy.two-settlement"
BASIS = "nyiso.energy.generator-settlement-basis"


def settle_hour(q_da, p_da, q_rt, p_rt, on=DAY):
    """One hour of twelve equal five-minute intervals at one real-time price."""
    return n.nyiso_two_settlement(q_da, p_da, [q_rt] * 12, [p_rt] * 12, on=on)


def test_table_is_cited_and_says_what_is_verified():
    table = {k: v for k, v in rules.load_rules().items() if k.startswith("nyiso.")}
    assert {k: v[0].status for k, v in table.items()} == {ENERGY: "verified", BASIS: "unverified"}
    for (version,) in table.values():
        assert version.market == "nyiso"
        assert version.source.section and version.source.pages
        assert version.source.revision == "8.0"
        assert version.source.url.startswith("https://www.nyiso.com/documents/")
        assert version.source.opened >= version.source.revision_date


def test_days_before_the_opened_manual_are_refused():
    before = date(2026, 6, 30)
    assert settle_hour(1, 10, 1, 10, on=date(2026, 7, 1)).total == 10
    with pytest.raises(rules.NoRuleInForce, match="2026-06-30"):
        settle_hour(1, 10, 1, 10, on=before)
    with pytest.raises(rules.NoRuleInForce):
        n.nyiso_generator_settlement_basis(1, 1, 1, on=before)


@pytest.mark.parametrize(
    ("q_da", "q_rt", "day_ahead", "real_time", "total"),
    [
        (75, 85, 750, 200, 950),  # scenario 1, sells 10 MW more
        (75, 65, 750, -200, 550),  # scenario 2, buys 10 MW back
        (0, 75, 0, 1500, 1500),  # scenario 3, no day-ahead schedule
    ],
)
def test_power_supplier(q_da, q_rt, day_ahead, real_time, total):
    """Slides 7-10: $10 day-ahead and $20 real-time."""
    hour = settle_hour(q_da, 10, q_rt, 20)
    assert (hour.day_ahead, hour.balancing, hour.total) == pytest.approx(
        (day_ahead, real_time, total)
    )


@pytest.mark.parametrize(
    ("q_da", "q_rt", "day_ahead", "real_time", "total"),
    [
        (-45, -50, -1350, -250, -1600),  # scenario 1, uses 5 MW more
        (-45, -40, -1350, 250, -1100),  # scenario 2, uses 5 MW less
        (0, -45, 0, -2250, -2250),  # scenario 3, no day-ahead purchase
    ],
)
def test_load_serving_entity(q_da, q_rt, day_ahead, real_time, total):
    """Slides 11-14: $30 day-ahead and $50 real-time, load as negative MWh."""
    hour = settle_hour(q_da, 30, q_rt, 50)
    assert (hour.day_ahead, hour.balancing, hour.total) == pytest.approx(
        (day_ahead, real_time, total)
    )


def test_unequal_intervals_are_weighted_by_their_length():
    """Appendix B.2 weights each interval by s / 3600. No published example has uneven ones."""
    hour = n.nyiso_two_settlement(0, 0, [60, 0], [10, 99], on=DAY, seconds=[600, 3000])
    assert hour.balancing == pytest.approx(100)


def test_intervals_must_match_and_fill_the_hour():
    with pytest.raises(ValueError, match="3300 of 3600 seconds"):
        n.nyiso_two_settlement(0, 0, [1] * 11, [1] * 11, on=DAY)
    with pytest.raises(ValueError, match="one price"):
        n.nyiso_two_settlement(0, 0, [1] * 12, [1] * 11, on=DAY)


@pytest.mark.parametrize(
    ("actual", "base_point", "paid"),
    [
        (100, 100, 100),
        (102, 100, 102),  # inside the allowance of 3% x 200 = 6 MW
        (110, 100, 106),  # above it
        (90, 100, 90),  # under-generation is settled as metered
        (5, 0, 0),  # not scheduled to run
    ],
)
def test_generator_basis_follows_the_manual_text(actual, base_point, paid):
    """Appendix B.2, PDF pp. 153-154. Our own numbers: no published example was found."""
    assert n.nyiso_generator_settlement_basis(actual, base_point, 200, on=DAY) == paid


def test_generator_basis_refuses_a_unit_scheduled_to_withdraw():
    with pytest.raises(ValueError, match="withdraw"):
        n.nyiso_generator_settlement_basis(-5, -10, 200, on=DAY)
