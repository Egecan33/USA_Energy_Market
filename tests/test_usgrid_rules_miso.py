"""The MISO rule table, and the published MISO examples each verified rule reproduces.

Page numbers are PDF page numbers. Every URL was opened on 2026-12-28 and is in
src/usgrid/rules/miso.yaml with the rule it supports. Tests marked "our own numbers" check that
the code follows the rule text, not that MISO gets the same number.
"""

from datetime import date, datetime, timedelta

import pytest

from usgrid import rules
from usgrid import settlement_miso as m
from usgrid.settlement_miso import CommittedInterval, DayAheadHour

VIRTUAL = "miso.energy.virtual-two-settlement"
LOAD = "miso.energy.load-two-settlement"
GENERATOR = "miso.energy.generator-two-settlement"
DA_RSG = "miso.uplift.day-ahead-rsg-make-whole"
RT_RSG = "miso.uplift.real-time-rsg-make-whole"
START_UP = "miso.uplift.rsg-start-up-state"
BLOCKS = "miso.uplift.block-curve-cost"

TODAY = date(2026, 12, 28)


def _miso():
    return {k: v for k, v in rules.load_rules().items() if k.startswith("miso.")}


# ------------------------------------------------------------------ the table


def test_every_version_cites_a_miso_document_opened_by_us():
    table = _miso()
    assert set(table) == {VIRTUAL, LOAD, GENERATOR, DA_RSG, RT_RSG, START_UP, BLOCKS}
    for versions in table.values():
        assert versions[-1].effective_to is None
        for v in versions:
            assert v.market == "miso"
            assert v.name and v.formula and v.units and v.sign and v.notes
            assert v.source.section and v.source.pages and v.source.revision
            assert v.source.url.startswith("https://cdn.misoenergy.org/")
            assert v.source.opened >= v.source.revision_date
            assert v.source.opened == date(2026, 12, 28)


def test_statuses_say_what_is_verified():
    status = {k: {v.status for v in vs} for k, vs in _miso().items()}
    assert status == {
        VIRTUAL: {"verified"},
        LOAD: {"unverified"},
        GENERATOR: {"unverified"},
        DA_RSG: {"unverified"},
        RT_RSG: {"unverified"},
        START_UP: {"verified"},
        BLOCKS: {"verified"},
    }


@pytest.mark.parametrize(
    ("rule_id", "last_day"),
    [
        (VIRTUAL, date(2024, 6, 2)),  # forced-off assets, MS-OP-029 r51 and tariff 40.2.18A
        (LOAD, date(2024, 6, 2)),
        (GENERATOR, date(2024, 6, 2)),
        (LOAD, date(2025, 7, 18)),  # demand response rules, MS-OP-029 r54, ER25-1729-000
    ],
)
def test_versions_switch_overnight_on_the_break_date(rule_id, last_day):
    before = rules.rule(rule_id, on=last_day)
    after = rules.rule(rule_id, on=last_day + timedelta(days=1))
    assert before.effective_to == last_day
    assert after.effective_from == last_day + timedelta(days=1)
    assert after.from_basis == "rule-change"
    assert dict(before.params) != dict(after.params)


@pytest.mark.parametrize(
    ("rule_id", "first_day", "basis"),
    [
        (VIRTUAL, date(2022, 6, 6), "earliest-source"),
        (LOAD, date(2022, 6, 6), "earliest-source"),
        (GENERATOR, date(2018, 7, 1), "rule-change"),  # five-minute settlement, r34
        (DA_RSG, date(2021, 12, 7), "rule-change"),  # Short-Term Reserve, r41
        (RT_RSG, date(2021, 12, 7), "rule-change"),
        (START_UP, date(2025, 1, 10), "earliest-source"),
        (BLOCKS, date(2025, 1, 10), "earliest-source"),
    ],
)
def test_days_before_the_first_version_are_refused(rule_id, first_day, basis):
    assert rules.rule(rule_id, on=first_day).from_basis == basis
    with pytest.raises(rules.NoRuleInForce):
        rules.rule(rule_id, on=first_day - timedelta(days=1))


