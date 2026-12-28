"""The ISO-NE rule table, and the published examples each verified rule reproduces.

Page numbers are PDF page numbers, or slide numbers for the one PowerPoint file. Every URL was
opened on 2026-12-28 and is in src/usgrid/rules/isone.yaml with the rule it supports.
"""

from datetime import date, timedelta

import pytest

from usgrid import rules
from usgrid import settlement_isone as s
from usgrid.settlement_isone import DayAheadHour, RealTimeInterval

ENERGY = "isone.energy.two-settlement"
QUANTITY = "isone.energy.metered-quantity"
DA_CREDIT = "isone.ncpc.day-ahead-credit"
COMMITMENT = "isone.ncpc.real-time-commitment-credit"
DISPATCH = "isone.ncpc.real-time-dispatch-credit"
LOST = "isone.ncpc.dispatch-lost-opportunity-cost-credit"

HOURLY = date(2017, 2, 28)  # last hourly operating day
FIVE_MINUTE = date(2017, 3, 1)  # first five-minute operating day
TODAY = date(2026, 12, 28)

# Settlements Issues Forum Q4 2016: real-time LMP in one hour, $/MWh, by five-minute interval.
LMP = [25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47]


# ------------------------------------------------------------------ the table


def test_every_version_cites_iso_ne_and_every_rule_is_known():
    table = {k: vs for k, vs in rules.load_rules().items() if k.startswith("isone.")}
    assert set(table) == {ENERGY, QUANTITY, DA_CREDIT, COMMITMENT, DISPATCH, LOST}
    for versions in table.values():
        assert versions[-1].effective_to is None
        for v in versions:
            assert v.market == "isone"
            assert v.from_basis == "rule-change"
            assert v.status == "verified"
            assert v.name and v.formula and v.units and v.sign
            assert v.source.section and v.source.pages and v.source.revision
            assert v.source.url.startswith("https://www.iso-ne.com/")
            assert v.source.opened >= v.source.revision_date
            assert any(note.startswith("Start date:") for note in v.notes)
            assert all(e.url.startswith("https://www.iso-ne.com/") for e in v.examples)


def test_a_tariff_revision_is_its_date():
    for rule_id in (QUANTITY, DA_CREDIT, COMMITMENT, DISPATCH, LOST):
        for v in rules.versions(rule_id):
            assert str(v.source.revision) == v.source.revision_date.strftime("%Y%m%d")


@pytest.mark.parametrize(
    ("rule_id", "last_day"),
    [
        (ENERGY, date(2017, 2, 28)),  # five-minute settlement, ER16-1838
        (QUANTITY, date(2017, 7, 31)),  # five-minute revenue meter data, ER17-1706
        (DA_CREDIT, date(2025, 2, 28)),  # day-ahead ancillary services
        (COMMITMENT, date(2016, 1, 31)),  # day-ahead hours excluded, ER16-250
        (COMMITMENT, date(2017, 2, 28)),
        (DISPATCH, date(2017, 2, 28)),
    ],
)
def test_versions_switch_overnight_on_the_break_date(rule_id, last_day):
    before = rules.rule(rule_id, on=last_day)
    after = rules.rule(rule_id, on=last_day + timedelta(days=1))
    assert before.effective_to == last_day
    assert after.effective_from == last_day + timedelta(days=1)


@pytest.mark.parametrize(
    ("rule_id", "first_day"),
    [
        (ENERGY, date(2003, 3, 1)),
        (QUANTITY, date(2017, 3, 1)),
        (DA_CREDIT, date(2014, 12, 3)),
        (COMMITMENT, date(2014, 12, 3)),
        (DISPATCH, date(2014, 12, 3)),
        (LOST, date(2017, 3, 1)),
    ],
)
def test_days_before_the_first_version_are_refused(rule_id, first_day):
    assert rules.rule(rule_id, on=first_day).effective_from == first_day
    with pytest.raises(rules.NoRuleInForce):
        rules.rule(rule_id, on=first_day - timedelta(days=1))


# ------------------------------------------------------------------ two-settlement energy


