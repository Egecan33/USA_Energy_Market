"""The dated rule tables, and the published PJM examples each verified rule reproduces.

Page numbers are PDF page numbers. Every URL was opened on 2026-12-28 and is in
src/usgrid/rules/pjm.yaml with the rule it supports.
"""

import copy
from datetime import date, datetime, timedelta
from importlib import resources

import pytest
import yaml

from usgrid import rules
from usgrid import settlement as s
from usgrid.settlement import SegmentInterval as Interval

ENERGY = "pjm.energy.two-settlement"
BOR = "pjm.uplift.balancing-operating-reserve-credit"
DA_OR = "pjm.uplift.day-ahead-operating-reserve-credit"
BOR_CHARGE = "pjm.uplift.balancing-operating-reserve-charge"
DA_CHARGE = "pjm.uplift.day-ahead-operating-reserve-charge"
WI_DEV = "pjm.uplift.withdrawal-injection-deviation"
GEN_DEV = "pjm.uplift.generator-deviation"


def _pjm_rules():
    """PJM's part of the table. Other markets have their own rules and tests."""
    return {k: vs for k, vs in rules.load_rules().items() if k.startswith("pjm.")}


# ------------------------------------------------------------------ the table


def test_table_loads_with_a_citation_for_every_version():
    table = _pjm_rules()
    assert set(table) == {ENERGY, BOR, DA_OR, BOR_CHARGE, DA_CHARGE, WI_DEV, GEN_DEV}
    for versions in table.values():
        for v in versions:
            assert v.market == "pjm"
            assert v.name and v.formula and v.units and v.sign
            assert v.source.section and v.source.pages and v.source.revision
            assert v.source.url.startswith("https://www.pjm.com/")
            assert v.source.opened >= v.source.revision_date


def test_statuses_say_what_is_verified():
    status = {k: {v.status for v in vs} for k, vs in _pjm_rules().items()}
    assert status == {
        ENERGY: {"verified"},
        BOR: {"verified"},
        DA_OR: {"unverified"},
        BOR_CHARGE: {"verified"},
        DA_CHARGE: {"unverified"},
        WI_DEV: {"unverified"},
        GEN_DEV: {"unverified"},
    }


@pytest.mark.parametrize(
    ("rule_id", "last_day"),
    [
        (ENERGY, date(2018, 3, 31)),  # five-minute settlement, Manual 28 Rev 78 and 79
        (BOR, date(2018, 3, 31)),
        (BOR, date(2022, 9, 30)),  # reserve price formation, Rev 88
        (BOR, date(2026, 11, 30)),  # Rev 105
        (DA_OR, date(2021, 8, 31)),  # fast-start offset, Rev 85
        (DA_CHARGE, date(2020, 10, 31)),  # up-to congestion transactions pay uplift, EL14-37
        (WI_DEV, date(2018, 3, 31)),
        (WI_DEV, date(2018, 10, 31)),  # internal bilaterals out, ER18-86-002
        (WI_DEV, date(2020, 10, 31)),
        (GEN_DEV, date(2018, 3, 31)),
    ],
)
def test_versions_switch_overnight_on_the_break_date(rule_id, last_day):
    before = rules.rule(rule_id, on=last_day)
    after = rules.rule(rule_id, on=last_day + timedelta(days=1))
    assert before.effective_to == last_day
    assert after.effective_from == last_day + timedelta(days=1)


def test_a_date_without_a_version_is_refused():
    with pytest.raises(rules.NoRuleInForce, match="2000-05-31"):
        rules.rule(ENERGY, on=date(2000, 5, 31))
    with pytest.raises(rules.NoRuleInForce):
        rules.rule(BOR, on=date(2015, 7, 21))
    with pytest.raises(rules.NoRuleInForce):
        s.pjm_two_settlement(100, 50, [100], [50], on=date(1999, 1, 1))


def test_unknown_ids_and_datetimes_are_refused():
    with pytest.raises(KeyError, match="Unknown rule"):
        rules.rule("pjm.nothing", on=date(2026, 1, 1))
    with pytest.raises(TypeError, match="operating day"):
        rules.rule(ENERGY, on=datetime(2026, 1, 1, 5))


