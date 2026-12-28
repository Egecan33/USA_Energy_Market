"""ERCOT's published settlement examples, reproduced from the dated rule table.

Page numbers are PDF pages of two ERCOT training decks, both opened on 2026-12-28:
DAM = 2026_11 Day-Ahead Market Energy Settlement, RTM = 2026_11 Real-Time Market Energy
Settlement. URLs are in src/usgrid/rules/ercot.yaml with the rule each deck supports.
"""

from datetime import date

import pytest

from usgrid import rules
from usgrid import settlement_ercot as e
from usgrid.settlement_ercot import CommittedHour, ErcotPosition

DAY = date(2026, 11, 17)
ENERGY_DA = "ercot.energy.day-ahead"
HUB = "ercot.energy.real-time-hub"
LOAD_ZONE = "ercot.energy.real-time-load-zone"
RESOURCE_NODE = "ercot.energy.real-time-resource-node"
MAKE_WHOLE = "ercot.uplift.day-ahead-make-whole-payment"


# ------------------------------------------------------------------ the table


def test_every_version_is_cited_and_verified():
    table = {k: v for k, v in rules.load_rules().items() if k.startswith("ercot.")}
    assert set(table) == {ENERGY_DA, HUB, LOAD_ZONE, RESOURCE_NODE, MAKE_WHOLE}
    for versions in table.values():
        for v in versions:
            assert v.market == "ercot" and v.status == "verified"
            assert v.source.section and v.source.pages and v.source.revision
            assert v.source.url.startswith("https://www.ercot.com/files/docs/")
            assert v.source.opened >= v.source.revision_date


def test_days_before_rtc_go_live_are_refused():
    """The oldest text opened is the protocols of December 5, 2025, the RTC+B go-live day."""
    before, after = date(2025, 12, 4), date(2025, 12, 5)
    assert e.ercot_day_ahead_energy(30, on=after, sale_mw=1) == -30
    with pytest.raises(rules.NoRuleInForce, match="2025-12-04"):
        e.ercot_day_ahead_energy(30, on=before, sale_mw=1)
    with pytest.raises(rules.NoRuleInForce):
        e.ercot_real_time_hub(30, ErcotPosition(), on=before)
    with pytest.raises(rules.NoRuleInForce):
        e.ercot_real_time_load_zone(30, 30, ErcotPosition(), on=before)
    with pytest.raises(rules.NoRuleInForce):
        e.ercot_real_time_resource_node(30, ErcotPosition(), on=before)
    with pytest.raises(rules.NoRuleInForce):
        e.ercot_day_ahead_guaranteed_amount([], on=before, start_up_offer=0, start_up_cap=0)
    with pytest.raises(rules.NoRuleInForce):
        e.ercot_day_ahead_make_whole_payment(0, [1], on=before, energy_revenue=0)


# ------------------------------------------------------------------ day-ahead energy


@pytest.mark.parametrize(("mw", "price", "amount"), [(68, 40, 2720), (75, 35, 2625)])
def test_day_ahead_purchase(mw, price, amount):
    """DAM p. 13 (load zone) and p. 15 (example 1, hub)."""
    assert e.ercot_day_ahead_energy(price, on=DAY, purchase_mw=mw) == amount


def test_day_ahead_sale():
    """DAM p. 18 (resource node) and p. 20 (example 2, two hours at a hub)."""
    assert e.ercot_day_ahead_energy(30, on=DAY, sale_mw=100) == -3000
    hours = [e.ercot_day_ahead_energy(p, on=DAY, sale_mw=135) for p in (35, 38)]
    assert hours == [-4725, -5130]
    assert sum(hours) == -9855


# ------------------------------------------------------------------ real-time imbalance


def test_real_time_hub():
    """RTM p. 29, and p. 31 (example 1)."""
    owed = ErcotPosition(day_ahead_purchase=128, day_ahead_sale=80)
    assert e.ercot_real_time_hub(41, owed, on=DAY) == -492
    owing = ErcotPosition(day_ahead_purchase=20, trade_sale=40)
    assert e.ercot_real_time_hub(35, owing, on=DAY) == 175


