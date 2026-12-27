"""Small, exact US market formulas, each tied to the dataset it explains.

This is the seed of the calculation layer, the part eptr2 has (`util/costs.py`) and no open
US library has. Functions are pure and take plain numbers, so they work on values from any
fetch path. Every docstring names the rule source, the units and the catalog keys whose
data the formula reads. Worked examples come from
`vault/70 Field Guides/US Regional Markets Field Guide.md` (as_of 2026-11-01) and are
checked in `tests/test_usgrid_settlement.py`.

Rules change by date and by operator. The `pjm_*` functions at the end take the operating day
as `on` and read the formula's parameters from the dated, cited table in `usgrid.rules`; see
docs/settlement-rules.md. The other functions take any parameter a tariff revision changes
explicitly instead of hiding a default.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date

from usgrid.rules import rule


def two_settlement(q_da: float, p_da: float, q_rt: float, p_rt: float) -> float:
    r"""Cash for one interval under two-settlement: $S = q_1 p_1 + (q_2 - q_1) p_2$.

    q_da  day-ahead cleared MWh          p_da  day-ahead $/MWh
    q_rt  metered (real-time) MWh        p_rt  real-time $/MWh

    Positive S is what a load pays (or a generator receives). Only the deviation from the
    day-ahead position sees the real-time price. Source: PJM Manual 11 and Manual 28.
    Data: `pjm-da-lmp` with `pjm-rt-lmp-hourly`, and the same pair for every ISO.
    For a real PJM hour use `pjm_two_settlement`, which settles by five-minute interval.
    """
    return q_da * p_da + (q_rt - q_da) * p_rt


def nodal_price(
    energy: float,
    shift_factors: Sequence[float],
    shadow_prices: Sequence[float],
    loss: float = 0.0,
) -> float:
    r"""LMP at node n: $p_n = \lambda - \sum_k \phi_{n,k}\,\mu_k + \ell_n$.

    energy         lambda, the reference-bus energy price, $/MWh
    shift_factors  phi_{n,k}, MW of flow on constraint k per MW injected at n and withdrawn
                   at the reference bus (unitless)
    shadow_prices  mu_k, $/MWh, zero unless constraint k binds
    loss           l_n, marginal loss component, $/MWh

    Sign conventions differ in published data: PJM and ISO-NE publish congestion so that
    LMP = energy + congestion + loss; NYISO publishes congestion with the opposite sign
    (gridstatus flips it). Data: `*-da-lmp`, `pjm-constraints-da`, `miso-constraints-da`.
    """
    if len(shift_factors) != len(shadow_prices):
        raise ValueError("one shift factor per constraint")
    congestion = -sum(phi * mu for phi, mu in zip(shift_factors, shadow_prices, strict=True))
    return energy + congestion + loss


def congestion_rent(flows_mw: Sequence[float], shadow_prices: Sequence[float]) -> float:
    """Congestion surplus for one hour: sum of binding flow (MW) times shadow price ($/MWh).

    This is the money FTR (ERCOT: CRR; NYISO: TCC) holders are paid from.
    """
    return sum(f * mu for f, mu in zip(flows_mw, shadow_prices, strict=True))


def ftr_payout(mw: float, source_congestion: float, sink_congestion: float) -> float:
    """Hourly FTR value: MW times (sink congestion minus source congestion), in dollars.

    Uses the congestion components of the day-ahead LMP at each end, $/MWh.
    """
    return mw * (sink_congestion - source_congestion)


def hub_price(prices: Mapping[str, float], weights: Mapping[str, float]) -> float:
    """A hub is a fixed-weight average of nodal prices. Weights need not sum to one."""
    total = sum(weights.values())
    if total <= 0:
        raise ValueError("weights must sum to a positive number")
    return sum(prices[node] * w for node, w in weights.items()) / total


def kw_month_to_mw_day(price_kw_month: float) -> float:
    """$/kW-month to $/MW-day: times 1000 kW/MW, times 12 months, over 365 days."""
    return price_kw_month * 1000 * 12 / 365


def ucap_price(price_installed: float, accredited_factor: float) -> float:
    r"""PJM collar restated in UCAP terms: $p_u = p_i / r$ ($/MW-day).

    price_installed    collar price fixed in installed terms, $/MW-day
    accredited_factor  reference resource accredited UCAP factor (0-1)

    256.75 / 0.79 = 325.00 for 2028/29 and 256.75 / 0.76 = 337.83 for 2029/30.
    Source: PJM 2029/30 planning parameters report.
    """
    return price_installed / accredited_factor


def vrr_curve_max(gross_cone: float, ea_offset: float) -> float:
    r"""Top of PJM's normal VRR curve: $\bar p = \max(1.15\,G - 0.75\,E,\ 0.2\,G)$, $/MW-day UCAP.

    gross_cone  G, Gross Cost of New Entry
    ea_offset   E, energy and ancillary services revenue offset
    Source: PJM planning parameters report; 2028/29 gives $554.72.
    """
    return max(1.15 * gross_cone - 0.75 * ea_offset, 0.2 * gross_cone)


def reliability_requirement(peak_mw: float, irm: float, pool_ucap_factor: float) -> float:
    r"""PJM reliability requirement: $R = L\,(1 + m)\,a$ in MW UCAP (Manual 18 section 2.1.4).

    peak_mw           L, forecast peak, MW
    irm               m, installed reserve margin as a fraction (0.20 for 20%)
    pool_ucap_factor  a, pool-wide accredited UCAP factor

    PJM rounds the Forecast Pool Requirement F = (1 + m) a to four decimals before use.
    """
    fpr = round((1 + irm) * pool_ucap_factor, 4)
    return peak_mw * fpr


def capacity_cost_per_mwh(price_mw_day: float, fpr: float, load_factor: float) -> float:
    r"""Capacity cost per MWh for one MW of peak load: $c = 365\,Z\,F / (8760\,h)$.

    price_mw_day  Z, final zonal capacity price, $/MW-day
    fpr           F, Forecast Pool Requirement
    load_factor   h, average load over peak load (0-1)

    At $325.00, F = 0.9401 and h = 0.60 this is $21.22/MWh. PJM Manual 18 section 7.5.
    """
    return 365 * price_mw_day * fpr / (8760 * load_factor)


@dataclass(frozen=True)
class EnergySettlement:
    """Dollars for one hour. Positive is paid to an injection and paid by a withdrawal."""

    day_ahead: float
    balancing: float

    @property
    def total(self) -> float:
        return self.day_ahead + self.balancing


def pjm_two_settlement(
    q_da: float, p_da: float, q_rt: Sequence[float], p_rt: Sequence[float], *, on: date
) -> EnergySettlement:
    r"""PJM energy for one hour at one location: $q_1 p_1 + \sum_i (q_{2,i} - q_1) p_{2,i} / n$.

    q_da  day-ahead cleared MWh for the hour, spread evenly over its intervals
    p_da  day-ahead LMP, $/MWh
    q_rt  real-time MW in each settlement interval of the hour
    p_rt  real-time LMP in each interval, $/MWh
    on    operating day; the rule in force sets n, 1 before 2018-04-01 and 12 from then

    A cleared INC is an injection and a cleared DEC a withdrawal, both with zero real-time MW.
    PJM's spot market charge is the withdrawals' total minus the injections' total.
    Rule: `pjm.energy.two-settlement`.
    """
    n = rule("pjm.energy.two-settlement", on).params["intervals_per_hour"]
    if len(q_rt) != n or len(p_rt) != n:
        raise ValueError(
            f"PJM settled {n} interval(s) per hour on {on}; got {len(q_rt)} MW values "
            f"and {len(p_rt)} prices"
        )
    balancing = sum((q - q_da) * p for q, p in zip(q_rt, p_rt, strict=True)) / n
    return EnergySettlement(day_ahead=q_da * p_da, balancing=balancing)


@dataclass(frozen=True)
class SegmentInterval:
    """One real-time settlement interval of a unit's operating segment.

    rt_mw                 metered output, MW
    desired_mw            Operating Reserve Desired MW, the output PJM wanted
    rt_lmp                real-time LMP at the unit, $/MWh
    offer                 energy offer cost in $/h at an output in MW, no-load excluded
    no_load               no-load cost, $/h
    da_mw, da_lmp         day-ahead schedule (MW) and price ($/MWh), zero outside the schedule
    committed_desired_mw  desired MW on the Committed Offer, where it differs from desired_mw
    pjm_reduced           PJM directed the reduction below da_mw
    """

    rt_mw: float
    desired_mw: float
    rt_lmp: float
    offer: Callable[[float], float]
    no_load: float = 0.0
    da_mw: float = 0.0
    da_lmp: float = 0.0
    committed_desired_mw: float | None = None
    pjm_reduced: bool = False

    def offer_mw(self, ratio: float) -> float:
        """MW whose offer cost counts: actual, or desired once actual passes ratio x desired."""
        return self.rt_mw if self.rt_mw <= ratio * self.desired_mw else self.desired_mw

    def balancing_mw(self) -> float:
        """MW credited with revenue: at least the part of the schedule PJM still wanted."""
        if self.pjm_reduced:
            return self.rt_mw
        wanted = max(self.desired_mw, self.committed_desired_mw or 0.0)
        return max(self.rt_mw, min(self.da_mw, wanted))


@dataclass(frozen=True)
class MakeWholeCredit:
    """Offer cost and the revenue set against it, both in $. The credit is never negative."""

    cost: float
    value: float

    @property
    def credit(self) -> float:
        return max(self.cost - self.value, 0.0)


def pjm_balancing_operating_reserve_credit(
    intervals: Sequence[SegmentInterval],
    *,
    on: date,
    start_up: float = 0.0,
    day_ahead_credit: float = 0.0,
    reserve_revenue: Mapping[str, float] | None = None,
    revenue_neutrality_offset: float = 0.0,
    reactive_credit: float = 0.0,
) -> MakeWholeCredit:
    """PJM balancing operating reserve (uplift) credit for one operating segment.

    A unit has up to two segments per start: the longer of its day-ahead schedule and minimum
    run time, then whatever PJM adds after that. Call this once per segment, because profit in
    one does not offset a loss in the other. Start-up cost and the day-ahead operating reserve
    credit belong to the first.

    intervals                  every settlement interval of the segment: hours before
                               2018-04-01, five-minute intervals from then
    start_up                   start-up cost, $
    day_ahead_credit           day-ahead operating reserve credit already paid, $
    reserve_revenue            revenue above cost by reserve product, $; the products allowed
                               depend on the date
    revenue_neutrality_offset  Market Revenue Neutrality Offset, $, from 2022-10-01
    reactive_credit            reactive services make-whole, $

    PJM's published examples check the energy terms only. Eligibility is not tested here.
    Rule: `pjm.uplift.balancing-operating-reserve-credit`.
    """
    params = rule("pjm.uplift.balancing-operating-reserve-credit", on).params
    reserve_revenue = reserve_revenue or {}
    unknown = set(reserve_revenue) - set(params["reserve_products"])
    if unknown:
        raise ValueError(f"no such PJM reserve product on {on}: {', '.join(sorted(unknown))}")
    if revenue_neutrality_offset and not params["revenue_neutrality_offset"]:
        raise ValueError(f"PJM had no Market Revenue Neutrality Offset on {on}")

    n = params["intervals_per_hour"]
    ratio = params["offer_mw_ratio"]
    cost = start_up + sum(i.offer(i.offer_mw(ratio)) + i.no_load for i in intervals) / n
    day_ahead_value = sum(i.da_mw * i.da_lmp for i in intervals) / n
    balancing_value = sum((i.balancing_mw() - i.da_mw) * i.rt_lmp for i in intervals) / n
    value = (
        day_ahead_value
        + balancing_value
        + day_ahead_credit
        + sum(reserve_revenue.values())
        - revenue_neutrality_offset
        + reactive_credit
    )
    return MakeWholeCredit(cost=cost, value=value)


def pjm_day_ahead_operating_reserve_credit(
    offer_cost: float, energy_value: float, *, on: date, balancing_target: float | None = None
) -> float:
    """PJM day-ahead operating reserve credit for one unit and operating day, $. Unverified.

    offer_cost        day-ahead offer cost of the schedule, start-up and no-load included, $
    energy_value      day-ahead MWh times day-ahead LMP, summed over the day, $
    balancing_target  Balancing Operating Reserve Target for the day, $; required from
                      2021-09-01, when PJM began to offset commitment costs that balancing
                      credits also cover, and refused before

    No published example shows a positive credit, so the rule's status is `unverified`.
    Rule: `pjm.uplift.day-ahead-operating-reserve-credit`.
    """
    has_offset = rule("pjm.uplift.day-ahead-operating-reserve-credit", on).params["offset"]
    if has_offset != (balancing_target is not None):
        need = "needs" if has_offset else "does not take"
        raise ValueError(f"the PJM rule in force on {on} {need} a balancing_target")
    target = offer_cost - energy_value
    offset = max(target - balancing_target, 0.0) if balancing_target is not None else 0.0
    return max(max(target, 0.0) - offset, 0.0)