def _broken(change):
    text = resources.files("usgrid").joinpath("rules", "pjm.yaml").read_text(encoding="utf-8")
    raw = copy.deepcopy(yaml.safe_load(text))
    change({r["id"]: r["versions"] for r in raw["rules"]})
    return raw


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda r: r[ENERGY][0].update(effective_to=date(2018, 3, 30)), "gap or overlap"),
        (lambda r: r[ENERGY][0].update(effective_to=None), "gap or overlap"),
        (lambda r: r[ENERGY][0].update(examples=[]), "needs a published example"),
        (lambda r: r[DA_OR][0].pop("status_note"), "needs a status_note"),
        (lambda r: r[BOR][3]["examples"][0].pop("carried_over"), "carried_over"),
        (lambda r: r[BOR][0]["source"].pop("url"), "missing or unknown field"),
        (lambda r: r[BOR][0].update(status="probably"), "unknown status"),
    ],
)
def test_a_table_that_breaks_the_contract_does_not_load(change, message):
    with pytest.raises(rules.RuleTableError, match=message):
        rules.parse_table(_broken(change))


# ------------------------------------------------------------------ two-settlement energy


def test_2006_increment_offer_examples():
    """PJM Market Monitor, Convergence Bidding Tutorial, 2006-06-13, PDF pp. 12-13.

    A 100 MW INC clears day-ahead at $35. Real time at $20: $3,500 credit, $2,000 charge, net
    $1,500 credit. Real time at $40: $4,000 charge, net $500 charge.
    """
    day = date(2006, 6, 13)
    inc = s.pjm_two_settlement(100, 35, [0], [20], on=day)
    assert (inc.day_ahead, inc.balancing, inc.total) == (3500, -2000, 1500)
    inc = s.pjm_two_settlement(100, 35, [0], [40], on=day)
    assert (inc.day_ahead, inc.balancing, inc.total) == (3500, -4000, -500)


def test_2006_decrement_bid_examples():
    """PJM Market Monitor, Convergence Bidding Tutorial, 2006-06-13, PDF pp. 15-16.

    A 100 MW DEC clears day-ahead at $15. Real time at $25: $1,500 charge, $2,500 credit, net
    $1,000 credit. Real time at $10: $1,000 credit, net $500 charge. A DEC is a withdrawal, so
    a positive result here is a charge.
    """
    day = date(2006, 6, 13)
    dec = s.pjm_two_settlement(100, 15, [0], [25], on=day)
    assert (dec.day_ahead, dec.balancing, dec.total) == (1500, -2500, -1000)
    dec = s.pjm_two_settlement(100, 15, [0], [10], on=day)
    assert (dec.day_ahead, dec.balancing, dec.total) == (1500, -1000, 500)


def test_2006_generator_with_decrement_bid_examples():
    """PJM Market Monitor, Convergence Bidding Tutorial, 2006-06-13, PDF pp. 17 and 20.

    Page 17: a 200 MW unit runs as scheduled with a 200 MW DEC at its bus. Day-ahead $30, real
    time $35: the day-ahead sides cancel and the net is a $7,000 credit.
    Page 20: a unit scheduled for 200 MW makes 100 MW, with a 100 MW DEC. Day-ahead $15, real
    time $20: net $1,500 credit, against $1,000 without the DEC.
    """
    day = date(2006, 6, 13)
    gen = s.pjm_two_settlement(200, 30, [200], [35], on=day)
    dec = s.pjm_two_settlement(200, 30, [0], [35], on=day)
    assert gen.day_ahead - dec.day_ahead == 0
    assert (gen.balancing, dec.balancing) == (0, -7000)
    assert gen.total - dec.total == 7000

    gen = s.pjm_two_settlement(200, 15, [100], [20], on=day)
    dec = s.pjm_two_settlement(100, 15, [0], [20], on=day)
    assert (gen.day_ahead, gen.balancing) == (3000, -2000)
    assert (dec.day_ahead, dec.balancing) == (1500, -2000)
    assert gen.total == 1000
    assert gen.total - dec.total == 1500


