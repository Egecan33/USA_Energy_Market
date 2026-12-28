"""SPP settlement formulas: asset energy, the hourly meter profile and the make whole payments.

Every function takes the operating day as `on` and reads its parameters from the dated, cited
table in `usgrid.rules` (`src/usgrid/rules/spp.yaml`). Published SPP examples are reproduced in
`tests/test_usgrid_rules_spp.py`. docs/settlement-rules-spp.md says what is left out.

Signs are SPP's own, the opposite of the `pjm_*` functions in `usgrid.settlement`:

    dollars   positive is a charge to the Market Participant, negative a payment to it
    energy    load is positive, Resource output negative
    reserves  cleared MW are positive

Results are not rounded. SPP rounds each calculated determinant (dollars to 0.01, MWh and MW to
0.001; Settlements Calculation Guide 3.1, Exhibit 2-1, PDF p. 12), so a statement total can
differ by a few cents.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date
from typing import Any

from usgrid.checks import MARKET_TZ, expected_intervals
from usgrid.rules import rule

DAY_AHEAD_MAKE_WHOLE = "spp.uplift.day-ahead-make-whole"
RUC_MAKE_WHOLE = "spp.uplift.ruc-make-whole"


def spp_day_ahead_asset_energy(
    lmp: float, cleared_mwh: float, *, on: date, bilateral_mwh: float = 0.0
) -> float:
    """SPP Day-Ahead Asset Energy Amount for one hour at one Settlement Location, $.

    lmp            day-ahead LMP, $/MWh
    cleared_mwh    cleared MWh: load positive, Resource output negative
    bilateral_mwh  sum of Bilateral Settlement Schedules for Energy, MWh: bought positive,
                   sold negative
    on             operating day

    Positive is a charge, negative a payment. Rule: `spp.energy.day-ahead-asset`.
    """
    rule("spp.energy.day-ahead-asset", on)  # refuses a day the table does not cover
    return lmp * (cleared_mwh - bilateral_mwh)


def spp_real_time_asset_energy(
    lmp: float, meter_mw: float, da_cleared_mwh: float, *, on: date, bilateral_mwh: float = 0.0
) -> float:
    """SPP Real-Time Asset Energy Amount for one five-minute Dispatch Interval, $.

    lmp             real-time LMP in the interval, $/MWh
    meter_mw        billable meter in the interval, MW: load positive, Resource output negative
    da_cleared_mwh  day-ahead cleared MWh of the hour, same sign, used as MW in each interval
    bilateral_mwh   sum of real-time Bilateral Settlement Schedules for the hour, MWh: bought
                    positive, sold negative
    on              operating day

    SPP settles each interval by itself. An hour is the sum of its twelve amounts, so do not
    pass an hourly average. Positive is a charge, negative a payment.
    Rule: `spp.energy.real-time-asset`.
    """
    n = rule("spp.energy.real-time-asset", on).params["intervals_per_hour"]
    return lmp * (meter_mw - da_cleared_mwh - bilateral_mwh) / n


def spp_profile_hourly_meter(
    meter_mwh: float, state_estimator_mw: Sequence[float], *, on: date
) -> tuple[float, ...]:
    """Spread an hourly meter reading over the hour's Dispatch Intervals, MW.

    meter_mwh           submitted reading for the hour, MWh: load positive, output negative
    state_estimator_mw  State Estimator (or telemetered) MW in each of the twelve intervals
    on                  operating day

    The gap between the reading and the estimate goes to the intervals in proportion to the
    absolute estimate, or evenly when every estimate is zero. The results average to the
    reading. For participants registered for hourly metering; demand response gross-up and
    top-down losses are left out. Rule: `spp.energy.hourly-meter-profile`.
    """
    n = rule("spp.energy.hourly-meter-profile", on).params["intervals_per_hour"]
    if len(state_estimator_mw) != n:
        raise ValueError(f"SPP has {n} Dispatch Intervals per hour; got {len(state_estimator_mw)}")
    gap = meter_mwh - sum(state_estimator_mw) / n
    total = sum(abs(e) for e in state_estimator_mw)
    return tuple(e + gap * (abs(e) / total if total else 1 / n) * n for e in state_estimator_mw)


@dataclass(frozen=True)
class SppReserve:
    """One reserve product a Resource cleared.

    mw, offer, mcp   cleared MW, its offer and its clearing price, $/MW for an hour
    da_mw, da_offer  the day-ahead award and offer, for the RUC payment only
    """

    mw: float
    offer: float
    mcp: float
    da_mw: float = 0.0
    da_offer: float = 0.0


@dataclass(frozen=True)
class SppDayAheadHour:
    """One hour of a day-ahead make whole payment eligibility period.

    energy_mwh     cleared energy, MWh, negative for output
    lmp            day-ahead LMP, $/MWh
    energy_cost    cost of that energy on the day-ahead Energy Offer Curve, $
    no_load        No-Load Offer, $
    reserves       cleared reserves by product; the products allowed are in the rule
    other_cost     potential regulation mileage and product substitution costs, $
    other_amounts  ramp, uncertainty and mileage amounts, $ in SPP's sign (payment negative)
    eligible       False for an hour SPP did not commit, such as one in Self status
    """

    energy_mwh: float
    lmp: float
    energy_cost: float
    no_load: float = 0.0
    reserves: Mapping[str, SppReserve] = field(default_factory=dict)
    other_cost: float = 0.0
    other_amounts: float = 0.0
    eligible: bool = True


@dataclass(frozen=True)
class SppRucInterval:
    """One five-minute Dispatch Interval of a RUC make whole payment eligibility period.

    meter_mw        metered output, MW, negative
    lmp             real-time LMP, $/MWh
    energy_cost     cost of the metered output on the real-time Energy Offer Curve, $/h
    no_load         real-time No-Load Offer, $/h
    da_mw           day-ahead cleared energy, MW, negative
    da_energy_cost  day-ahead offer cost of the lesser of metered and cleared output, $/h
    da_no_load      day-ahead No-Load Offer, $/h
    reserves        cleared reserves by product, with any day-ahead award
    other_cost      potential regulation mileage costs, $ for the interval
    other_amounts   out-of-merit energy, regulation adjustment, ramp, uncertainty and mileage
                    amounts, $ for the interval in SPP's sign (payment negative)
    disallowed      energy cost SPP disallows for uninstructed deviation, Manual control mode
                    or a raised minimum limit, $ for the interval
    eligible        False for an interval without a RUC commitment
    """

    meter_mw: float
    lmp: float
    energy_cost: float
    no_load: float = 0.0
    da_mw: float = 0.0
    da_energy_cost: float = 0.0
    da_no_load: float = 0.0
    reserves: Mapping[str, SppReserve] = field(default_factory=dict)
    other_cost: float = 0.0
    other_amounts: float = 0.0
    disallowed: float = 0.0
    eligible: bool = True


@dataclass(frozen=True)
class SppMakeWhole:
    """What a make whole payment is made of, $. Revenue is negative, as SPP signs it."""

    commitment_cost: float
    cost: float
    revenue: float

    @property
    def amount(self) -> float:
        """The statement amount: negative is paid to the Market Participant, never positive."""
        return min(0.0, -(self.commitment_cost + self.cost + self.revenue))


def _check_period(count: int, params: Mapping[str, Any], on: date) -> None:
    """Refuse part hours and anything longer than the day. SPP runs on Central Prevailing Time
    (Protocols 121, PDF p. 52), so a day has 23 or 25 hours when the clocks change."""
    n = params["intervals_per_hour"]
    day_hours = expected_intervals(on, MARKET_TZ["spp"], 60)
    if not count or count % n or count > day_hours * n:
        raise ValueError(
            f"an SPP eligibility period is whole hours of one Operating Day, {n} interval(s) "
            f"each; {on} has {day_hours} hours; got {count}"
        )


def _check_resource(mw: float, reserves: Mapping[str, SppReserve], allowed: Sequence[str]) -> None:
    if mw > 0:
        raise ValueError(
            f"Resource output is negative in SPP's sign; got {mw}. Storage charging is not covered"
        )
    unknown = set(reserves) - set(allowed)
    if unknown:
        raise ValueError(
            f"no offer-based SPP reserve called {', '.join(sorted(unknown))}; the rule has "
            f"{', '.join(allowed)}"
        )


def spp_day_ahead_make_whole(
    hours: Sequence[SppDayAheadHour], *, on: date, commitment_cost: float = 0.0
) -> SppMakeWhole:
    """SPP Day-Ahead Make Whole Payment for one Resource and eligibility period.

    hours            every hour of the period. A commitment that crosses midnight has one period
                     per Operating Day, and profit in one does not offset a loss in the other
    commitment_cost  eligible start-up share (`spp_day_ahead_start_up_split`), transition cost
                     and start-up carried over from RUC, less the self-commitment cost SPP's
                     commitment avoided, $
    on               operating day

    Eligibility is not tested here. Rule: `spp.uplift.day-ahead-make-whole`.
    """
    params = rule(DAY_AHEAD_MAKE_WHOLE, on).params
    _check_period(len(hours), params, on)
    cost = revenue = 0.0
    for h in hours:
        _check_resource(h.energy_mwh, h.reserves, params["reserve_products"])
        if not h.eligible:
            continue
        awards = h.reserves.values()
        cost += h.no_load + h.energy_cost + sum(r.mw * r.offer for r in awards) + h.other_cost
        revenue += h.lmp * h.energy_mwh - sum(r.mw * r.mcp for r in awards) + h.other_amounts
    return SppMakeWhole(commitment_cost=commitment_cost, cost=cost, revenue=revenue)


def spp_ruc_make_whole(
    intervals: Sequence[SppRucInterval], *, on: date, commitment_cost: float = 0.0
) -> SppMakeWhole:
    """SPP RUC Make Whole Payment for one Resource and eligibility period.

    intervals        every Dispatch Interval of the period, twelve per hour
    commitment_cost  eligible start-up share (`spp_ruc_start_up_split`) and transition cost, less
                     the self-commitment cost SPP's commitment avoided, $
    on               operating day

    Cost and revenue count only what is above the day-ahead position. A cancelled start and
    eligibility are not covered. Rule: `spp.uplift.ruc-make-whole`.
    """
    params = rule(RUC_MAKE_WHOLE, on).params
    _check_period(len(intervals), params, on)
    n = params["intervals_per_hour"]
    cost = revenue = 0.0
    for i in intervals:
        _check_resource(max(i.meter_mw, i.da_mw), i.reserves, params["reserve_products"])
        if not i.eligible:
            continue
        awards = i.reserves.values()
        hourly_cost = (
            (i.no_load - i.da_no_load)
            + (i.energy_cost - i.da_energy_cost)
            + sum(r.mw * r.offer - min(r.mw, r.da_mw) * r.da_offer for r in awards)
        )
        # SPP also caps the credited MW at the metered MW, which matters only for withdrawals.
        hourly_revenue = i.lmp * min(0.0, i.meter_mw - i.da_mw) - sum(
            max(0.0, r.mw - r.da_mw) * r.mcp for r in awards
        )
        cost += hourly_cost / n + i.other_cost - i.disallowed
        revenue += hourly_revenue / n + i.other_amounts
    return SppMakeWhole(commitment_cost=commitment_cost, cost=cost, revenue=revenue)


def _start_up_split(
    rule_id: str, start_up: float, min_run_minutes: int, periods: int, on: date
) -> tuple[float, float]:
    params = rule(rule_id, on).params
    n = params["intervals_per_hour"]
    if min_run_minutes < 0 or periods < 1:
        raise ValueError("the minimum run cannot be negative and the period needs an interval")
    divisor, rest = divmod(min_run_minutes, 60 // n)
    if rest and params["start_up_rounding"] == "up":
        divisor += 1
    divisor = min(divisor, params["start_up_max_hours"] * n)
    if periods >= divisor:
        return start_up, 0.0
    share = start_up * periods / divisor
    return share, start_up - share


def spp_day_ahead_start_up_split(
    start_up: float, min_run_minutes: int, hours: int, *, on: date
) -> tuple[float, float]:
    """Start-up cost in this day-ahead eligibility period, and the rest carried forward, $.

    start_up         eligible Start-Up Offer, $
    min_run_minutes  Minimum Run Time, whole minutes; SPP rounds it up to an hour, 24 at most
    hours            participating hours of the period
    on               operating day of the period

    The rest belongs to the adjacent period of the next Operating Day.
    Rule: `spp.uplift.day-ahead-make-whole`.
    """
    return _start_up_split(DAY_AHEAD_MAKE_WHOLE, start_up, min_run_minutes, hours, on)


def spp_ruc_start_up_split(
    start_up: float, min_run_minutes: int, intervals: int, *, on: date
) -> tuple[float, float]:
    """Start-up cost in this RUC eligibility period, and the rest carried forward, $.

    start_up         eligible Start-Up Offer, $
    min_run_minutes  minutes of RUC commitment within the Minimum Run Time; SPP rounds them down
                     to a five-minute interval, 288 intervals at most
    intervals        participating Dispatch Intervals of the period
    on               operating day of the period

    The rest belongs to the adjacent period that follows, day-ahead or RUC.
    Rule: `spp.uplift.ruc-make-whole`.
    """
    return _start_up_split(RUC_MAKE_WHOLE, start_up, min_run_minutes, intervals, on)