def test_2016_energy_examples_the_hourly_way():
    """ISO-NE, Settlements Issues Forum Q4 2016, 2016-12-08, PDF pp. 16-19, "old way".

    Page 16: 50 MWh at $36, no day-ahead position: $1,800. Page 18: 100 MWh sold day-ahead at
    $40 is $4,000, and 50 MWh of output is a -50 MWh deviation, -$1,800. Page 19: 50 MWh of
    load is -$1,800.
    """
    day = date(2016, 12, 8)
    assert s.isone_two_settlement(0, 0, [50], [36], on=day).total == 1_800
    sold = s.isone_two_settlement(100, 40, [50], [36], on=day)
    assert (sold.day_ahead, sold.balancing) == (4_000, -1_800)
    assert s.isone_two_settlement(0, 0, [-50], [36], on=day).total == -1_800


@pytest.mark.parametrize("day", [FIVE_MINUTE, TODAY])
def test_2016_energy_examples_by_five_minute_interval(day):
    """ISO-NE, Settlements Issues Forum Q4 2016, 2016-12-08, PDF pp. 16-19, 21 and 44.

    Prices run from $25 to $47 inside the hour. Page 16: a unit off for 30 minutes and at 100 MW
    for 30 is paid $2,100, not 50 MWh times the $36 average. Page 18: with 100 MWh sold
    day-ahead the deviation costs $1,500. Page 19: flat load of 50 MW pays $1,800. Page 21: a
    100 MW import in the first and third quarter hours is paid $1,650. Page 44: 200 MW in the
    second half hour against 100 MWh sold day-ahead nets $600.
    """
    assert sum(LMP) / 12 == 36
    late = [0] * 6 + [100] * 6
    assert s.isone_two_settlement(0, 0, late, LMP, on=day).total == pytest.approx(2_100)
    sold = s.isone_two_settlement(100, 40, late, LMP, on=day)
    assert sold.day_ahead == 4_000
    assert sold.balancing == pytest.approx(-1_500)
    assert s.isone_two_settlement(0, 0, [-50] * 12, LMP, on=day).total == pytest.approx(-1_800)
    quarters = ([100] * 3 + [0] * 3) * 2
    assert s.isone_two_settlement(0, 0, quarters, LMP, on=day).total == pytest.approx(1_650)
    double = [0] * 6 + [200] * 6
    assert s.isone_two_settlement(100, 40, double, LMP, on=day).balancing == pytest.approx(600)


def test_2025_primer_day_ahead_and_real_time_lines():
    """ISO-NE Internal Market Monitor, markets primer, 2025-05-23, PDF pp. 35-36, Tables 4-1, 4-2.

    Quantities and prices are held flat over the hour, as footnote 31 says. The import prints
    $3,375 day-ahead for 100 MWh at $45, which is $4,500, so its day-ahead line is left out.
    """
    day = date(2025, 5, 23)
    rows = {
        "load": (-100, 50, -125, 48, -5_000, -1_200),
        "decrement bid": (-50, 48, 0, 40, -2_400, 2_000),
        "dispatchable load": (-150, 48, -125, 40, -7_200, 1_000),
        "generator": (200, 47, 150, 40, 9_400, -2_000),
    }
    real_time = 0.0
    for q_da, p_da, q_rt, p_rt, day_ahead, balancing in rows.values():
        line = s.isone_two_settlement(q_da, p_da, [q_rt] * 12, [p_rt] * 12, on=day)
        assert line.day_ahead == day_ahead
        assert line.balancing == pytest.approx(balancing)
        real_time += line.balancing
    imported = s.isone_two_settlement(100, 45, [100] * 12, [39] * 12, on=day)
    assert imported.balancing == 0
    assert real_time + imported.balancing == pytest.approx(-200)
    load = s.isone_two_settlement(-100, 50, [-125] * 12, [48] * 12, on=day)
    assert load.total == pytest.approx(-6_200)


def test_an_incomplete_hour_or_the_wrong_interval_is_refused():
    with pytest.raises(ValueError, match="1 interval"):
        s.isone_two_settlement(0, 0, [50] * 12, LMP, on=HOURLY)
    with pytest.raises(ValueError, match="12 interval"):
        s.isone_two_settlement(0, 0, [50], [36], on=FIVE_MINUTE)
    with pytest.raises(ValueError, match="got 11 prices"):
        s.isone_two_settlement(0, 0, [50] * 12, LMP[:11], on=TODAY)