def test_2006_load_with_decrement_bid_example():
    """PJM Market Monitor, Convergence Bidding Tutorial, 2006-06-13, PDF p. 21.

    100 MW of demand and a 20 MW DEC clear day-ahead at $15; real-time demand is 110 MW at $20.
    Day-ahead $1,800 charge, balancing $200 credit, net $1,600 charge ($1,700 without the DEC).
    """
    day = date(2006, 6, 13)
    load = s.pjm_two_settlement(100, 15, [110], [20], on=day)
    dec = s.pjm_two_settlement(20, 15, [0], [20], on=day)
    assert (load.day_ahead, load.balancing, load.total) == (1500, 200, 1700)
    assert (dec.day_ahead, dec.balancing) == (300, -400)
    assert load.day_ahead + dec.day_ahead == 1800
    assert load.balancing + dec.balancing == -200
    assert load.total + dec.total == 1600


@pytest.mark.parametrize("day", [date(2018, 12, 20), date(2026, 12, 1)])
def test_2018_energy_examples_under_five_minute_settlement(day):
    """PJM, PJM Proposal: Reserve Market Enhancements, MRC 2018-12-20, PDF pp. 29-30, 34-35.

    Pages 29-30: 300 MWh day-ahead at $40, 325 MWh real time at $50: $12,000 and $1,250.
    Pages 34-35: 200 MWh day-ahead at $40, 350 MWh real time at $90: $8,000 and $13,500.
    Page 28 says the slides settle the whole hour for simplicity where PJM uses five-minute
    intervals, so the test holds MW and price flat over the twelve intervals.
    """
    first = s.pjm_two_settlement(300, 40, [325] * 12, [50] * 12, on=day)
    assert first.day_ahead == 12_000
    assert first.balancing == pytest.approx(1_250)
    second = s.pjm_two_settlement(200, 40, [350] * 12, [90] * 12, on=day)
    assert second.day_ahead == 8_000
    assert second.balancing == pytest.approx(13_500)


def test_interval_shape_matters_only_from_2018_04_01():
    """Our own numbers, not a published example: 60 MW extra in one interval at $240."""
    mw, price = [100] * 11 + [160], [20] * 11 + [240]
    hour = s.pjm_two_settlement(100, 20, mw, price, on=date(2018, 4, 1))
    assert hour.balancing == pytest.approx(60 * 240 / 12)
    with pytest.raises(ValueError, match="1 interval"):
        s.pjm_two_settlement(100, 20, mw, price, on=date(2018, 3, 31))
    with pytest.raises(ValueError, match="12 interval"):
        s.pjm_two_settlement(100, 20, [105], [38], on=date(2018, 4, 1))


# ------------------------------------------------------------------ balancing operating reserve


def _running(hours, rt_lmp, *, per_hour, da_lmp=None):
    """A 150 MW unit with a $75 offer, at its desired MW: the unit in PJM's segment examples."""
    return [
        Interval(
            rt_mw=150,
            desired_mw=150,
            rt_lmp=rt_lmp,
            offer=lambda mw: 75 * mw,
            da_mw=0 if da_lmp is None else 150,
            da_lmp=da_lmp or 0,
        )
    ] * (hours * per_hour)


def test_2015_segment_example_1_unit_extended_past_its_schedule():
    """PJM, Operating Reserves Education, GOFSTF 2015-07-22, PDF p. 7.

    Four scheduled hours at a $100 day-ahead LMP: value $60,000, offer $45,000, credit $0.
    Two more hours at a $50 real-time LMP: value $15,000, offer $22,500, credit $7,500.
    The slide gives no real-time LMP for segment 1. It cannot matter, as output equals schedule.
    """
    day = date(2015, 7, 22)
    first = s.pjm_balancing_operating_reserve_credit(
        _running(4, 50, per_hour=1, da_lmp=100), on=day
    )
    assert (first.cost, first.value, first.credit) == (45_000, 60_000, 0)
    second = s.pjm_balancing_operating_reserve_credit(_running(2, 50, per_hour=1), on=day)
    assert (second.cost, second.value, second.credit) == (22_500, 15_000, 7_500)


