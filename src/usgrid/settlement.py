"""Small, exact US market formulas, each tied to the dataset it explains.

This is the seed of the calculation layer, the part eptr2 has (`util/costs.py`) and no open
US library has. Functions are pure and take plain numbers, so they work on values from any
fetch path. Every docstring names the rule source, the units and the catalog keys whose
data the formula reads. Worked examples come from
`vault/70 Field Guides/US Regional Markets Field Guide.md` (as_of 2026-11-01) and are
checked in `tests/test_usgrid_settlement.py`.

Rules change by date and by operator. When a function here needs a parameter that a tariff
revision changes, it takes that parameter explicitly instead of hiding a default; the dated
rule table described in docs/usgrid.md is where those parameters will live.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence


def two_settlement(q_da: float, p_da: float, q_rt: float, p_rt: float) -> float:
    r"""Cash for one interval under two-settlement: $S = q_1 p_1 + (q_2 - q_1) p_2$.

    q_da  day-ahead cleared MWh          p_da  day-ahead $/MWh
    q_rt  metered (real-time) MWh        p_rt  real-time $/MWh

    Positive S is what a load pays (or a generator receives). Only the deviation from the
    day-ahead position sees the real-time price. Source: PJM Manual 11 and Manual 28.
    Data: `pjm-da-lmp` with `pjm-rt-lmp-hourly`, and the same pair for every ISO.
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