# ------------------------------------------------------------------ metered quantity


@pytest.mark.parametrize("day", [FIVE_MINUTE, TODAY])
def test_2016_telemetry_profiles(day):
    """ISO-NE, Settlements Issues Forum Q4 2016, 2016-12-08, PDF pp. 12-13 and 19.

    Page 12: telemetry averages 40 MW and the meter reads 45 MWh. The 5 MW gap is under both
    limits, so telemetry is scaled by 1.125. Page 13: telemetry averages the 50 MWh reading, so
    the factor is 1. Page 19: load of 50 MWh is flat.
    """
    scaled = s.isone_metered_quantity(45, [35] * 2 + [40] * 8 + [45] * 2, on=day)
    assert scaled == pytest.approx([39.375] * 2 + [45] * 8 + [50.625] * 2)
    assert sum(scaled) / 12 == pytest.approx(45)
    late = [0] * 6 + [100] * 6
    assert s.isone_metered_quantity(50, late, on=day) == pytest.approx(late)
    assert s.isone_metered_quantity(-50, on=day) == (-50,) * 12


def test_the_profile_is_flat_only_when_both_limits_are_passed():
    """Our own numbers, from the text of section III.3.2.1.1(c)(i)."""
    shape = [20] * 6 + [60] * 6  # averages 40 MW
    assert s.isone_metered_quantity(60, shape, on=TODAY) == (60,) * 12  # 20 MW, 33%
    assert s.isone_metered_quantity(32, shape, on=TODAY)[0] == 16  # 8 MW, 25%: scaled
    big = [900] * 6 + [1100] * 6  # averages 1000 MW
    assert s.isone_metered_quantity(900, big, on=TODAY)[0] == 810  # 100 MW, 11%: scaled
    assert s.isone_metered_quantity(50, shape, on=TODAY)[0] == 25  # exactly 10 MW, 20%: scaled


def test_five_minute_meter_data_starts_on_2017_08_01():
    """Our own numbers. The filing that added five-minute meter data asked for this date."""
    metered = list(range(12))
    assert s.isone_metered_quantity(metered, on=date(2017, 8, 1)) == tuple(metered)
    with pytest.raises(ValueError, match="hourly revenue meter data only"):
        s.isone_metered_quantity(metered, on=date(2017, 7, 31))
    with pytest.raises(ValueError, match="leave telemetry out"):
        s.isone_metered_quantity(metered, metered, on=TODAY)


def test_telemetry_that_cannot_be_used_is_refused():
    with pytest.raises(ValueError, match="averages zero"):
        s.isone_metered_quantity(5, [0] * 12, on=TODAY)
    assert s.isone_metered_quantity(0, [0] * 12, on=TODAY) == (0,) * 12
    with pytest.raises(ValueError, match="got 11 telemetry values"):
        s.isone_metered_quantity(5, [5] * 11, on=TODAY)


# ------------------------------------------------------------------ day-ahead NCPC credit


def _cleared(prices, *, offer, start_up, no_load, mw=10):
    return [DayAheadHour(mw, p, offer * mw, start_up, no_load) for p in prices]


# NCPC redesign deck, PDF pp. 101-103: commitments A (hours 1-3) and B (hours 6-8), 10 MW.
DECK_A = _cleared([70, 70, 65], offer=50, start_up=80, no_load=100)
DECK_B = _cleared([80, 80, 85], offer=70, start_up=100, no_load=130)


