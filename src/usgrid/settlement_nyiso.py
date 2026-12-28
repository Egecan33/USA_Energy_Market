r"""NYISO energy settlement, from the dated rules in `rules/nyiso.yaml`.

Positive dollars are paid to the customer. Injections are positive MW and withdrawals negative,
as on NYISO's course slides. docs/settlement-rules-nyiso.md has the formulas and open points.

Every function takes the operating day as `on` and refuses a day the table does not cover.
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from math import isclose

from usgrid.rules import rule
from usgrid.settlement import EnergySettlement


def nyiso_two_settlement(
    q_da: float,
    p_da: float,
    q_rt: Sequence[float],
    p_rt: Sequence[float],
    *,
    on: date,
    seconds: Sequence[float] | None = None,
) -> EnergySettlement:
    r"""NYISO energy for one hour: $q_1 p_1 + \sum_i (q_{2,i} - q_1) p_{2,i} s_i / 3600$.

    q_da     day-ahead schedule, MW; negative for load
    p_da     day-ahead LBMP, $/MWh
    q_rt     real-time MW in each RTD interval of the hour; negative for load. For a generator
             this is the settlement basis (see `nyiso_generator_settlement_basis`), for a
             virtual position it is zero
    p_rt     real-time LBMP in each interval, $/MWh
    seconds  length of each interval. RTD intervals are nominally 300 seconds, not always, so
             pass the published lengths when they differ
    on       operating day

    The intervals must fill the hour. Bilateral transactions are not covered.
    Rule: `nyiso.energy.two-settlement`.
    """
    params = rule("nyiso.energy.two-settlement", on).params
    if seconds is None:
        seconds = [params["nominal_interval_seconds"]] * len(q_rt)
    if not len(q_rt) == len(p_rt) == len(seconds):
        raise ValueError("one MW value, one price and one length per RTD interval")
    hour = params["seconds_per_hour"]
    if not isclose(sum(seconds), hour):
        raise ValueError(f"the RTD intervals cover {sum(seconds):g} of {hour} seconds")
    balancing = sum(
        (q - q_da) * p * s / hour for q, p, s in zip(q_rt, p_rt, seconds, strict=True)
    )
    return EnergySettlement(day_ahead=q_da * p_da, balancing=balancing)


def nyiso_generator_settlement_basis(
    actual_mw: float, ramped_base_point_mw: float, upper_operating_limit_mw: float, *, on: date
) -> float:
    """MW a generator scheduled to inject is settled on in an ordinary RTD interval. Unverified.

    Output above the ramped base point is paid only up to 3% of the upper operating limit. The
    manual lists many exceptions, such as pick-up intervals, most out-of-merit calls, wind and
    solar without an output limit, and regulation; this function covers none of them.
    Rule: `nyiso.energy.generator-settlement-basis`.
    """
    share = rule("nyiso.energy.generator-settlement-basis", on).params["overgeneration_share"]
    if ramped_base_point_mw < 0:
        raise ValueError("a unit scheduled to withdraw has its own limit in Appendix B.2")
    if ramped_base_point_mw == 0:
        return min(actual_mw, 0.0)
    return min(actual_mw, ramped_base_point_mw + share * upper_operating_limit_mw)
