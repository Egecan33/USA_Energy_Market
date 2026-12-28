"""SPP's dated rules, and the published SPP examples each one reproduces.

Page numbers are PDF page numbers. Every URL was opened on 2026-12-28 and is in
src/usgrid/rules/spp.yaml with the rule it supports. "Appendix F" is that of the Integrated
Marketplace Protocols 11.1, 2012-08-31, SPP's last edition we found with worked settlements. SPP
prints a payment to the Market Participant as a negative number, and so do the functions.
"""

from datetime import date, timedelta

import pytest

from usgrid import rules
from usgrid import settlement_spp as s
from usgrid.settlement_spp import SppDayAheadHour as Hour
from usgrid.settlement_spp import SppReserve as Reserve
from usgrid.settlement_spp import SppRucInterval as Interval

DA_ENERGY = "spp.energy.day-ahead-asset"
RT_ENERGY = "spp.energy.real-time-asset"
PROFILE = "spp.energy.hourly-meter-profile"
DA_MWP = "spp.uplift.day-ahead-make-whole"
RUC_MWP = "spp.uplift.ruc-make-whole"
ALL = (DA_ENERGY, RT_ENERGY, PROFILE, DA_MWP, RUC_MWP)

EXPANSION = date(2026, 4, 1)
BEFORE = date(2026, 3, 31)  # the last day under Protocols 116
AFTER = date(2026, 12, 28)
both_periods = pytest.mark.parametrize("on", [BEFORE, AFTER])

# Appendix F uses one Resource for every make whole scenario: single-block offers, $/MW.
ENERGY_OFFER, NO_LOAD = 25, 500
OFFERS = {"regulation-up": 20, "regulation-down": 15, "spinning": 10}


# ------------------------------------------------------------------ the table


def test_every_version_is_cited_and_verified():
    table = {k: v for k, v in rules.load_rules().items() if k.startswith("spp.")}
    assert set(table) == set(ALL)
    for versions in table.values():
        for v in versions:
            assert v.market == "spp" and v.status == "verified"
            assert v.name and v.formula and v.units and v.sign
            assert v.source.section and v.source.pages and v.source.revision
            assert v.source.url.startswith("https://www.spp.org/")
            assert v.source.opened >= v.source.revision_date
            assert all(e.url.startswith("https://www.spp.org/") for e in v.examples)


@pytest.mark.parametrize("rule_id", ALL)
def test_the_rto_expansion_starts_a_new_version_everywhere(rule_id):
    old, new = rules.versions(rule_id)
    assert (old.effective_to, new.effective_from) == (BEFORE, EXPANSION)
    assert new.effective_to is None and new.from_basis == "rule-change"
    assert old.params == new.params  # the area became an index; the arithmetic stayed


def test_days_the_table_does_not_cover_are_refused():
    """Energy starts at the market launch, make whole payments at the oldest text compared."""
    launch, oldest = date(2014, 3, 1), date(2026, 1, 23)
    assert rules.rule(DA_ENERGY, on=launch).from_basis == "rule-change"
    assert rules.rule(RUC_MWP, on=oldest).from_basis == "earliest-source"
    day = timedelta(days=1)
    with pytest.raises(rules.NoRuleInForce):
        s.spp_day_ahead_asset_energy(30, 100, on=launch - day)
    with pytest.raises(rules.NoRuleInForce):
        s.spp_real_time_asset_energy(30, 100, 100, on=launch - day)
    with pytest.raises(rules.NoRuleInForce):
        s.spp_profile_hourly_meter(-80, [0] * 12, on=launch - day)
    with pytest.raises(rules.NoRuleInForce):
        s.spp_day_ahead_make_whole([da_hour(100)], on=oldest - day)
    with pytest.raises(rules.NoRuleInForce):
        s.spp_ruc_make_whole([ruc_interval(100, PRICES_25)] * 12, on=oldest - day)


# ------------------------------------------------------------------ asset energy