def test_every_function_refuses_a_day_without_a_rule_and_a_datetime():
    old = date(2018, 6, 30)
    start = {"hot_to_cold": 24, "cold_start": 12, "hot_to_intermediate": 12}
    calls = [
        lambda on: m.miso_virtual_energy(10, 20, 25, on=on),
        lambda on: m.miso_load_energy(100, 30, 110, 40, on=on),
        lambda on: m.miso_generator_energy(100, 30, [100] * 12, [40] * 12, on=on),
        lambda on: m.miso_day_ahead_rsg([], on=on),
        lambda on: m.miso_real_time_rsg([], on=on),
        lambda on: m.miso_start_up_state(16, on=on, intermediate_start=8, **start),
        lambda on: m.miso_block_curve_cost([(5, 30)], 3, on=on),
    ]
    for call in calls:
        call(TODAY)
        with pytest.raises(rules.NoRuleInForce):
            call(old)
        with pytest.raises(TypeError, match="operating day"):
            call(datetime(2026, 12, 28, 5))


# ------------------------------------------------------------------ published examples


@pytest.mark.parametrize("day", [date(2022, 6, 6), date(2026, 9, 30), TODAY])
def test_bpm_002_virtual_supply_offer_example(day):
    """MISO BPM-002 r27, 2026-09-30, Exhibit 4-44, PDF p. 191 (r26 clean: p. 177).

    A 90 MW virtual supply offer clears day-ahead at $10: -90 x $10 = -$900, a credit. Real time
    is $11: (0 - -90) x $11 = $990, a charge. Net $90 charge.
    """
    result = m.miso_virtual_energy(-90, 10, 11, on=day)
    assert (result.day_ahead, result.real_time, result.total) == (-900, 990, 90)


@pytest.mark.parametrize("day", [date(2022, 6, 6), date(2026, 9, 30), TODAY])
def test_bpm_002_virtual_demand_bid_example(day):
    """MISO BPM-002 r27, 2026-09-30, Exhibit 4-46, PDF p. 193 (r26 clean: p. 179).

    A 10 MW virtual demand bid clears day-ahead at $20: $200 charge. Real time is $25:
    (0 - 10) x $25 = -$250, a credit. Net $50 credit.
    """
    result = m.miso_virtual_energy(10, 20, 25, on=day)
    assert (result.day_ahead, result.real_time, result.total) == (200, -250, -50)


@pytest.mark.parametrize(
    ("cooling", "starting", "off_since", "state"),
    [
        ((24, 12), (12, 8), datetime(2000, 1, 3, 1), "hot"),
        ((24, 12), (12, 8), datetime(2000, 1, 2, 10), "intermediate"),
        ((24, 12), (12, 8), datetime(2000, 1, 2, 2), "cold"),
        ((24, 12), (5, 4), datetime(2000, 1, 3, 2), "hot"),
        ((24, 12), (5, 4), datetime(2000, 1, 3, 1), "intermediate"),
    ],
)
def test_start_up_cost_determination_examples(cooling, starting, off_since, state):
    """MISO MS-OP-031 r51, 2026-12-01, Start-Up Cost Determination Examples, PDF p. 51.

    Every commitment period starts at 17:00 on 01/03/00. Cooling times are hot to cold and hot to
    intermediate, start-up times cold and intermediate, all in hours. The third case is off for 39
    hours against 24 + 12. The last is off for exactly 16 against 12 + 4, so the test is "at least".
    """
    off = (datetime(2000, 1, 3, 17) - off_since).total_seconds() / 3600
    result = m.miso_start_up_state(
        off,
        on=date(2026, 12, 1),
        hot_to_cold=cooling[0],
        hot_to_intermediate=cooling[1],
        cold_start=starting[0],
        intermediate_start=starting[1],
    )
    assert result == state


@pytest.mark.parametrize(("cleared", "cost"), [(3, 90), (60, 1450), (65, 1550)])
def test_virtual_demand_bid_willingness_to_pay_examples(cleared, cost):
    """MISO MS-OP-031 r51, 2026-12-01, section D.7.5.4 example 2, PDF pp. 75-77.

    Demand bid of 5 MW at $30, 40 MW at $25 and 20 MW at $20.
    """
    blocks = [(5, 30), (40, 25), (20, 20)]
    assert m.miso_block_curve_cost(blocks, cleared, on=date(2026, 12, 1)) == cost