def test_2015_segment_example_2_unit_extended_through_midnight():
    """PJM, Operating Reserves Education, GOFSTF 2015-07-22, PDF p. 8.

    Sixteen scheduled hours at $100: value $240,000, offer $180,000, credit $0. Eight extended
    hours at $25 (4 h), $50 (3 h) and $110 (1 h): value $54,000, offer $90,000, credit $36,000.
    """
    day = date(2015, 7, 22)
    first = s.pjm_balancing_operating_reserve_credit(
        _running(16, 50, per_hour=1, da_lmp=100), on=day
    )
    assert (first.cost, first.value, first.credit) == (180_000, 240_000, 0)
    extended = [
        *_running(4, 25, per_hour=1),
        *_running(3, 50, per_hour=1),
        *_running(1, 110, per_hour=1),
    ]
    second = s.pjm_balancing_operating_reserve_credit(extended, on=day)
    assert (second.cost, second.value, second.credit) == (90_000, 54_000, 36_000)


def test_2015_segment_example_3_unit_extended_past_minimum_run_time():
    """PJM, Operating Reserves Education, GOFSTF 2015-07-22, PDF p. 9.

    Four minimum-run hours at $100 (2 h) and $25 (2 h): value $37,500, offer $45,000, credit
    $7,500. Four extended hours at $75 (2 h) and $100 (2 h): value $52,500, offer $45,000,
    credit $0. The second segment's profit does not reduce the first segment's credit.
    """
    day = date(2015, 7, 22)
    first = s.pjm_balancing_operating_reserve_credit(
        [*_running(2, 100, per_hour=1), *_running(2, 25, per_hour=1)], on=day
    )
    assert (first.cost, first.value, first.credit) == (45_000, 37_500, 7_500)
    second = s.pjm_balancing_operating_reserve_credit(
        [*_running(2, 75, per_hour=1), *_running(2, 100, per_hour=1)], on=day
    )
    assert (second.cost, second.value, second.credit) == (45_000, 52_500, 0)


@pytest.mark.parametrize(
    ("case", "desired", "actual", "da_mw", "rt_lmp", "cost", "value", "credit"),
    [
        ("1A", 10, 10, 0, 0, 50, 0, 50),
        ("1B", 10, 20, 0, 0, 50, 0, 50),
        ("1C", 10, 8, 0, 0, 40, 0, 40),
        ("2A", 15, 15, 15, 5, 75, 75, 0),
        ("2B", 10, 20, 15, 4, 50, 95, 0),
        ("2C", 20, 10, 15, 100, 50, 75, 0),
    ],
)
def test_2022_make_whole_examples(case, desired, actual, da_mw, rt_lmp, cost, value, credit):
    """PJM, Operating Reserve Make Whole Credit Education, MIC 2022-04-13, PDF pp. 23-35.

    One hour of a 10 to 20 MW unit with a $5/MWh offer and no start-up or no-load cost. Set 1
    has no day-ahead schedule; set 2 cleared 15 MW for $75, a $5 day-ahead LMP. The summary
    tables are on pages 27 and 35. On page 33 the worked lines of case 2C print $5 and $4 where
    the case's real-time LMP is $100; that term is multiplied by zero MW, so $75 still holds.
    """
    hour = [
        Interval(
            rt_mw=actual,
            desired_mw=desired,
            rt_lmp=rt_lmp,
            offer=lambda mw: 5 * mw,
            da_mw=da_mw,
            da_lmp=5,
        )
    ] * 12
    result = s.pjm_balancing_operating_reserve_credit(hour, on=date(2022, 4, 13))
    assert result.cost == pytest.approx(cost), case
    assert result.value == pytest.approx(value), case
    assert result.credit == pytest.approx(credit), case