@both_periods
@pytest.mark.parametrize(
    ("lmp", "cleared", "bilateral", "published"),
    [
        (50, 90, 0, 4500),  # AO_U, load at L3
        (25, -500, -300 + -101, -2475),  # AO_U, Resource at G3, sells to AO_X and AO_V
        (30, 475, 100, 11_250),  # AO_V, load at L4, buys from AO_X
    ],
)
def test_day_ahead_asset_energy(on, lmp, cleared, bilateral, published):
    """Appendix F, section 3.1.1, pp. 612-614: every asset energy line."""
    amount = s.spp_day_ahead_asset_energy(lmp, cleared, on=on, bilateral_mwh=bilateral)
    assert amount == published


@both_periods
@pytest.mark.parametrize(
    ("lmp", "meter", "cleared", "bilateral", "published"),
    [
        (50, -100, -500, 400, 0),  # AO_Y, Resource at G6, buys back 400 MW from AO_X
        (55, 350, 335, 0, 68.75),  # AO_Y, load at L6
        (65, 747, 750, 0, -16.25),  # AO_Z, load at L7
    ],
)
def test_real_time_asset_energy(on, lmp, meter, cleared, bilateral, published):
    """Appendix F, section 3.1.2, pp. 617 and 620-621: every asset energy line, one interval."""
    amount = s.spp_real_time_asset_energy(lmp, meter, cleared, on=on, bilateral_mwh=bilateral)
    assert amount == pytest.approx(published)


def test_an_hourly_average_gives_the_wrong_real_time_amount():
    """Our own numbers: a load 12 MW over its schedule only while the price is $120."""
    meter = [112] * 6 + [100] * 6
    lmp = [120] * 6 + [20] * 6
    settled = sum(
        s.spp_real_time_asset_energy(p, q, 100, on=AFTER) for p, q in zip(lmp, meter, strict=True)
    )
    averaged = 12 * s.spp_real_time_asset_energy(sum(lmp) / 12, sum(meter) / 12, 100, on=AFTER)
    assert settled == pytest.approx(720)
    assert averaged == pytest.approx(420)


# ------------------------------------------------------------------ hourly meter profile


@both_periods
def test_hourly_meter_profile(on):
    """Settlements Calculation Guide 3.1, Exhibit 2-3, p. 293; same table in Protocols 116,
    Exhibit 4-23, p. 507: a Resource that submits -80 MWh for the hour."""
    estimate = [10, 5, 0, -50, -60, -70, -80, -90, -100, -110, -120, -130]
    published = [8, 4, 0, -60, -72, -84, -96, -108, -120, -132, -144, -156]
    profile = s.spp_profile_hourly_meter(-80, estimate, on=on)
    assert profile == pytest.approx(published)
    assert sum(profile) / 12 == pytest.approx(-80)


def test_profile_is_flat_when_the_estimate_is_zero():
    """Guide 3.1, p. 298: the share is 1/12 when no State Estimator value is non-zero."""
    assert s.spp_profile_hourly_meter(-60, [0] * 12, on=AFTER) == pytest.approx([-60] * 12)


def test_profile_needs_twelve_intervals():
    with pytest.raises(ValueError, match="12 Dispatch Intervals"):
        s.spp_profile_hourly_meter(-80, [-80], on=AFTER)


# ------------------------------------------------------------------ start-up split


@both_periods
def test_start_up_is_split_at_midnight(on):
    """Protocols 23, 2014-12-04, pp. 271-272 and 386: committed 10 PM to 8 AM, 10-hour minimum
    run. Day-ahead $1,000 an hour, RUC $100 an interval, two hours before midnight."""
    assert s.spp_day_ahead_start_up_split(10_000, 600, 2, on=on) == (2000, 8000)
    assert s.spp_ruc_start_up_split(12_000, 600, 24, on=on) == (2400, 9600)