@pytest.mark.parametrize("day", [date(2014, 12, 3), date(2025, 2, 28), TODAY])
def test_2014_day_ahead_examples(day):
    """ISO-NE, Complete Summary of NCPC Redesign, 2014, PDF pp. 101-103.

    Page 101, a slow unit: revenue $2,050 and cost $2,040, credit $0; then revenue $2,450 and
    cost $2,790, credit $340. Page 102, the same hours for a fast start unit, hour by hour: $30
    and $340. Page 103: a self-schedule in hours 4-5, costed at the -$150 offer floor, joins the
    two commitments into one settlement period, revenue $5,950 against cost $1,530, credit $0.
    """
    assert (sum(h.revenue for h in DECK_A), sum(h.cost for h in DECK_A)) == (2_050, 2_040)
    assert (sum(h.revenue for h in DECK_B), sum(h.cost for h in DECK_B)) == (2_450, 2_790)
    assert s.isone_day_ahead_credit(DECK_A, on=day) == 0
    assert s.isone_day_ahead_credit(DECK_B, on=day) == 340
    assert s.isone_day_ahead_credit(DECK_A, on=day, by_hour=True) == 30
    assert s.isone_day_ahead_credit(DECK_B, on=day, by_hour=True) == 340

    self_schedule = _cleared([65, 80], offer=-150, start_up=0, no_load=0)
    no_new_start = _cleared([80, 80, 85], offer=70, start_up=0, no_load=130)
    joined = [*DECK_A, *self_schedule, *no_new_start]
    assert (sum(h.revenue for h in joined), sum(h.cost for h in joined)) == (5_950, 1_530)
    assert s.isone_day_ahead_credit(joined, on=day) == 0


def test_2024_testimony_before_and_with_ancillary_services():
    """ISO-NE, DASI conforming changes filing, 2024-08-27, PDF pp. 27-28 and 33-35.

    Pages 27-28: hours with net revenue of -$125, -$125, $100 and $100 get a $50 credit. Pages
    33-34: 10 MWh of spinning reserve offered at $5 and cleared at $6 costs $50 and earns $60.
    Page 35: $5 an hour of net reserve revenue cuts the $50 credit to $30.
    The testimony gives net revenue only, so each hour here is entered as a cost or a revenue.
    """
    nets = [-125, -125, 100, 100]

    def hours(**ancillary):
        return [DayAheadHour(1, max(n, 0), max(-n, 0), **ancillary) for n in nets]

    assert s.isone_day_ahead_credit(hours(), on=date(2024, 8, 27)) == 50
    assert s.isone_day_ahead_credit(hours(), on=date(2025, 3, 1)) == 50
    reserve = DayAheadHour(0, 0, 0, ancillary_cost=10 * 5, ancillary_revenue=10 * 6)
    assert (reserve.cost, reserve.revenue) == (50, 60)
    with_reserve = hours(ancillary_cost=50, ancillary_revenue=55)
    assert s.isone_day_ahead_credit(with_reserve, on=date(2025, 3, 1)) == 30
    with pytest.raises(ValueError, match="no day-ahead ancillary services"):
        s.isone_day_ahead_credit(with_reserve, on=date(2025, 2, 28))


def test_the_fer_price_is_day_ahead_revenue_from_2025_03_01():
    """Our own numbers, from the text of section III.F.2.1.5: 10 MW short by $50, FER price $2."""
    hour = DayAheadHour(10, 40, 450, fer_price=2)
    assert s.isone_day_ahead_credit([hour], on=date(2025, 3, 1)) == 30
    with pytest.raises(ValueError, match="FER price"):
        s.isone_day_ahead_credit([hour], on=date(2025, 2, 28))


# ------------------------------------------------------------------ real-time commitment credit


def _hours(day, *hours):
    """Each hour once before 2017-03-01, and as twelve equal intervals from then."""
    n = rules.rule(COMMITMENT, on=day).params["intervals_per_hour"]
    return [h for h in hours for _ in range(n)]


def _on_dispatch(mw, lmp, offer, **more):
    """A unit whose output, DDP and EDP are the same MW, with one energy price."""
    return RealTimeInterval(mw, mw, mw, lmp, lambda q: offer * q, **more)


ERAS = [date(2014, 12, 3), date(2016, 2, 1), HOURLY, FIVE_MINUTE, TODAY]


def _sloped_offer(first, slope):
    """Cost of an offer flat for 50 MW and then rising by `slope` $/MWh per MW, slide 96."""
    return lambda mw: first * mw + slope * max(mw - 50, 0) ** 2 / 2