@pytest.mark.parametrize(("cleared", "cost"), [(3, 60), (35, 775)])
def test_virtual_supply_offer_cost_examples(cleared, cost):
    """MISO MS-OP-031 r51, 2026-12-01, section D.7.5.4 example 3, PDF pp. 78-79.

    Supply offer of 20 MW at $20 and 40 MW at $25. The closing sentence of the second case says
    45 MW, but its worked lines use 35 MW: $400 + 15 x $25 = $775.
    """
    blocks = [(20, 20), (40, 25)]
    assert m.miso_block_curve_cost(blocks, cleared, on=date(2026, 12, 1)) == cost


# ------------------------------------------------------------------ energy, our own numbers


def test_load_pays_real_time_on_the_deviation_only():
    """MS-OP-029 r61 sections B.1 and D.1, PDF pp. 47-48 and 192-193. Our own numbers."""
    short = m.miso_load_energy(100, 30, 110, 40, on=TODAY)
    assert (short.day_ahead, short.real_time, short.total) == (3000, 400, 3400)
    long = m.miso_load_energy(100, 30, 95, 40, on=TODAY)
    assert (long.day_ahead, long.real_time) == (3000, -200)


def test_load_financial_schedules_move_volume_between_owners():
    """MS-OP-029 r61, PDF pp. 46-47 and 192. Our own numbers: 20 MWh bought day-ahead, 10 sold."""
    result = m.miso_load_energy(100, 30, 100, 40, on=TODAY, da_net_sold=-20, rt_net_sold=10)
    assert (result.day_ahead, result.real_time) == (2400, 400)


def test_load_demand_response_term_ends_on_2025_07_19():
    """MS-OP-029 r53 redline, PDF p. 195, strikes the term out. Our own numbers."""
    before = m.miso_load_energy(100, 30, 90, 40, on=date(2025, 7, 18), demand_response_mwh=10)
    assert before.real_time == 0
    with pytest.raises(ValueError, match="demand response"):
        m.miso_load_energy(100, 30, 90, 40, on=date(2025, 7, 19), demand_response_mwh=10)


def test_generator_settles_each_five_minute_interval():
    """MS-OP-029 r61 section D.25, PDF pp. 351-352. Our own numbers.

    Scheduled for 100 MW at $30, it makes 60 MW more in one interval at $240: 60 x 240 / 12.
    An hourly average of 105 MW and $38.33 would give a different credit.
    """
    mw, price = [100] * 11 + [160], [20] * 11 + [240]
    result = m.miso_generator_energy(100, 30, mw, price, on=TODAY)
    assert result.day_ahead == -3000
    assert result.real_time == pytest.approx(-1200)
    with pytest.raises(ValueError, match="12 intervals"):
        m.miso_generator_energy(100, 30, [105], [38.33], on=TODAY)


def test_generator_short_of_its_schedule_is_charged():
    """MS-OP-029 r61 section D.25, PDF pp. 351-352. Our own numbers, with a financial sale."""
    short = m.miso_generator_energy(100, 30, [80] * 12, [50] * 12, on=TODAY)
    assert (short.day_ahead, short.real_time) == (-3000, pytest.approx(1000))
    sold = m.miso_generator_energy(
        100, 30, [100] * 12, [50] * 12, on=TODAY, da_net_sold=40, rt_net_sold=10
    )
    assert (sold.day_ahead, sold.real_time) == (-1800, pytest.approx(500))


def test_forced_off_assets_settle_at_the_day_ahead_price():
    """MS-OP-029 r61, PDF pp. 192, 324 and 351-352. Our own numbers: $30 day-ahead, $500 real time.

    The adjustment undoes the real-time price on the volume the outage took away, so a virtual, a
    load and a unit that lose everything net to zero.
    """
    virtual = m.miso_virtual_energy(-90, 30, 500, on=TODAY, forced_off=True)
    load = m.miso_load_energy(100, 30, 0, 500, on=TODAY, forced_off=True)
    unit = m.miso_generator_energy(100, 30, [0] * 12, [500] * 12, on=TODAY, forced_off=True)
    assert virtual.total == 0
    assert load.total == 0
    assert unit.total == pytest.approx(0)