@pytest.mark.parametrize("day", [date(2023, 10, 16), date(2026, 12, 1)])
def test_2023_segment_example(day):
    """PJM, Balancing Operating Reserve (BOR) Eligibility, MIC 2023-10-16, PDF p. 10.

    150 MW with a $75 offer. Segment 1, four hours at a $100 day-ahead LMP: revenue $60,000,
    offer $45,000, no day-ahead or balancing credit. Segment 2, two hours at a $50 real-time
    LMP: revenue $15,000, offer $22,500, balancing credit $7,500. Run again on the first day of
    Manual 28 Revision 105, which left this formula as it was.
    """
    first = s.pjm_balancing_operating_reserve_credit(
        _running(4, 50, per_hour=12, da_lmp=100), on=day
    )
    assert first.cost == pytest.approx(45_000)
    assert first.value == pytest.approx(60_000)
    assert first.credit == 0
    second = s.pjm_balancing_operating_reserve_credit(_running(2, 50, per_hour=12), on=day)
    assert second.cost == pytest.approx(22_500)
    assert second.value == pytest.approx(15_000)
    assert second.credit == pytest.approx(7_500)


# The terms below appear in Manual 28 but in no published example, so these tests check that
# the code follows the rule text, not that PJM gets the same number.


def test_offer_cost_uses_desired_mw_only_past_110_percent():
    """Manual 28 Rev 105 section 5.2.1, PDF p. 51. Our own numbers."""
    unit = {"desired_mw": 100, "rt_lmp": 0, "offer": lambda mw: mw}
    assert Interval(rt_mw=110, **unit).offer_mw(1.10) == 110
    assert Interval(rt_mw=111, **unit).offer_mw(1.10) == 100


def test_balancing_mw_when_output_falls_below_the_schedule():
    """Manual 28 Rev 105 section 5.2.1, PDF pp. 51-52. Our own numbers."""
    unit = {"rt_mw": 60, "desired_mw": 80, "rt_lmp": 0, "offer": lambda mw: mw, "da_mw": 100}
    assert Interval(**unit).balancing_mw() == 80
    assert Interval(**unit, committed_desired_mw=120).balancing_mw() == 100
    assert Interval(**unit, pjm_reduced=True).balancing_mw() == 60


def test_other_revenue_follows_the_terms_in_force():
    """Manual 28 Rev 80 PDF p. 39 and Rev 90 PDF p. 43. Our own numbers: a $7,500 loss."""
    loss = _running(2, 50, per_hour=12)
    result = s.pjm_balancing_operating_reserve_credit(
        loss,
        on=date(2022, 10, 1),
        start_up=1000,
        day_ahead_credit=100,
        reserve_revenue={"synchronized": 300, "secondary": 200},
        revenue_neutrality_offset=50,
        reactive_credit=10,
    )
    assert result.credit == pytest.approx(7500 + 1000 - 100 - 500 + 50 - 10)
    with pytest.raises(ValueError, match="secondary"):
        s.pjm_balancing_operating_reserve_credit(
            loss, on=date(2022, 9, 30), reserve_revenue={"secondary": 200}
        )
    with pytest.raises(ValueError, match="day-ahead-scheduling"):
        s.pjm_balancing_operating_reserve_credit(
            loss, on=date(2022, 10, 1), reserve_revenue={"day-ahead-scheduling": 200}
        )
    with pytest.raises(ValueError, match="Neutrality"):
        s.pjm_balancing_operating_reserve_credit(
            loss, on=date(2022, 9, 30), revenue_neutrality_offset=50
        )


def test_day_ahead_operating_reserve_floor_in_published_examples():
    """PJM decks of 2015-07-22 (PDF pp. 7-8) and 2023-10-16 (PDF p. 10): all three give $0.

    They only show the floor, so the rule stays unverified. The 2023 slide gives no balancing
    target. Output equals schedule, so it equals the day-ahead target, -$15,000.
    """
    credit = s.pjm_day_ahead_operating_reserve_credit
    assert credit(45_000, 60_000, on=date(2015, 7, 22)) == 0
    assert credit(180_000, 240_000, on=date(2015, 7, 22)) == 0
    assert credit(45_000, 60_000, on=date(2023, 10, 16), balancing_target=-15_000) == 0