def test_start_up_rounding_and_the_24_hour_cap():
    """Our own numbers on the wording of Guide 3.1, pp. 99-100 and 349-350."""
    # 150 minutes: three hours day-ahead, thirty intervals in RUC.
    assert s.spp_day_ahead_start_up_split(3000, 150, 1, on=AFTER) == (1000, 2000)
    assert s.spp_ruc_start_up_split(3000, 150, 12, on=AFTER) == (1200, 1800)
    # 154 minutes is still thirty intervals. 48 hours counts as 24.
    assert s.spp_ruc_start_up_split(3000, 154, 12, on=AFTER) == (1200, 1800)
    assert s.spp_day_ahead_start_up_split(2400, 48 * 60, 6, on=AFTER) == (600, 1800)
    # A period as long as the divisor takes everything, also with no minimum run.
    assert s.spp_day_ahead_start_up_split(3000, 150, 3, on=AFTER) == (3000, 0)
    assert s.spp_ruc_start_up_split(3000, 0, 12, on=AFTER) == (3000, 0)
    with pytest.raises(ValueError, match="needs an interval"):
        s.spp_day_ahead_start_up_split(3000, 150, 0, on=AFTER)


# ------------------------------------------------------------------ day-ahead make whole


def da_hour(output, lmp=25, mcp=(20, 15, 10), eligible=True):
    """An hour of the Appendix F Resource: 20 MW RegUp, 15 MW RegDn and 10 MW spin every hour."""
    awards = zip(OFFERS.items(), (20, 15, 10), mcp, strict=True)
    return Hour(
        energy_mwh=-output,
        lmp=lmp,
        energy_cost=output * ENERGY_OFFER,
        no_load=NO_LOAD,
        reserves={name: Reserve(mw, offer, price) for (name, offer), mw, price in awards},
        eligible=eligible,
    )


@both_periods
def test_day_ahead_make_whole_scenario_1(on):
    """Appendix F, section 3.6.1, p. 660: seven hours, full start-up and two transitions."""
    hours = [da_hour(mw) for mw in (100, 100, 200, 200, 300, 300, 300)]
    start_up, carried = s.spp_day_ahead_start_up_split(10_000, 4 * 60, len(hours), on=on)
    result = s.spp_day_ahead_make_whole(hours, on=on, commitment_cost=start_up + 2000 + 1000)
    assert carried == 0
    assert result.commitment_cost + result.cost == 59_075  # the hourly cost column added up
    assert result.revenue == -42_575
    assert result.amount == -16_500


@both_periods
def test_day_ahead_make_whole_scenario_2(on):
    """Appendix F, section 3.6.1, p. 661: two Market hours between Self hours, no start-up."""
    hours = [da_hour(100, eligible=hour in (18, 19)) for hour in range(14, 24)]
    result = s.spp_day_ahead_make_whole(hours, on=on)
    assert (result.cost, result.revenue) == (2 * 3725, -2 * 3225)
    assert result.amount == -1000


@both_periods
def test_day_ahead_make_whole_scenario_3(on):
    """Appendix F, section 3.6.1, p. 662: a commitment across midnight, then a second one.

    Profit after midnight does not reduce the payment for the hours before it.
    """
    low = da_hour(100, lmp=40, mcp=(30, 20, 10))
    high = da_hour(100, lmp=50, mcp=(40, 30, 25))
    before_midnight, carried = s.spp_day_ahead_start_up_split(10_000, 4 * 60, 2, on=on)
    assert (before_midnight, carried) == (5000, 5000)

    first = s.spp_day_ahead_make_whole([low] * 2, on=on, commitment_cost=before_midnight)
    second = s.spp_day_ahead_make_whole([high] * 3, on=on, commitment_cost=carried)
    third = s.spp_day_ahead_make_whole([low] * 2 + [high] * 3, on=on, commitment_cost=10_000)
    assert first.amount == -2450
    assert second.commitment_cost + second.cost + second.revenue == -3325
    assert third.commitment_cost + third.cost + third.revenue == -875
    assert second.amount == third.amount == 0


# ------------------------------------------------------------------ RUC make whole

# LMP, then RegUp, RegDn and spin clearing prices, as Appendix F moves them together.
PRICES_20 = (20, 15, 10, 5)
PRICES_25 = (25, 20, 15, 10)
PRICES_35 = (35, 30, 25, 20)