def test_real_time_load_zone():
    """RTM p. 33, and p. 35 (example 2)."""
    short = ErcotPosition(day_ahead_purchase=120, trade_purchase=200)
    assert e.ercot_real_time_load_zone(90, 91, short, on=DAY, load_mwh=100) == 1900
    long = ErcotPosition(day_ahead_purchase=60, trade_sale=20)
    assert e.ercot_real_time_load_zone(51, 50, long, on=DAY, load_mwh=8) == -110


def test_real_time_resource_node():
    """RTM pp. 43-44 (half-owned generator), and p. 48 (example 3, generator and storage)."""
    revenue = 0.5 * 31 * 150
    assert revenue == 2325
    oversold = ErcotPosition(day_ahead_sale=200, trade_sale=200)
    amount = e.ercot_real_time_resource_node(30, oversold, on=DAY, resource_revenue=revenue)
    assert amount == 675

    amount = e.ercot_real_time_resource_node(
        25,
        ErcotPosition(day_ahead_sale=80),
        on=DAY,
        resource_revenue=1040,
        wholesale_storage_load=-405,
    )
    assert amount == -135


def test_terms_the_slides_leave_out_follow_the_protocol_signs():
    """Protocols 6.6.3.1 to 6.6.3.3. No published example has these terms."""
    sink = ErcotPosition(self_schedule_sink=40)
    source = ErcotPosition(self_schedule_source=40)
    assert e.ercot_real_time_hub(10, sink, on=DAY) == -100
    assert e.ercot_real_time_hub(10, source, on=DAY) == 100
    flat = ErcotPosition()
    zone = e.ercot_real_time_load_zone
    # storage charging inside metered load is settled at the resource node instead
    assert zone(10, 20, flat, on=DAY, load_mwh=5, storage_charging_mwh=5) == 0
    assert zone(10, 20, flat, on=DAY, settlement_only_generation_mwh=5) == -100
    node = e.ercot_real_time_resource_node
    assert node(10, flat, on=DAY, other_storage_load=-50) == 50


# ------------------------------------------------------------------ day-ahead make-whole


def test_guaranteed_amount():
    """DAM p. 35: start-up under its cap, minimum energy held to $10, incremental to $12."""
    hour = CommittedHour(
        award_mw=55,
        low_sustained_limit=45,
        minimum_energy_offer=15,
        minimum_energy_cap=10,
        incremental_cost=min(20, 12),
    )
    amount = e.ercot_day_ahead_guaranteed_amount(
        [hour] * 10, on=DAY, start_up_offer=3000, start_up_cap=3500
    )
    assert amount == 8700


@pytest.mark.parametrize(
    ("energy_revenue", "hourly"),
    [
        (5000, -300),  # DAM p. 36, printed there as $300 although its formula gives -$300
        (9000, 0),  # DAM p. 37, revenue above the guaranteed amount
    ],
)
def test_make_whole_payment_per_hour(energy_revenue, hourly):
    payments = e.ercot_day_ahead_make_whole_payment(
        8700, [55] * 10, on=DAY, energy_revenue=energy_revenue, ancillary_service_revenue=700
    )
    assert payments == pytest.approx([hourly] * 10)


def test_make_whole_payment_example_4():
    """DAM p. 40: $2,000 short over four hours, -$500 in hour 20."""
    payments = e.ercot_day_ahead_make_whole_payment(
        10000, [100] * 4, on=DAY, energy_revenue=7600, ancillary_service_revenue=400
    )
    assert payments == [-500] * 4


def test_make_whole_payment_follows_the_award():
    """Protocols 4.6.2.3.1(5): each hour gets its share of the period's MW."""
    payments = e.ercot_day_ahead_make_whole_payment(1000, [100, 300], on=DAY, energy_revenue=0)
    assert payments == [-250, -750]
    with pytest.raises(ValueError, match="positive day-ahead award"):
        e.ercot_day_ahead_make_whole_payment(1000, [0, 0], on=DAY, energy_revenue=0)