def test_day_ahead_operating_reserve_offset_follows_the_rule_text():
    """Manual 28 Rev 105 section 5.2.1, PDF pp. 48-49. Our own numbers: $1,000 target."""
    credit = s.pjm_day_ahead_operating_reserve_credit
    assert credit(3000, 2000, on=date(2021, 8, 31)) == 1000
    assert credit(3000, 2000, on=date(2021, 9, 1), balancing_target=400) == 400
    assert credit(3000, 2000, on=date(2021, 9, 1), balancing_target=1200) == 1000
    assert credit(3000, 2000, on=date(2021, 9, 1), balancing_target=-300) == 0
    with pytest.raises(ValueError, match="needs"):
        credit(3000, 2000, on=date(2021, 9, 1))
    with pytest.raises(ValueError, match="does not take"):
        credit(3000, 2000, on=date(2021, 8, 31), balancing_target=400)


# ------------------------------------------------------------------ the charge side of uplift

# PJM Market Monitor, State of the Market Reports, section 4. A year's charges in $ and MWh by
# region, and the average rates the Monitor prints for one MWh. PJM sets rates every day, so
# this checks which MWh each cost is divided by and how the regional rates add up, not a bill.
# 2019: Table 4-31 (PDF p. 20), Table 4-35 (p. 23), rates in Tables 4-32 and 4-33 (p. 21).
# 2020: Table 4-31 (PDF p. 21), Table 4-35 (p. 24), rates in Table 4-33 (p. 23).
# 2021: Table 4-33 (PDF p. 22), Table 4-37 (p. 25), rates in Tables 4-34 and 4-35 (p. 24).
MONITOR_YEARS = [
    pytest.param(
        date(2019, 12, 31),
        {"RTO": 45.3e6, "East": 2.3e6, "West": 0.8e6},
        {"RTO": 154_353e3, "East": 77_490e3, "West": 75_664e3},
        {"East": 0.323, "West": 0.303},
        id="2019-deviation",
    ),
    pytest.param(
        date(2019, 12, 31),
        {"RTO": 19.1e6, "East": 1.4e6, "West": 0.6e6},
        {"RTO": 804_803e3, "East": 382_582e3, "West": 422_221e3},
        {"East": 0.027, "West": 0.025},
        id="2019-reliability",
    ),
    pytest.param(
        date(2020, 12, 31),
        {"RTO": 45.9e6, "East": 3.9e6, "West": 0.5e6},
        {"RTO": 164_551e3, "East": 78_556e3, "West": 85_004e3},
        {"East": 0.329, "West": 0.285},
        id="2020-deviation",
    ),
    pytest.param(
        date(2020, 12, 31),
        {"RTO": 23.2e6, "East": 3.7e6, "West": 0.3e6},
        {"RTO": 782_875e3, "East": 368_364e3, "West": 414_510e3},
        {"East": 0.040, "West": 0.030},
        id="2020-reliability",
    ),
    pytest.param(
        date(2021, 12, 31),
        {"RTO": 88.7e6, "East": 6.0e6, "West": 1.0e6},
        {"RTO": 217_861e3, "East": 100_194e3, "West": 114_946e3},
        {"East": 0.467, "West": 0.416},
        id="2021-deviation",
    ),
    pytest.param(
        date(2021, 12, 31),
        {"RTO": 57.3e6, "East": 4.9e6, "West": 0.6e6},
        {"RTO": 803_908e3, "East": 385_016e3, "West": 418_892e3},
        {"East": 0.084, "West": 0.073},
        id="2021-reliability",
    ),
]