@pytest.mark.parametrize("day", ERAS)
def test_2014_energy_cost_on_a_commitment_and_a_dispatch_offer(day):
    """ISO-NE, Complete Summary of NCPC Redesign, 2014, PDF p. 96.

    The unit was committed at $10 to 50 MW, rising to $20 at 150 MW, and dispatched at $15 rising
    to $30. Its minimum is 70 MW, its EDP 90 MW and its DDP 110 MW at a $21 price. The commitment
    credit counts $1,110 ($720 to the minimum, $390 above), the dispatch credit $450. The slide
    stops at the costs. The $30 credit is our arithmetic, with output equal to the DDP.
    """
    committed, dispatched = _sloped_offer(10, 0.10), _sloped_offer(15, 0.15)

    def offer(mw):
        return committed(min(mw, 70)) + dispatched(max(mw, 70)) - dispatched(70)

    assert (offer(70), offer(90) - offer(70)) == (pytest.approx(720), pytest.approx(390))
    unit = RealTimeInterval(110, 90, 110, 21, offer, eco_min_mw=70)
    assert 21 * 90 - unit.commitment_margin(day_ahead_excluded=False) == pytest.approx(1110)
    assert 21 * 20 - unit.dispatch_margin() == pytest.approx(450)
    credit = s.isone_real_time_dispatch_credit(_hours(day, unit), on=day)
    assert credit == pytest.approx(30)


@pytest.mark.parametrize("day", ERAS)
def test_2014_ramp_constrained_unit(day):
    """ISO-NE, Complete Summary of NCPC Redesign, 2014, PDF pp. 97-99.

    A $50 unit with a $350 start-up fee over a 7-hour minimum run time. In hour 4 ISO-NE asks
    for 18 MW and the EDP is 10 MW: 8 MW cost $400 and earn $392, a dispatch credit of $8. The
    commitment credit is $400. Together $408. The slides give no metered output, and their
    eligible MW follow from output equal to the DDP.
    """
    rows = zip(
        [49, 55, 50, 49, 50, 45, 45],  # LMP
        [10, 16, 20, 18, 18, 12, 10],  # DDP
        [10, 16, 20, 10, 18, 12, 10],  # EDP
        strict=True,
    )
    run = _hours(
        day,
        *(
            RealTimeInterval(ddp, edp, ddp, lmp, lambda q: 50 * q, start_up=350 / 7)
            for lmp, ddp, edp in rows
        ),
    )
    dispatch = s.isone_real_time_dispatch_credit(run, on=day)
    commitment = s.isone_real_time_commitment_credit([run], on=day)
    assert dispatch == pytest.approx(8)
    assert commitment.total == pytest.approx(400)
    assert dispatch + commitment.total == pytest.approx(408)


@pytest.mark.parametrize("day", ERAS)
def test_2014_slow_unit_during_and_after_minimum_run_time(day):
    """ISO-NE, Complete Summary of NCPC Redesign, 2014, PDF pp. 107-108.

    Minimum run time is 2 hours. Hours 1-2 lose $180, the first credit. Hours 3-8, with a
    self-schedule in hours 4-5, net $0, $0, $20, -$10, $110, -$70: the best running total is
    $120 and the final one $50, so the second credit is $70.
    """
    first = {"start_up": 240 / 3, "no_load": 100}
    own = {"eco_min_mw": 10, "self_scheduled": True}
    min_run = _hours(day, _on_dispatch(12, 55, 50, **first), _on_dispatch(12, 60, 50, **first))
    after = _hours(
        day,
        _on_dispatch(12, 65, 50, **first),
        _on_dispatch(10, 65, 70, **own),
        _on_dispatch(12, 80, 70, **own),
        _on_dispatch(12, 80, 70, no_load=130),
        _on_dispatch(12, 90, 70, no_load=130),
        _on_dispatch(12, 75, 70, no_load=130),
    )
    n = len(min_run) // 2
    nets = [i.commitment_margin(day_ahead_excluded=False) for i in [*min_run, *after][::n]]
    assert nets == [-120, -60, 0, 0, 20, -10, 110, -70]  # the slides' "Net Revenue" row
    credit = s.isone_real_time_commitment_credit([min_run], after, on=day)
    assert credit.min_run == pytest.approx((180,))
    assert credit.remaining == pytest.approx(70)
    assert credit.total == pytest.approx(250)


