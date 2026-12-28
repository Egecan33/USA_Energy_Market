"""ISO-NE settlement formulas: two-settlement energy and NCPC credits, by operating day.

Every function takes the operating day as `on` and reads its parameters from the dated, cited
table in `src/usgrid/rules/isone.yaml`. docs/settlement-rules-isone.md lists the sources, the
published examples and what is not checked. Tests are in `tests/test_usgrid_rules_isone.py`.

NCPC is Net Commitment Period Compensation, ISO-NE's uplift. Who is eligible is not tested here.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import date
from itertools import accumulate

from usgrid.rules import rule
from usgrid.settlement import EnergySettlement


def _check_length(values: Sequence[object], n: int, on: date, what: str) -> None:
    if len(values) != n:
        raise ValueError(
            f"ISO-NE settled {n} interval(s) per hour on {on}; got {len(values)} {what}"
        )


def isone_two_settlement(
    q_da: float, p_da: float, q_rt: Sequence[float], p_rt: Sequence[float], *, on: date
) -> EnergySettlement:
    r"""ISO-NE energy for one hour at one location: $q_1 p_1 + \sum_i (q_{2,i} - q_1) p_{2,i} / n$.

    q_da  day-ahead cleared MWh for the hour, the same MW in every interval
    p_da  day-ahead LMP, $/MWh
    q_rt  real-time MW in each settlement interval of the hour
    p_rt  real-time LMP in each interval, $/MWh
    on    operating day; the rule in force sets n, 1 before 2017-03-01 and 12 from then

    Use ISO-NE's signs: generation, imports and INCs positive; load, exports and DECs negative.
    A positive result is then a credit to the participant and a negative one a charge. A cleared
    INC or DEC has zero real-time MW. An hour with a missing interval is refused, not filled.
    Rule: `isone.energy.two-settlement`.
    """
    n = rule("isone.energy.two-settlement", on).params["intervals_per_hour"]
    _check_length(q_rt, n, on, "MW values")
    _check_length(p_rt, n, on, "prices")
    balancing = sum((q - q_da) * p for q, p in zip(q_rt, p_rt, strict=True)) / n
    return EnergySettlement(day_ahead=q_da * p_da, balancing=balancing)


def isone_metered_quantity(
    meter: float | Sequence[float], telemetry: Sequence[float] | None = None, *, on: date
) -> tuple[float, ...]:
    r"""Metered Quantity For Settlement: the MW that each five-minute interval settles on.

    meter      revenue quality meter data: MWh for the hour, or from 2017-08-01 twelve
               five-minute MW values, which settle as they are
    telemetry  twelve five-minute average MW values. Leave it out for load and for units
               without telemetry; the hourly reading is then the same in every interval

    Telemetry $t_i$ with hourly average $T$ is scaled to the reading $M$: $q_i = t_i M / T$. If
    $T$ misses $M$ by more than 20% of $M$ and by more than 10 MW, the hour is flat at $M$.
    Rule: `isone.energy.metered-quantity`.
    """
    params = rule("isone.energy.metered-quantity", on).params
    n = params["intervals_per_hour"]
    if hasattr(meter, "__len__"):
        if not params["five_minute_meter_data"]:
            raise ValueError(f"ISO-NE took hourly revenue meter data only on {on}")
        if telemetry is not None:
            raise ValueError("five-minute meter data settles as it is; leave telemetry out")
        _check_length(meter, n, on, "meter values")
        return tuple(meter)
    flat = (meter,) * n
    if telemetry is None:
        return flat
    _check_length(telemetry, n, on, "telemetry values")
    average = sum(telemetry) / n
    gap = abs(average - meter)
    if gap > params["variance_ratio"] * abs(meter) and gap > params["variance_mw"]:
        return flat
    if average == 0:
        if meter == 0:
            return flat
        raise ValueError("telemetry averages zero, so it cannot be scaled to the meter reading")
    return tuple(t * meter / average for t in telemetry)


@dataclass(frozen=True)
class DayAheadHour:
    """One cleared hour of a generator in the day-ahead market.

    mw                 cleared energy, MWh
    lmp                day-ahead LMP, $/MWh
    energy_cost        offer cost of the cleared energy, $. For a self-scheduled hour, cost the
                       energy up to the Economic Minimum Limit at the price the rule's notes give
    start_up           this hour's share of the start-up fee, $
    no_load            no-load fee, $
    fer_price          Forecast Energy Requirement Price, $/MWh, from 2025-03-01
    ancillary_cost     day-ahead ancillary service offer price times award, $, from 2025-03-01
    ancillary_revenue  day-ahead ancillary services credit, $, from 2025-03-01
    """

    mw: float
    lmp: float
    energy_cost: float
    start_up: float = 0.0
    no_load: float = 0.0
    fer_price: float = 0.0
    ancillary_cost: float = 0.0
    ancillary_revenue: float = 0.0

    @property
    def cost(self) -> float:
        return self.energy_cost + self.start_up + self.no_load + self.ancillary_cost

    @property
    def revenue(self) -> float:
        return self.mw * (self.lmp + self.fer_price) + self.ancillary_revenue


def isone_day_ahead_credit(
    hours: Sequence[DayAheadHour], *, on: date, by_hour: bool = False
) -> float:
    r"""Day-ahead NCPC credit for one settlement period, $: $\max(0, \sum_h (c_h - r_h))$.

    hours    contiguous hours of one operating day with cleared energy
    by_hour  settle each hour on its own, $\sum_h \max(0, c_h - r_h)$: a fast start generator
             below its Maximum Number of Daily Starts, or from 2025-03-01 continuous storage

    Call it once per settlement period. A profit in one hour offsets a loss in another, unless
    `by_hour` is set. Rule: `isone.ncpc.day-ahead-credit`.
    """
    if not rule("isone.ncpc.day-ahead-credit", on).params["ancillary_services"] and any(
        h.fer_price or h.ancillary_cost or h.ancillary_revenue for h in hours
    ):
        raise ValueError(f"ISO-NE had no day-ahead ancillary services or FER price on {on}")
    losses = [h.cost - h.revenue for h in hours]
    if by_hour:
        return sum(max(loss, 0.0) for loss in losses)
    return max(sum(losses), 0.0)


@dataclass(frozen=True)
class RealTimeInterval:
    """One real-time settlement interval of a generator between release for dispatch and shutdown.

    metered_mw             Metered Quantity For Settlement, MW
    edp_mw                 Economic Dispatch Point: what the unit's own offer supports at the LMP
    ddp_mw                 Desired Dispatch Point: what ISO-NE asked for
    lmp                    real-time LMP at the unit, $/MWh
    offer                  energy offer cost in $/h at an output in MW, no-load excluded. Up to the
                           Economic Minimum Limit ISO-NE uses the offer that committed the unit,
                           above it the offer that dispatched it (section III.F.1(a))
    eco_min_mw             Economic Minimum Limit, MW; needed for a self-scheduled interval and
                           for one with a day-ahead commitment
    start_up               start-up fee over the hours it is spread on, $/h
    no_load                no-load fee, $/h
    self_scheduled         the unit committed itself for this interval
    day_ahead_commitment   the unit has a day-ahead commitment in this hour
    opportunity_cost       dispatch lost opportunity cost and Rapid Response Pricing Opportunity
                           Cost credits for this interval, $, from 2017-03-01

    Before 2017-03-01 an interval is an hour.
    """

    metered_mw: float
    edp_mw: float
    ddp_mw: float
    lmp: float
    offer: Callable[[float], float]
    eco_min_mw: float = 0.0
    start_up: float = 0.0
    no_load: float = 0.0
    self_scheduled: bool = False
    day_ahead_commitment: bool = False
    opportunity_cost: float = 0.0

    def dispatched_above_edp(self) -> bool:
        """Whether the interval settles a dispatch credit."""
        return self.metered_mw > self.edp_mw and self.ddp_mw > self.edp_mw

    def dispatch_margin(self) -> float:
        """Revenue minus offer cost of the MW above the EDP, $/h. Negative is a loss."""
        if not self.dispatched_above_edp():
            return 0.0
        wanted = min(self.metered_mw, self.ddp_mw)
        paid = wanted if self.lmp < 0 else self.metered_mw
        cost = self.offer(wanted) - self.offer(self.edp_mw)
        return self.lmp * (paid - self.edp_mw) - cost

    def commitment_margin(self, *, day_ahead_excluded: bool) -> float:
        """Revenue minus commitment cost, $/h, before opportunity cost credits."""
        cost_mw = min(self.metered_mw, self.edp_mw)
        metered_pays = self.lmp >= 0 and not self.dispatched_above_edp()
        revenue_mw = self.metered_mw if metered_pays else cost_mw
        cost = self.offer(cost_mw) + self.start_up + self.no_load
        revenue = self.lmp * revenue_mw
        if self.self_scheduled or day_ahead_excluded:
            cost = self.offer(cost_mw) - self.offer(min(cost_mw, self.eco_min_mw))
            at_minimum = self.lmp * min(revenue_mw, self.eco_min_mw)
            revenue -= at_minimum if self.self_scheduled else min(at_minimum, 0.0)
        return revenue - cost + max(self.dispatch_margin(), 0.0)


@dataclass(frozen=True)
class CommitmentCredit:
    """Real-time commitment credit in $, by part of the settlement period. Never negative.

    min_run    one credit for each commitment period with minimum run time in it
    remaining  the credit for the intervals after the minimum run time
    """

    min_run: tuple[float, ...]
    remaining: float

    @property
    def total(self) -> float:
        return sum(self.min_run) + self.remaining


def isone_real_time_commitment_credit(
    min_run: Sequence[Sequence[RealTimeInterval]],
    remaining: Sequence[RealTimeInterval] = (),
    *,
    on: date,
    fast_start: bool = False,
) -> CommitmentCredit:
    r"""Real-time commitment NCPC credit for one settlement period of a generator, $.

    min_run     for each commitment period, its intervals inside the minimum run time
    remaining   every later interval of the settlement period, in time order
    fast_start  the unit is a Fast Start Generator

    Inside the minimum run time each commitment period gets $\max(0, c - r)$. After it the
    credit is $\max(0, \max_j \sum_{i \le j} m_i) - \sum_i m_i$ with $m = r - c$: the unit keeps
    the best running total it reached, as if it had shut down then. Until 2017-02-28 a fast start
    unit was settled hour by hour instead.

    Intervals are hours before 2017-03-01 and five minutes from then. From 2016-02-01 an interval
    with a day-ahead commitment only counts its cost above the Economic Minimum Limit, except for
    fast start units. Restarts after a trip and ramp-limited cost MW are not worked out.
    Rule: `isone.ncpc.real-time-commitment-credit`.
    """
    params = rule("isone.ncpc.real-time-commitment-credit", on).params
    n = params["intervals_per_hour"]
    exclude = params["day_ahead_hours_excluded"] and not fast_start
    if not params["opportunity_cost_credits"] and any(
        i.opportunity_cost for part in (*min_run, remaining) for i in part
    ):
        raise ValueError(f"no opportunity cost credit counted as ISO-NE revenue on {on}")

    def margins(part: Sequence[RealTimeInterval]) -> list[float]:
        return [
            i.commitment_margin(day_ahead_excluded=exclude and i.day_ahead_commitment) / n
            + i.opportunity_cost
            for i in part
        ]

    if fast_start and params["fast_start_by_hour"]:
        by_hour = [sum(max(-m, 0.0) for m in margins(part)) for part in (*min_run, remaining)]
        return CommitmentCredit(min_run=tuple(by_hour[:-1]), remaining=by_hour[-1])
    running = list(accumulate(margins(remaining), initial=0.0))
    return CommitmentCredit(
        min_run=tuple(max(-sum(margins(part)), 0.0) for part in min_run),
        remaining=max(running) - running[-1],
    )


def isone_real_time_dispatch_credit(intervals: Sequence[RealTimeInterval], *, on: date) -> float:
    """Real-time dispatch NCPC credit, $: offer cost not recovered on MW above the EDP.

    Each interval stands alone, so a gain in one does not offset a loss in another. Such a gain
    counts as revenue in the commitment credit. Intervals are hours before 2017-03-01 and five
    minutes from then. Leave out intervals in which the unit provided regulation.
    Rule: `isone.ncpc.real-time-dispatch-credit`.
    """
    n = rule("isone.ncpc.real-time-dispatch-credit", on).params["intervals_per_hour"]
    return sum(max(-i.dispatch_margin(), 0.0) for i in intervals) / n


def isone_dispatch_lost_opportunity_cost_credit(
    interval: RealTimeInterval,
    *,
    on: date,
    reserve_at_edp: float = 0.0,
    reserve_settled: float = 0.0,
    rapid_response_credit: float = 0.0,
) -> float:
    """Dispatch lost opportunity cost NCPC credit for one five-minute interval, $.

    interval               metered output, EDP, DDP, LMP and offer are used
    reserve_at_edp         reserve revenue the unit would have had at its EDP, $/h
    reserve_settled        settled reserve MW times the real-time reserve clearing price, $/h
    rapid_response_credit  Rapid Response Pricing Opportunity Cost credit for the interval, $

    The best profit is at the EDP. The actual one is the better of metered output and DDP. There
    is no rule before 2017-03-01. A postured or regulating unit gets nothing; that is not tested.
    Rule: `isone.ncpc.dispatch-lost-opportunity-cost-credit`.
    """
    n = rule("isone.ncpc.dispatch-lost-opportunity-cost-credit", on).params["intervals_per_hour"]

    def profit(mw: float) -> float:
        return interval.lmp * mw - interval.offer(mw)

    best = profit(interval.edp_mw) + reserve_at_edp
    actual = max(profit(interval.metered_mw), profit(interval.ddp_mw)) + reserve_settled
    return max((best - actual) / n - rapid_response_credit, 0.0)