@pytest.mark.parametrize(("day", "credits", "pjm_mwh", "published"), MONITOR_YEARS)
def test_market_monitor_average_rate_paid_by_one_mwh(day, credits, pjm_mwh, published):
    """One MWh in the East or West pays the RTO rate plus its region's rate.

    The published charges are rounded to $0.1 million and the published rates to $0.001. The
    tolerance is what that rounding allows. In the East the RTO rate alone falls outside it, so
    those cases show that the regional rate is added. The West's rate is small: its 2020
    reliability rate ($0.0007) is lost in the rounding.
    """
    for region, rate in published.items():
        one = s.pjm_balancing_operating_reserve_charge(
            credits, {"RTO": 1, region: 1}, pjm_mwh, on=day
        )
        rounding = 0.05e6 / pjm_mwh["RTO"] + 0.05e6 / pjm_mwh[region] + 0.0005
        assert one.total == pytest.approx(rate, abs=rounding)
        if region == "East":
            assert one.charges["RTO"] != pytest.approx(rate, abs=rounding)


def test_regional_charges_add_up_to_the_credits():
    """Our own numbers: two members, one in each region, plus an export in neither."""
    credits = {"RTO": 1000, "East": 90}
    pjm = {"RTO": 100, "East": 30, "West": 60}
    members = [{"RTO": 30, "East": 30}, {"RTO": 60, "West": 60}, {"RTO": 10}]
    day = date(2026, 12, 1)
    totals = [
        s.pjm_balancing_operating_reserve_charge(credits, m, pjm, on=day).total for m in members
    ]
    assert totals == pytest.approx([390, 600, 100])
    assert sum(totals) == pytest.approx(1090)


def test_regional_charge_refuses_inputs_that_cannot_be_right():
    """Our own numbers. The RTO row has to include the East and West rows."""
    charge = s.pjm_balancing_operating_reserve_charge
    day = date(2026, 12, 1)
    with pytest.raises(ValueError, match="South"):
        charge({"South": 1}, {"RTO": 1}, {"RTO": 1}, on=day)
    with pytest.raises(ValueError, match="member_mwh: RTO must include"):
        charge({"RTO": 1}, {"East": 1}, {"RTO": 1}, on=day)
    with pytest.raises(ValueError, match="West has credits but no MWh"):
        charge({"West": 1}, {"RTO": 1}, {"RTO": 1}, on=day)
    with pytest.raises(rules.NoRuleInForce):
        charge({"RTO": 1}, {"RTO": 1}, {"RTO": 1}, on=date(2017, 5, 31))


# No published example works the MWh below, so these tests check the code against the rule text
# with our own numbers. They do not show that PJM gets the same result.


def test_day_ahead_charge_base_gains_up_to_congestion_in_november_2020():
    """Manual 28 Rev 76 PDF pp. 50-51 and Rev 105 section 5.3.1, PDF p. 66. Our own numbers."""
    charge = s.pjm_day_ahead_operating_reserve_charge
    member = {"demand": 60, "decrement": 30, "export": 10}
    pjm = {"demand": 900, "decrement": 60, "export": 40}
    assert charge(500, member, pjm, on=date(2020, 10, 31)) == pytest.approx(50)
    with pytest.raises(ValueError, match="up-to-congestion"):
        charge(500, {"up-to-congestion": 50}, pjm, on=date(2020, 10, 31))
    pjm |= {"up-to-congestion": 270, "load-response": 20}
    day = date(2020, 11, 1)
    assert charge(500, {"up-to-congestion": 50}, pjm, on=day) == pytest.approx(20)
    assert charge(500, {"demand": 60, "load-response": 10}, pjm, on=day) == pytest.approx(20)
    with pytest.raises(ValueError, match="positive"):
        charge(500, member, {}, on=day)


def test_withdrawal_deviation_is_absolute_in_each_interval():
    """Manual 28 Rev 105 section 5.3.2.4, PDF p. 70. Our own numbers.

    Load is 12 MW over the schedule for half the hour and 12 MW under it for the other half. An
    hourly value nets to zero; five-minute intervals give 12 MWh. In a reserve shortage only the
    half above the schedule counts.
    """
    day_ahead = {"demand": 90, "decrement": 10}
    load = [112] * 6 + [88] * 6
    deviation = s.pjm_withdrawal_deviation
    assert deviation(day_ahead, [100], on=date(2018, 3, 31)) == 0
    assert deviation(day_ahead, load, on=date(2018, 4, 1)) == pytest.approx(12)
    short = deviation(day_ahead, load, on=date(2026, 12, 1), shortage=[True] * 12)
    assert short == pytest.approx(6)
    with pytest.raises(ValueError, match="12 interval"):
        deviation(day_ahead, [100], on=date(2018, 4, 1))