def test_forced_off_limits():
    """MS-OP-029 r61, PDF pp. 191-192 and 350-351, and tariff Schedule 54. Our own numbers.

    Schedule 54 (effective 2024-06-03) has the ordered load on PDF pp. 3-5, the six intervals on
    p. 2 and the unit's formula on pp. 7-8.
    """
    # 40 of the 100 MWh lost was ordered off by MISO and keeps the real-time price.
    load = m.miso_load_energy(100, 30, 0, 500, on=TODAY, forced_off=True, ordered_reduction_mwh=40)
    assert load.real_time == -100 * 500 + 60 * (500 - 30)
    # Load above its schedule gets no adjustment.
    above = m.miso_load_energy(100, 30, 110, 500, on=TODAY, forced_off=True)
    assert above.real_time == 5000
    # A unit needs six intervals at zero. Five do not count.
    price = [500] * 12
    five = m.miso_generator_energy(120, 30, [0] * 5 + [120] * 7, price, on=TODAY, forced_off=True)
    assert five.real_time == pytest.approx(120 * 500 * 5 / 12)
    six = m.miso_generator_energy(120, 30, [0] * 6 + [120] * 6, price, on=TODAY, forced_off=True)
    assert six.real_time == pytest.approx(120 * 30 * 6 / 12)


def test_forced_off_table_cites_the_tariff_for_the_six_intervals():
    """The tariff wins over the guide, so the six-interval test needs its Schedule 54 citation."""
    version = rules.rule(GENERATOR, on=TODAY)
    assert version.params["forced_off_zero_intervals"] == 6
    assert any("Schedule_54" in n and "PDF p. 2" in n for n in version.notes)


def test_forced_off_adjustment_starts_on_2024_06_03():
    """MS-OP-029 r61, PDF p. 394, and tariff section 40.2.18A. Our own numbers."""
    calls = [
        lambda on: m.miso_virtual_energy(10, 30, 500, on=on, forced_off=True),
        lambda on: m.miso_load_energy(100, 30, 0, 500, on=on, forced_off=True),
        lambda on: m.miso_generator_energy(100, 30, [0] * 12, [500] * 12, on=on, forced_off=True),
    ]
    for call in calls:
        call(date(2024, 6, 3))
        with pytest.raises(ValueError, match="forced-off"):
            call(date(2024, 6, 2))


# ------------------------------------------------------------------ make-whole, our own numbers


def _hour(lmp, mwh=100, offer=30, no_load=500):
    return DayAheadHour(mwh=mwh, lmp=lmp, offer=lambda mw: offer * mw, no_load=no_load)


def test_day_ahead_payment_is_worked_out_over_the_whole_day():
    """MS-OP-029 r61 section B.12, PDF pp. 118-120. Our own numbers.

    100 MWh at a $30 offer and $500 no-load costs $3,500 an hour. At $20 the hour loses $1,500, at
    $40 it makes $500. With a $1,000 start-up the day falls $2,000 short.
    """
    day = m.miso_day_ahead_rsg([_hour(20), _hour(40)], on=TODAY, start_up=1000)
    assert (day.cost, day.value, day.credit) == (8000, 6000, 2000)
    alone = m.miso_day_ahead_rsg([_hour(20)], on=TODAY, start_up=1000)
    assert alone.credit == 2500
    assert m.miso_day_ahead_rsg([_hour(50)], on=TODAY).credit == 0


def test_day_ahead_payment_counts_reserve_cost_and_revenue():
    """MS-OP-029 r61 section B.12, PDF p. 118. Our own numbers: a $1,500 energy loss."""
    result = m.miso_day_ahead_rsg(
        [_hour(20)],
        on=TODAY,
        reserve_cost=100,
        reserve_revenue={"spinning": 300, "short-term": 50},
    )
    assert result.credit == 1500 + 100 - 350
    with pytest.raises(ValueError, match="secondary"):
        m.miso_day_ahead_rsg([_hour(20)], on=TODAY, reserve_revenue={"secondary": 1})


