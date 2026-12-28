"""MISO settlement formulas, each read from the dated, cited table in `usgrid.rules`.

Every function takes the operating day as `on` and refuses a day the table does not cover. The
rules are in `rules/miso.yaml`. docs/settlement-rules-miso.md explains them and says which ones a
published MISO example confirms.

MISO's statements show a charge as a positive amount and a credit as a negative one (BPM-005 r29,
PDF p. 62), the opposite of `usgrid.settlement.EnergySettlement` for a generator. The energy
functions here keep MISO's sign. Make-whole payments come back as positive dollars paid to the
owner. MISO rounds hourly amounts to the cent; these functions do not round.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date

from usgrid.rules import Rule, rule
from usgrid.settlement import MakeWholeCredit


@dataclass(frozen=True)
class MisoEnergy:
    """Dollars for one hour at one node. Positive is a charge to the asset owner."""

    day_ahead: float
    real_time: float

    @property
    def total(self) -> float:
        return self.day_ahead + self.real_time


def _check_forced_off(version: Rule, on: date) -> None:
    if not version.params["forced_off_adjustment"]:
        raise ValueError(f"MISO had no forced-off asset adjustment on {on}")


def miso_virtual_energy(
    mwh: float, p_da: float, p_rt: float, *, on: date, forced_off: bool = False
) -> MisoEnergy:
    r"""A cleared virtual for one hour: $v\,p^{DA}$ day-ahead and $-v\,p^{RT}$ in real time.

    mwh         v, cleared MWh: positive for a demand bid, negative for a supply offer
    p_da, p_rt  hourly day-ahead and real-time LMP at the node, $/MWh
    forced_off  MISO flagged the node as a forced-off asset, from 2024-06-03. The adjustment
                then brings the position back to its day-ahead price, so it nets to zero

    Rule: `miso.energy.virtual-two-settlement`.
    """
    version = rule("miso.energy.virtual-two-settlement", on)
    real_time = -mwh * p_rt
    if forced_off:
        _check_forced_off(version, on)
        real_time += mwh * (p_rt - p_da)
    return MisoEnergy(day_ahead=mwh * p_da, real_time=real_time)


def miso_load_energy(
    da_mwh: float,
    p_da: float,
    meter_mwh: float,
    p_rt: float,
    *,
    on: date,
    da_net_sold: float = 0.0,
    rt_net_sold: float = 0.0,
    demand_response_mwh: float = 0.0,
    forced_off: bool = False,
    ordered_reduction_mwh: float = 0.0,
) -> MisoEnergy:
    r"""Load at one node for one hour: $q^{DA} p^{DA}$ and $(q^{RT} - q^{DA})\,p^{RT}$. Unverified.

    da_mwh, meter_mwh      day-ahead schedule and billable meter, MWh withdrawn
    p_da, p_rt             hourly day-ahead and real-time LMP, $/MWh. Load has no five-minute
                           settlement
    da_net_sold            MWh sold less bought at the node through day-ahead financial
                           schedules and carved-out grandfathered agreements
    rt_net_sold            the same in real time; for the agreements, real-time less day-ahead
    demand_response_mwh    demand response adjusted volume, MWh, refused from 2025-07-19
    forced_off             MISO flagged the load zone as forced off, from 2024-06-03. Load lost
                           below the schedule then settles at the day-ahead price
    ordered_reduction_mwh  load MISO itself ordered off in that event, which stays at p_rt

    No published example settles a load, so the rule's status is `unverified`.
    Rule: `miso.energy.load-two-settlement`.
    """
    version = rule("miso.energy.load-two-settlement", on)
    if demand_response_mwh and not version.params["demand_response_adder"]:
        raise ValueError(f"MISO's load volume had no demand response term on {on}")
    deviation = meter_mwh - da_mwh + rt_net_sold + demand_response_mwh
    real_time = deviation * p_rt
    if forced_off:
        _check_forced_off(version, on)
        real_time -= min(deviation + ordered_reduction_mwh, 0.0) * (p_rt - p_da)
    return MisoEnergy(day_ahead=(da_mwh + da_net_sold) * p_da, real_time=real_time)


def miso_generator_energy(
    da_mw: float,
    p_da: float,
    rt_mw: Sequence[float],
    p_rt: Sequence[float],
    *,
    on: date,
    da_net_sold: float = 0.0,
    rt_net_sold: float = 0.0,
    forced_off: bool = False,
) -> MisoEnergy:
    r"""A generator for one hour: $-q^{DA} p^{DA}$ and $-\sum_i (q_i - q^{DA})\,p_i / 12$.

    da_mw        day-ahead schedule, MWh injected in the hour, held flat as MW
    p_da         hourly day-ahead LMP, $/MWh
    rt_mw        Non-Excessive Energy in each five-minute interval, MW injected
    p_rt         five-minute real-time LMP in each interval, $/MWh
    da_net_sold  MWh sold less bought at the node through day-ahead financial schedules and
                 carved-out grandfathered agreements
    rt_net_sold  the same in real time; for the agreements, real-time less day-ahead
    forced_off   MISO flagged the unit as a forced-off asset, from 2024-06-03. It counts only
                 with zero output in at least six intervals; those then settle at p_da

    A negative amount is paid to the owner. Not for electric storage, demand response or
    transmission-only storage, and Excessive Energy is a separate charge type.
    No published example settles a generator, so the rule's status is `unverified`.
    Rule: `miso.energy.generator-two-settlement`.
    """
    params = rule("miso.energy.generator-two-settlement", on).params
    n = params["intervals_per_hour"]
    if len(rt_mw) != n or len(p_rt) != n:
        raise ValueError(
            f"MISO settles generators on {n} intervals per hour; got {len(rt_mw)} MW values "
            f"and {len(p_rt)} prices"
        )
    position = da_mw + rt_net_sold
    real_time = -sum((q - position) * p for q, p in zip(rt_mw, p_rt, strict=True)) / n
    if forced_off:
        needed = params["forced_off_zero_intervals"]
        if needed is None:
            raise ValueError(f"MISO had no forced-off asset adjustment on {on}")
        out = [p for q, p in zip(rt_mw, p_rt, strict=True) if q == 0]
        if len(out) >= needed:
            real_time -= max(position, 0.0) * sum(p - p_da for p in out) / n
    return MisoEnergy(day_ahead=-(da_mw - da_net_sold) * p_da, real_time=real_time)


def _other_revenue(revenue: Mapping[str, float] | None, version: Rule) -> float:
    revenue = revenue or {}
    unknown = set(revenue) - set(version.params["revenue_products"])
    if unknown:
        raise ValueError(f"{version.id} has no such revenue: {', '.join(sorted(unknown))}")
    return sum(revenue.values())


@dataclass(frozen=True)
class DayAheadHour:
    """One hour in which the unit was eligible for the day-ahead guarantee.

    mwh      day-ahead schedule, MWh injected
    lmp      day-ahead LMP, $/MWh
    offer    energy offer cost in $/h at an output in MW, no-load excluded
    no_load  no-load cost, $/h
    """

    mwh: float
    lmp: float
    offer: Callable[[float], float]
    no_load: float = 0.0


def miso_day_ahead_rsg(
    hours: Sequence[DayAheadHour],
    *,
    on: date,
    start_up: float = 0.0,
    reserve_cost: float = 0.0,
    reserve_revenue: Mapping[str, float] | None = None,
) -> MakeWholeCredit:
    """MISO day-ahead RSG make-whole payment for one unit and one operating day. Unverified.

    Pass every eligible hour of the day in one call: a profit in one hour, or in one commitment,
    reduces the payment for the others.

    hours            the eligible hours. Must-run hours are not eligible
    start_up         eligible start-up cost of the day, $
    reserve_cost     operating reserve offer cost above self-schedules, $
    reserve_revenue  day-ahead revenue by product, $: regulating, spinning, supplemental,
                     up-ramp, down-ramp, short-term

    `credit` is the payment to the owner, before any mitigation by the market monitor.
    No published example shows a payment, so the rule's status is `unverified`.
    Rule: `miso.uplift.day-ahead-rsg-make-whole`.
    """
    version = rule("miso.uplift.day-ahead-rsg-make-whole", on)
    cost = start_up + sum(h.offer(h.mwh) + h.no_load for h in hours) + reserve_cost
    value = sum(h.mwh * h.lmp for h in hours) + _other_revenue(reserve_revenue, version)
    return MakeWholeCredit(cost=cost, value=value)


@dataclass(frozen=True)
class CommittedInterval:
    """One five-minute interval of a real-time commitment period.

    rt_mw             Non-Excessive Energy, MW injected
    lmp               five-minute real-time LMP, $/MWh
    offer             energy offer cost in $/h at an output in MW, no-load excluded
    no_load           no-load cost, $/h
    minutes           committed minutes in the interval, 0 to 5
    spin_deployed_mw  spinning reserve MISO deployed in the interval, MW, left out of both sides
    """

    rt_mw: float
    lmp: float
    offer: Callable[[float], float]
    no_load: float = 0.0
    minutes: float = 5.0
    spin_deployed_mw: float = 0.0


def miso_real_time_rsg(
    intervals: Sequence[CommittedInterval],
    *,
    on: date,
    start_up: float = 0.0,
    reserve_cost: float = 0.0,
    other_revenue: Mapping[str, float] | None = None,
) -> MakeWholeCredit:
    """MISO real-time RSG make-whole payment for one commitment period. Unverified.

    Call this once per commitment period, the unbroken run of eligible hours inside one
    operating day. A profit in one period does not reduce the payment for another.

    intervals      every eligible interval of the period. Hours inside a day-ahead commitment
                   and must-run hours are not eligible
    start_up       eligible start-up cost, $
    reserve_cost   offer cost of operating reserves above the day-ahead volume, $
    other_revenue  real-time revenue by product, $; the names are in the rule's params

    MISO uses the minimum of the hourly costs on the As-Committed and As-Dispatched Offers. Give
    each interval the offer that is cheaper in its hour. Running the period once per offer and
    keeping the smaller `credit` pays more when the cheaper offer changes between hours. The guide
    does not rule that reading out. Start-up cost is always As-Committed.
    The reduced payment for a unit that fails the full payment criteria, and mitigation by the
    market monitor, are not included.
    No published example shows a payment, so the rule's status is `unverified`.
    Rule: `miso.uplift.real-time-rsg-make-whole`.
    """
    version = rule("miso.uplift.real-time-rsg-make-whole", on)
    full = 60 / version.params["intervals_per_hour"]
    cost = start_up + reserve_cost
    value = _other_revenue(other_revenue, version)
    for i in intervals:
        if not 0 <= i.minutes <= full:
            raise ValueError(f"committed minutes must be between 0 and {full:g}, not {i.minutes}")
        eligible = i.rt_mw - i.spin_deployed_mw
        cost += (i.offer(eligible) + i.no_load) * i.minutes / 60
        value += eligible * i.lmp * i.minutes / 60
    return MakeWholeCredit(cost=cost, value=value)


def miso_start_up_state(
    off_hours: float,
    *,
    on: date,
    hot_to_cold: float,
    cold_start: float,
    hot_to_intermediate: float,
    intermediate_start: float,
) -> str:
    """Which start-up offer applies in a make-whole payment: `cold`, `intermediate` or `hot`.

    off_hours            hours from shutdown to the start of the commitment period
    hot_to_cold          offered cooling time from hot to cold, hours
    hot_to_intermediate  offered cooling time from hot to intermediate, hours
    cold_start           offered start-up time from cold, hours
    intermediate_start   offered start-up time from intermediate, hours

    Rule: `miso.uplift.rsg-start-up-state`.
    """
    rule("miso.uplift.rsg-start-up-state", on)  # no parameters, but the day must be covered
    if off_hours >= hot_to_cold + cold_start:
        return "cold"
    if off_hours >= hot_to_intermediate + intermediate_start:
        return "intermediate"
    return "hot"


def miso_block_curve_cost(
    blocks: Sequence[tuple[float, float]], cleared_mwh: float, *, on: date
) -> float:
    """Offer cost of cleared virtual supply, or willingness to pay of a cleared demand bid, $.

    blocks       (MW, $/MWh) pairs, each block's own size, in the order they clear: rising
                 prices for an offer, falling prices for a bid
    cleared_mwh  cleared volume for the hour, MWh, as a positive number

    This is one side of the hourly make-whole test for virtual and price-sensitive demand.
    A generator's offer curve uses running MW totals instead (MS-OP-031 section E.9).
    Rule: `miso.uplift.block-curve-cost`.
    """
    rule("miso.uplift.block-curve-cost", on)  # no parameters, but the day must be covered
    if not 0 <= cleared_mwh <= sum(mw for mw, _ in blocks):
        raise ValueError("cleared_mwh must be between zero and the sum of the blocks")
    cost, left = 0.0, cleared_mwh
    for mw, price in blocks:
        used = min(mw, left)
        cost += used * price
        left -= used
    return cost
