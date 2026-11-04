"""Worked examples from the US Regional Markets Field Guide (as_of 2026-11-01)."""

import pytest

from usgrid import settlement as s


def test_two_settlement_load_example():
    # 100 MWh cleared at $50, 125 MWh consumed with real time at $48: $5,000 + $1,200.
    assert s.two_settlement(100, 50, 125, 48) == 6200


def test_two_node_congestion_example():
    # B is the reference bus (lambda = 80); the A->B line binds with mu = 50, phi_A = 1.
    assert s.nodal_price(80, [1.0], [50.0]) == 30
    assert s.nodal_price(80, [0.0], [50.0]) == 80
    load_pays, gen_a, gen_b = 1400 * 80, 1000 * 30, 400 * 80
    rent = s.congestion_rent([1000], [50])
    assert load_pays - gen_a - gen_b == rent == 50_000
    assert s.ftr_payout(1000, source_congestion=-50, sink_congestion=0) == 50_000


def test_pjm_capacity_parameters():
    assert round(s.ucap_price(256.75, 0.79), 2) == 325.00
    assert round(s.ucap_price(256.75, 0.76), 2) == 337.83
    assert round(s.vrr_curve_max(776.14, 450.45), 2) == 554.72
    assert round(s.reliability_requirement(165_953.5, 0.200, 0.7834)) == 156_013
    assert round(s.reliability_requirement(171_915.5, 0.204, 0.7668)) == 158_712


def test_capacity_cost_per_mwh():
    assert round(325 * 365 * 0.9401) == 111_519
    assert round(s.capacity_cost_per_mwh(325, 0.9401, 0.60), 2) == 21.22
    assert round(s.capacity_cost_per_mwh(325, 0.9401, 0.90), 2) == 14.15
    assert round(s.capacity_cost_per_mwh(337.83, 0.9232, 0.60), 2) == 21.66


def test_unit_conversion_and_hub():
    assert s.kw_month_to_mw_day(1) == pytest.approx(32.88, abs=0.005)
    assert s.hub_price({"a": 30, "b": 80}, {"a": 1, "b": 3}) == 67.5
    with pytest.raises(ValueError):
        s.hub_price({"a": 1}, {"a": 0})
