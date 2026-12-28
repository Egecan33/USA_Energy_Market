"""CAISO's published settlement examples, reproduced from the dated rule table.

FRP = Flexible Ramping Product: Draft Technical Appendix (2015-06-10), Table 11, PDF pp. 23-24.
PDR = PDR Settlement Examples, trade date 2009-05-01, PDF pp. 1-2. Both were opened on
2026-12-28; URLs are in src/usgrid/rules/caiso.yaml. FRP prints payments as positive and the
charge code guides as negative, so its dollars are compared with the sign changed.
"""

from datetime import date, timedelta

import pytest

from usgrid import rules
from usgrid import settlement_caiso as c

DAY = date(2026, 12, 1)
DAY_AHEAD = "caiso.energy.day-ahead"
FMM = "caiso.energy.fmm-instructed"
RTD = "caiso.energy.rtd-instructed"
UIE_GENERATION = "caiso.energy.uninstructed-generation"
UIE_LOAD = "caiso.energy.uninstructed-load"

# both sides of 2026-05-01, when the guides changed version
DAYS = [date(2026, 4, 30), date(2026, 5, 1)]


def test_every_version_is_cited_and_verified():
    table = {k: v for k, v in rules.load_rules().items() if k.startswith("caiso.")}
    assert set(table) == {DAY_AHEAD, FMM, RTD, UIE_GENERATION, UIE_LOAD}
    for versions in table.values():
        for v in versions:
            assert v.market == "caiso" and v.status == "verified"
            assert v.source.section and v.source.pages and v.source.revision
            assert v.source.url.startswith("https://bpmcm.caiso.com/BPM%20Document%20Library/")
            assert v.source.opened >= v.source.revision_date


@pytest.mark.parametrize("rule_id", [DAY_AHEAD, FMM, RTD])
def test_versions_switch_on_2026_05_01(rule_id):
    old, new = (rules.rule(rule_id, on=day) for day in DAYS)
    assert old.source.revision.startswith("5.")
    assert new.source.revision.startswith("6.")


@pytest.mark.parametrize(
    ("rule_id", "first_day"),
    [
        (DAY_AHEAD, date(2021, 5, 1)),
        (FMM, date(2021, 11, 1)),
        (RTD, date(2021, 11, 1)),
        (UIE_GENERATION, date(2023, 7, 1)),
        (UIE_LOAD, date(2023, 7, 1)),
    ],
)
def test_days_before_the_opened_guides_are_refused(rule_id, first_day):
    assert rules.rule(rule_id, on=first_day).effective_from == first_day
    with pytest.raises(rules.NoRuleInForce):
        rules.rule(rule_id, on=first_day - timedelta(days=1))


def test_functions_refuse_days_without_a_rule():
    with pytest.raises(rules.NoRuleInForce):
        c.caiso_day_ahead_energy(1, 1, on=date(2021, 4, 30))
    with pytest.raises(rules.NoRuleInForce):
        c.caiso_load_imbalance(1, 1, 1, on=date(2023, 6, 30))
    with pytest.raises(rules.NoRuleInForce):  # instructed energy is covered, uninstructed is not
        c.caiso_generator_imbalance(
            on=date(2023, 6, 30), fmm_mw=1, rtd_mw=1, meter_mw=1, fmm_price=1, rtd_price=1
        )


@pytest.mark.parametrize("on", DAYS)
def test_day_ahead_supply(on):
    """PDR pp. 1-2, CC 6011: 3 MW cleared at $80."""
    assert c.caiso_day_ahead_energy(3, 80, on=on) == -240


def test_day_ahead_demand_is_charged():
    """CC 6011 section 3.6.2 with a negative schedule. PDR p. 1 prints -$9,600 for this row."""
    assert c.caiso_day_ahead_energy(-120, 80, on=DAY) == 9600


@pytest.mark.parametrize("on", DAYS)
@pytest.mark.parametrize(
    ("rtd_mw", "meter_mw", "rtd_price", "energy", "paid", "total"),
    [
        (302, 420, 25, (33.5, -8.33, 9.83), (1005, -208.33, 245.83), 1043),
        (415, 420, 36, (33.5, 1.08, 0.42), (1005, 39.00, 15.00), 1059),
        (402, 430, 25, (33.5, 0.00, 2.33), (1005, 0.00, 58.33), 1063),
    ],
    ids=["7:00", "7:05", "7:10"],
)
def test_generator_imbalance(on, rtd_mw, meter_mw, rtd_price, energy, paid, total):
    """FRP Table 11: no day-ahead schedule, 402 MW at $30 in the fifteen-minute market.

    At 7:10 the table's meter price row prints $36, but its UIE row and dollars use $25.
    """
    s = c.caiso_generator_imbalance(
        on=on, fmm_mw=402, rtd_mw=rtd_mw, meter_mw=meter_mw, fmm_price=30, rtd_price=rtd_price
    )
    assert (s.fmm_mwh, s.rtd_mwh, s.uninstructed_mwh) == pytest.approx(energy, abs=0.005)
    assert (-s.fmm, -s.rtd, -s.uninstructed) == pytest.approx(paid, abs=0.005)
    assert -s.total == pytest.approx(total, abs=0.5)


def test_generator_imbalance_with_a_day_ahead_schedule_and_regulation():
    """Pre-calculation rules 2.0 to 2.3. Our own numbers: no published example has both."""
    s = c.caiso_generator_imbalance(
        on=DAY,
        day_ahead_mw=120,
        fmm_mw=132,
        rtd_mw=108,
        meter_mw=120,
        fmm_price=10,
        rtd_price=20,
        regulation_mwh=0.25,
    )
    assert (s.fmm_mwh, s.rtd_mwh, s.uninstructed_mwh) == pytest.approx((1, -2, 0.75))
    assert (s.fmm, s.rtd, s.uninstructed) == pytest.approx((-10, 40, -15))
    assert s.total == pytest.approx(15)


@pytest.mark.parametrize(
    ("schedule", "metered", "amount"),
    [(120, 102.75, -862.50), (100, 151.15, 2557.50)],
    ids=["below schedule", "above schedule"],
)
def test_load_imbalance(schedule, metered, amount):
    """PDR p. 1, scenarios 1 and 2, CC 6475 at $50. The meter includes the PDR load adjustment."""
    assert c.caiso_load_imbalance(schedule, metered, 50, on=DAY) == pytest.approx(amount)