@pytest.mark.parametrize("day", ERAS)
def test_2014_minimum_run_time_across_two_commitments(day):
    """ISO-NE, Complete Summary of NCPC Redesign, 2014, PDF pp. 109-110.

    Minimum run time is 4 hours, over commitment C (hours 1-3) and B (hour 4). C has revenue of
    $2,160 and cost of $2,280, credit $120. B has $780 and $760, credit $0. Hours 5-8 net -$10,
    -$10, $50, -$10: best running total $30, final $20, credit $10.
    """
    first = {"start_up": 240 / 4, "no_load": 100}
    c = _hours(day, *(_on_dispatch(12, p, 50, **first) for p in (55, 60, 65)))
    b = _hours(day, _on_dispatch(12, 65, 50, **first))
    after = _hours(day, *(_on_dispatch(12, p, 70, no_load=130) for p in (80, 80, 85, 80)))
    credit = s.isone_real_time_commitment_credit([c, b], after, on=day)
    assert credit.min_run == pytest.approx((120, 0))
    assert credit.remaining == pytest.approx(10)


@pytest.mark.parametrize("day", [date(2014, 12, 3), date(2016, 2, 1), HOURLY])
def test_2014_fast_start_unit_hour_by_hour(day):
    """ISO-NE, Complete Summary of NCPC Redesign, 2014, PDF p. 105.

    Commitment A nets $0, $60 and -$40, credit $40. Commitment B nets -$150 and -$10, credit
    $160. Minimum run time is 1 hour, so the start-up fee falls on the first hour.
    """
    a = [
        _on_dispatch(10, 70, 50, start_up=160, no_load=40),
        _on_dispatch(10, 60, 50, no_load=40),
        _on_dispatch(10, 50, 50, no_load=40),
    ]
    b = [_on_dispatch(10, 80, 70, start_up=190, no_load=60), _on_dispatch(10, 75, 70, no_load=60)]
    credit = s.isone_real_time_commitment_credit([a[:1]], a[1:], on=day, fast_start=True)
    assert credit.total == 40
    credit = s.isone_real_time_commitment_credit([b[:1]], b[1:], on=day, fast_start=True)
    assert (credit.min_run, credit.remaining, credit.total) == ((150,), 10, 160)


def test_fast_start_units_leave_the_hourly_credit_on_2017_03_01():
    """Our own numbers: after minimum run time a unit loses $60 in one hour, then gains $60.

    By the hour the loss is paid. With the running total the unit ends at zero, no worse than
    shutting down at the start, so nothing is paid.
    """
    loss, gain = _on_dispatch(10, 44, 50), _on_dispatch(10, 56, 50)
    old = s.isone_real_time_commitment_credit([], [loss, gain], on=HOURLY, fast_start=True)
    assert old.total == 60
    new = s.isone_real_time_commitment_credit(
        [], [loss] * 12 + [gain] * 12, on=FIVE_MINUTE, fast_start=True
    )
    assert new.total == pytest.approx(0)


def test_hours_with_a_day_ahead_commitment_change_on_2016_02_01():
    """Our own numbers, from the text of section III.F.2.2.2.8.

    A 12 MW unit with a 10 MW minimum, a $50 offer, $100 no-load and a $40 price. Settled in
    full it loses $220. With a day-ahead commitment only the 2 MW above the minimum carry cost,
    $100, against revenue of $480. At -$5 the revenue on the minimum is floored at zero, which
    leaves $100 of cost and -$10 of revenue.
    """

    def credit(lmp, day, fast_start=False):
        hour = _on_dispatch(12, lmp, 50, no_load=100, eco_min_mw=10, day_ahead_commitment=True)
        run = _hours(day, hour)
        return s.isone_real_time_commitment_credit([run], on=day, fast_start=fast_start).total

    assert credit(40, date(2016, 1, 31)) == 220
    assert credit(40, date(2016, 2, 1)) == 0
    assert credit(-5, date(2016, 2, 1)) == 110
    assert credit(-5, TODAY) == pytest.approx(110)
    # Fast start units are exempt.
    assert credit(40, date(2016, 2, 1), fast_start=True) == 220
    assert credit(40, TODAY, fast_start=True) == pytest.approx(220)