def test_what_counts_as_a_deviation_follows_the_date():
    """Manual 28 Rev 105 sections 5.3.2.4 and 5.3.2.5, PDF pp. 70-71. Our own numbers."""
    withdrawal, injection = s.pjm_withdrawal_deviation, s.pjm_injection_deviation
    idle = [0] * 12
    for kind, first, last in [
        ("internal-bilateral", date(2018, 4, 1), date(2018, 10, 31)),
        ("up-to-congestion", date(2020, 11, 1), date(2026, 12, 1)),
    ]:
        assert withdrawal({kind: 10}, idle, on=first) == pytest.approx(10)
        assert withdrawal({kind: 10}, idle, on=last) == pytest.approx(10)
    for day in (date(2018, 11, 1), date(2026, 12, 1)):
        with pytest.raises(ValueError, match="internal-bilateral"):
            withdrawal({"internal-bilateral": 10}, idle, on=day)
        with pytest.raises(ValueError, match="internal-bilateral"):
            injection({"internal-bilateral": 10}, idle, on=day)
    with pytest.raises(ValueError, match="up-to-congestion"):
        withdrawal({"up-to-congestion": 10}, idle, on=date(2020, 10, 31))
    with pytest.raises(ValueError, match="up-to-congestion"):
        injection({"up-to-congestion": 10}, idle, on=date(2020, 11, 1))
    reduced = {"demand": 100, "load-response": 10}
    assert withdrawal(reduced, [90] * 12, on=date(2026, 12, 1)) == 0


@pytest.mark.parametrize(("day", "n"), [(date(2017, 10, 17), 1), (date(2020, 11, 1), 12)])
def test_cleared_increment_offer_is_a_deviation(day, n):
    """PJM filing ER18-86-000, 2017-10-17, footnote 24, PDF p. 7: a cleared 10 MW INC with 0 MW in
    real time.

    PJM says it is a deviation and gives no MWh. Ten MWh for the hour is our reading.
    """
    assert s.pjm_injection_deviation({"increment": 10}, [0] * n, on=day) == 10


def test_the_increment_offer_statement_is_cited_to_the_filing_that_makes_it():
    """It is PJM's sentence in ER18-86-000. FERC's order 172 FERC 61,046 does not contain it."""
    note = rules.rule(WI_DEV, on=date(2026, 12, 1)).status_note
    assert "ER18-86-000" in note and "61,046" not in note


def test_generator_deviation_thresholds():
    """Manual 28 Rev 76 PDF pp. 51-52 and Rev 105 section 5.3.2.3, PDF p. 69. Our own numbers."""
    deviation = s.pjm_generator_deviation
    day = date(2026, 12, 1)
    assert deviation([105] * 12, [100] * 12, on=day) == 0  # 5% of the reference: not counted
    assert deviation([106] * 12, [100] * 12, on=day) == pytest.approx(6)
    assert deviation([94] * 6 + [106] * 6, [100] * 12, on=day) == pytest.approx(6)
    assert deviation([110] * 5 + [100] * 7, [100] * 12, on=day) == 0  # 4.2 MWh, below 5
    assert deviation([110] * 6 + [100] * 6, [100] * 12, on=day) == pytest.approx(5)
    assert deviation([110] * 12, [None] * 6 + [100] * 6, on=day) == pytest.approx(5)
    assert deviation([0] * 12, [50] * 12, on=day) == pytest.approx(50)  # tripped
    assert deviation([110], [100], on=date(2018, 3, 31)) == 10
    with pytest.raises(ValueError, match="1 interval"):
        deviation([110] * 12, [100] * 12, on=date(2018, 3, 31))