def ruc_interval(output, prices, da_output=0, da_no_load=0, no_load=NO_LOAD, **amounts):
    """An interval of the Appendix F Resource: 25 MW RegUp, 20 MW RegDn and 15 MW spin.

    A day-ahead position, where there is one, has 20, 15 and 10 MW of the same products.
    """
    lmp, *mcp = prices
    da_awards = (20, 15, 10) if da_output else (0, 0, 0)
    awards = zip(OFFERS.items(), (25, 20, 15), mcp, da_awards, strict=True)
    return Interval(
        meter_mw=-output,
        lmp=lmp,
        energy_cost=output * ENERGY_OFFER,
        no_load=no_load,
        da_mw=-da_output,
        da_energy_cost=min(output, da_output) * ENERGY_OFFER,
        da_no_load=da_no_load,
        reserves={
            name: Reserve(mw, offer, price, da_mw=da_mw, da_offer=offer)
            for (name, offer), mw, price, da_mw in awards
        },
        **amounts,
    )


@both_periods
def test_ruc_make_whole_scenario_1(on):
    """Appendix F, section 3.6.2, pp. 663-664: RUC moves a unit from 100 MW to 150 MW.

    Only the 50 MW and the 5 MW of each reserve above the day-ahead position count.
    """
    more = {"da_output": 100, "da_no_load": 500, "no_load": 750}
    intervals = [ruc_interval(150, p, **more) for p in [PRICES_25] * 6 + [PRICES_35] * 6]
    result = s.spp_ruc_make_whole(intervals, on=on, commitment_cost=2000)  # transition cost
    assert result.cost == pytest.approx(12 * 143.75)
    assert result.amount == pytest.approx(-1925)


@both_periods
def test_ruc_make_whole_scenario_3(on):
    """Appendix F, section 3.6.2, pp. 666-667: one RUC hour next to a day-ahead commitment, so no
    start-up. Prices move inside the hour. SPP prints $633, and 633.33 as the running total."""
    prices = [PRICES_20] * 2 + [PRICES_35, PRICES_25] + [PRICES_20] * 2 + [PRICES_25] * 6
    result = s.spp_ruc_make_whole([ruc_interval(100, p) for p in prices], on=on)
    assert result.amount == pytest.approx(-633.33, abs=0.005)


@both_periods
def test_ruc_make_whole_scenario_5(on):
    """Appendix F, section 3.6.2, pp. 670-671: two hours with start-up, regulation adjustments of
    -$50 and +$50 an interval, then out-of-merit payments of $100 an interval."""
    intervals = (
        [ruc_interval(100, PRICES_25, other_amounts=-50)] * 6
        + [ruc_interval(100, PRICES_35, other_amounts=50)] * 6
        + [ruc_interval(100, PRICES_35, other_amounts=-100)] * 6
        + [ruc_interval(100, PRICES_25, other_amounts=-100)] * 6
    )
    start_up, carried = s.spp_ruc_start_up_split(5000, 60, len(intervals), on=on)
    result = s.spp_ruc_make_whole(intervals, on=on, commitment_cost=start_up)
    assert carried == 0
    assert result.amount == pytest.approx(-3200)


# Appendix F, scenario 6: $ disallowed for uninstructed deviation, by interval of the two hours.
DISALLOWED_6 = {
    3: 2.24, 6: 20.95, 8: 14.62, 10: 12.82, 11: 27.04, 12: 24.89, 13: 15.09,
    14: 29.24, 16: 13.53, 17: 39.60, 19: 6.91, 21: 19.71, 23: 13.20,
}  # fmt: skip


@both_periods
def test_ruc_make_whole_scenario_6(on):
    """Appendix F, section 3.6.2, pp. 672-673: two hours, a $10,000 start-up and a one-hour minimum
    run. SPP disallows $239.84 in 13 intervals and pays $9,160.14.

    The printed amounts are rounded to the cent, which leaves our total $0.02 higher.
    """
    prices = [PRICES_25] * 6 + [PRICES_35] * 12 + [PRICES_25] * 6
    intervals = [
        ruc_interval(100, p, disallowed=DISALLOWED_6.get(i, 0.0)) for i, p in enumerate(prices)
    ]
    start_up, carried = s.spp_ruc_start_up_split(10_000, 60, len(intervals), on=on)
    result = s.spp_ruc_make_whole(intervals, on=on, commitment_cost=start_up)
    assert (start_up, carried) == (10_000, 0)
    assert result.cost == pytest.approx(7900 - 239.84)
    assert result.revenue == pytest.approx(-8500)
    assert result.amount == pytest.approx(-9160.14, abs=0.05)