def _run(hours, lmp, **changes):
    unit = {"rt_mw": 120, "lmp": lmp, "offer": lambda mw: 30 * mw, "no_load": 600}
    return [CommittedInterval(**{**unit, **changes})] * (12 * hours)


def test_real_time_payment_is_worked_out_per_commitment_period():
    """MS-OP-029 r61 section D.15, PDF pp. 315-316. Our own numbers.

    120 MW at a $30 offer and $600 no-load costs $4,200 an hour. At $20 it earns $2,400, at $50
    $6,000. Two periods pay $1,800 and $0. Pooled, as the day-ahead rule does, they would pay $0.
    """
    first = m.miso_real_time_rsg(_run(1, 20), on=TODAY)
    second = m.miso_real_time_rsg(_run(1, 50), on=TODAY)
    assert first.cost == pytest.approx(4200)
    assert first.value == pytest.approx(2400)
    assert first.credit == pytest.approx(1800)
    assert second.credit == 0
    assert m.miso_real_time_rsg(_run(1, 20) + _run(1, 50), on=TODAY).credit == 0


def test_real_time_payment_with_the_cheaper_offer_of_each_hour():
    """MS-OP-031 r51, PDF p. 63: the minimum of the hourly costs on two offers. Our own numbers.

    120 MW for two hours at $20, $600 no-load. The As-Committed Offer is $30 then $40, the
    As-Dispatched Offer $40 then $30. By hour the cost is $4,200 twice, a $3,600 payment. One run
    per offer costs $9,600 either way, so keeping the smaller credit would pay $4,800.
    """
    low, high = _run(1, 20), _run(1, 20, offer=lambda mw: 40 * mw)
    by_hour = m.miso_real_time_rsg(low + low, on=TODAY)
    assert by_hour.credit == pytest.approx(3600)
    committed = m.miso_real_time_rsg(low + high, on=TODAY)
    dispatched = m.miso_real_time_rsg(high + low, on=TODAY)
    assert min(committed.credit, dispatched.credit) == pytest.approx(4800)


def test_real_time_payment_prorates_part_committed_intervals():
    """MS-OP-031 r51 sections D.7.3 and D.7.4, PDF pp. 55-60. Our own numbers: half the minutes."""
    half = m.miso_real_time_rsg(_run(1, 20, minutes=2.5), on=TODAY, start_up=700)
    assert half.cost == pytest.approx(2100 + 700)
    assert half.value == pytest.approx(1200)
    with pytest.raises(ValueError, match="between 0 and 5"):
        m.miso_real_time_rsg(_run(1, 20, minutes=7.5), on=TODAY)


def test_real_time_payment_leaves_deployed_spinning_reserve_out():
    """MS-OP-031 r51, PDF pp. 55 and 60, and tariff section 40.2.19. Our own numbers."""
    result = m.miso_real_time_rsg(_run(1, 20, spin_deployed_mw=20), on=TODAY)
    assert result.cost == pytest.approx(100 * 30 + 600)
    assert result.value == pytest.approx(100 * 20)


def test_real_time_payment_counts_other_revenue_by_name():
    """MS-OP-029 r61, PDF p. 314. Our own numbers: a $1,800 loss."""
    result = m.miso_real_time_rsg(
        _run(1, 20),
        on=TODAY,
        reserve_cost=50,
        other_revenue={"ramp-capability": 100, "regulation-deployment": -20},
    )
    assert result.credit == pytest.approx(1800 + 50 - 80)
    with pytest.raises(ValueError, match="up-ramp"):
        m.miso_real_time_rsg(_run(1, 20), on=TODAY, other_revenue={"up-ramp": 1})


def test_block_cost_refuses_more_than_was_offered():
    """Our own numbers. MISO cannot clear more than the blocks hold, so more is an input error."""
    for cleared in (-1, 61):
        with pytest.raises(ValueError, match="cleared_mwh"):
            m.miso_block_curve_cost([(20, 20), (40, 25)], cleared, on=TODAY)