def test_output_above_dispatch_earns_revenue_but_no_cost():
    """Our own numbers, from sections III.F.2.2.2.2.1 and III.F.2.2.3.2 of the current sheets."""

    def hour(metered, edp, ddp, lmp):
        return [RealTimeInterval(metered, edp, ddp, lmp, lambda q: 50 * q)] * 12

    # Not dispatched above the EDP: all 15 MW earn, 10 MW cost. 600 - 500 leaves no credit.
    drift = hour(15, 10, 10, 40)
    assert s.isone_real_time_dispatch_credit(drift, on=TODAY) == 0
    assert s.isone_real_time_commitment_credit([drift], on=TODAY).total == 0
    # Dispatched to 14 and running at 15: 4 MW cost $200, 5 MW earn $200 in the dispatch credit.
    # The commitment credit covers the 10 MW up to the EDP: 500 - 400.
    asked = hour(15, 10, 14, 40)
    assert s.isone_real_time_dispatch_credit(asked, on=TODAY) == pytest.approx(0)
    assert s.isone_real_time_commitment_credit([asked], on=TODAY).total == pytest.approx(100)
    # Below zero only the MW ISO-NE asked for count: 4 MW, 200 + 4 x 10.
    negative = hour(15, 10, 14, -10)
    assert s.isone_real_time_dispatch_credit(negative, on=TODAY) == pytest.approx(240)


def test_a_dispatch_gain_and_opportunity_cost_credits_are_commitment_revenue():
    """Our own numbers. Dispatch gain: 5 MW earn $250 and the 4 MW asked for cost $200."""
    hour = RealTimeInterval(15, 10, 14, 50, lambda q: 50 * q, no_load=60)
    assert s.isone_real_time_dispatch_credit([hour] * 12, on=TODAY) == 0
    credit = s.isone_real_time_commitment_credit([[hour] * 12], on=TODAY)
    assert credit.total == pytest.approx(60 - 50)

    paid = RealTimeInterval(10, 10, 10, 50, lambda q: 50 * q, no_load=60, opportunity_cost=2)
    credit = s.isone_real_time_commitment_credit([[paid] * 12], on=TODAY)
    assert credit.total == pytest.approx(60 - 2 * 12)
    with pytest.raises(ValueError, match="no opportunity cost credit"):
        s.isone_real_time_commitment_credit([[paid]], on=HOURLY)


# ------------------------------------------------------------------ dispatch lost opportunity cost


def _two_block_offer(mw):
    """$10 for the first 25 MW and $20 above, the offer on slide 8."""
    return 10 * min(mw, 25) + 20 * max(mw - 25, 0)


@pytest.mark.parametrize("day", [FIVE_MINUTE, TODAY])
def test_2016_dispatch_lost_opportunity_cost_example(day):
    """ISO-NE, NCPC Modifications for Subhourly Settlement, 2016-09-13, slide 8.

    At a $30 price the EDP is 100 MW, but the unit ramps down to a 75 MW dispatch and averages
    87.5 MW. Best profit $104, actual $94, credit $10, each rounded on the slide.
    """
    interval = RealTimeInterval(87.5, 100, 75, 30, _two_block_offer)
    assert round((30 * 100 - _two_block_offer(100)) / 12) == 104
    assert round((30 * 87.5 - _two_block_offer(87.5)) / 12) == 94
    credit = s.isone_dispatch_lost_opportunity_cost_credit(interval, on=day)
    assert credit == pytest.approx(125 / 12)
    assert round(credit) == 10


def test_reserves_and_other_credits_reduce_the_lost_opportunity_cost():
    """Our own numbers, from the text of section III.F.2.2.5. Without extras: 125 / 12, $10.42."""
    interval = RealTimeInterval(87.5, 100, 75, 30, _two_block_offer)

    def credit(**more):
        return s.isone_dispatch_lost_opportunity_cost_credit(interval, on=TODAY, **more)

    assert credit(reserve_settled=60) == pytest.approx((125 - 60) / 12)
    assert credit(reserve_at_edp=60) == pytest.approx((125 + 60) / 12)
    assert credit(rapid_response_credit=4) == pytest.approx(125 / 12 - 4)
    assert credit(rapid_response_credit=40) == 0
    with pytest.raises(rules.NoRuleInForce):
        s.isone_dispatch_lost_opportunity_cost_credit(interval, on=HOURLY)