def test_disallowed_cost_and_uncommitted_intervals_lower_the_payment():
    """Our own numbers on Guide 3.1, p. 358: disallowed cost is subtracted interval by interval,
    and an interval without a RUC commitment adds neither cost nor revenue."""
    paid = s.spp_ruc_make_whole([ruc_interval(100, PRICES_20)] * 12, on=AFTER)
    capped = s.spp_ruc_make_whole([ruc_interval(100, PRICES_20, disallowed=10)] * 12, on=AFTER)
    half = [ruc_interval(100, PRICES_20, eligible=i < 6) for i in range(12)]
    assert capped.amount == pytest.approx(paid.amount + 120)
    assert s.spp_ruc_make_whole(half, on=AFTER).amount == pytest.approx(paid.amount / 2)


def test_output_below_the_day_ahead_schedule_earns_no_ruc_revenue():
    """Our own numbers on Guide 3.1, pp. 366-371: 80 MW against a 100 MW schedule. The energy cost
    nets to zero and the revenue is floored, because asset energy settles the 20 MW shortfall."""
    short = Interval(
        meter_mw=-80, lmp=90, energy_cost=2000, da_mw=-100, da_energy_cost=2000, no_load=120
    )
    result = s.spp_ruc_make_whole([short] * 12, on=AFTER)
    assert (result.cost, result.revenue) == (pytest.approx(120), 0)


# ------------------------------------------------------------------ inputs that are refused


def test_positive_output_is_refused():
    """PJM's sign in an SPP function would turn revenue into a cost."""
    with pytest.raises(ValueError, match="output is negative"):
        s.spp_day_ahead_make_whole([Hour(100, 25, 2500)], on=AFTER)
    with pytest.raises(ValueError, match="output is negative"):
        s.spp_ruc_make_whole([Interval(100, 25, 2500)] * 12, on=AFTER)


def test_a_period_is_whole_hours_of_one_day():
    with pytest.raises(ValueError, match="whole hours of one Operating Day"):
        s.spp_ruc_make_whole([ruc_interval(100, PRICES_25)] * 11, on=AFTER)
    with pytest.raises(ValueError, match="whole hours of one Operating Day"):
        s.spp_day_ahead_make_whole([], on=AFTER)
    with pytest.raises(ValueError, match="whole hours of one Operating Day"):
        s.spp_day_ahead_make_whole([da_hour(100)] * 26, on=AFTER)


@pytest.mark.parametrize(
    ("on", "hours"),
    [(date(2026, 3, 8), 23), (date(2026, 11, 1), 25), (AFTER, 24)],
    ids=["spring clock change", "autumn clock change", "ordinary day"],
)
def test_a_period_is_no_longer_than_its_operating_day(on, hours):
    """Our own numbers. SPP runs on Central Prevailing Time (Protocols 121, p. 52), so intervals of
    a second day would pass unseen on the clock-change days if every day had 24 or 25 hours."""
    s.spp_day_ahead_make_whole([da_hour(100)] * hours, on=on)
    s.spp_ruc_make_whole([ruc_interval(100, PRICES_25)] * 12 * hours, on=on)
    with pytest.raises(ValueError, match=f"has {hours} hours"):
        s.spp_day_ahead_make_whole([da_hour(100)] * (hours + 1), on=on)
    with pytest.raises(ValueError, match=f"has {hours} hours"):
        s.spp_ruc_make_whole([ruc_interval(100, PRICES_25)] * 12 * (hours + 1), on=on)


def test_unknown_reserve_products_are_refused():
    hour = Hour(-100, 25, 2500, reserves={"synchronized": Reserve(10, 5, 5)})
    with pytest.raises(ValueError, match="synchronized"):
        s.spp_day_ahead_make_whole([hour], on=AFTER)
