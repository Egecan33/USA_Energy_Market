r"""ERCOT energy settlement for one QSE, from the dated rules in `rules/ercot.yaml`.

Amounts keep ERCOT's sign: positive is a charge to the QSE, negative is a payment to it. That
is the opposite of `usgrid.settlement.pjm_two_settlement`, and it matches the amounts on ERCOT
statements and extracts. docs/settlement-rules-ercot.md has the formulas and the open points.

Every function takes the operating day as `on` and refuses a day the table does not cover.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

from usgrid.rules import rule


def ercot_day_ahead_energy(
    price: float, *, on: date, purchase_mw: float = 0.0, sale_mw: float = 0.0
) -> float:
    """Day-ahead energy amount at one settlement point for one hour, $.

    price        DASPP, day-ahead settlement point price, $/MWh
    purchase_mw  DAEP, cleared energy bids, MW for the hour
    sale_mw      DAES, cleared energy offers, MW for the hour

    ERCOT publishes the two parts apart, as DAEPAMT and DAESAMT. This is their sum.
    Rule: `ercot.energy.day-ahead`.
    """
    rule("ercot.energy.day-ahead", on)
    return price * purchase_mw - price * sale_mw


@dataclass(frozen=True)
class ErcotPosition:
    """A QSE's scheduled MW at one settlement point for the hour that holds the interval.

    day_ahead_purchase, day_ahead_sale          DAEP, DAES
    trade_purchase, trade_sale                  RTQQEP, RTQQES (energy trades between QSEs)
    self_schedule_sink, self_schedule_source    SSSK, SSSR
    """

    day_ahead_purchase: float = 0.0
    day_ahead_sale: float = 0.0
    trade_purchase: float = 0.0
    trade_sale: float = 0.0
    self_schedule_sink: float = 0.0
    self_schedule_source: float = 0.0

    @property
    def net_supply(self) -> float:
        """Supplies minus obligations, MW. Positive means the QSE is owed energy here."""
        return (
            self.self_schedule_sink
            + self.day_ahead_purchase
            + self.trade_purchase
            - self.self_schedule_source
            - self.day_ahead_sale
            - self.trade_sale
        )


def ercot_real_time_hub(price: float, position: ErcotPosition, *, on: date) -> float:
    """Real-time energy imbalance at a hub for one 15-minute interval, $.

    price  RTSPP, real-time settlement point price, $/MWh

    Rule: `ercot.energy.real-time-hub`.
    """
    hours = rule("ercot.energy.real-time-hub", on).params["hours_per_interval"]
    return -price * position.net_supply * hours


def ercot_real_time_load_zone(
    price: float,
    energy_weighted_price: float,
    position: ErcotPosition,
    *,
    on: date,
    load_mwh: float = 0.0,
    storage_charging_mwh: float = 0.0,
    settlement_only_generation_mwh: float = 0.0,
) -> float:
    """Real-time energy imbalance at a load zone for one 15-minute interval, $.

    price                           RTSPP, $/MWh, for schedules, trades and day-ahead positions
    energy_weighted_price           RTSPPEW, $/MWh, for the metered terms
    load_mwh                        RTAML, adjusted metered load in the interval, MWh
    storage_charging_mwh            RTAMLESRNW, the part of that load which is storage charging
                                    other than wholesale storage load, MWh
    settlement_only_generation_mwh  RTMGSOGZ, MWh

    Rule: `ercot.energy.real-time-load-zone`.
    """
    hours = rule("ercot.energy.real-time-load-zone", on).params["hours_per_interval"]
    metered = settlement_only_generation_mwh - (load_mwh - storage_charging_mwh)
    return -(price * position.net_supply * hours + energy_weighted_price * metered)


def ercot_real_time_resource_node(
    price: float,
    position: ErcotPosition,
    *,
    on: date,
    resource_revenue: float = 0.0,
    wholesale_storage_load: float = 0.0,
    other_storage_load: float = 0.0,
) -> float:
    """Real-time energy imbalance at a resource node for one 15-minute interval, $.

    price                   RTSPP, $/MWh
    resource_revenue        sum of RESREV, the QSE's share of its sites' metered value, $
    wholesale_storage_load  sum of WSLAMTTOT, $, negative while storage charges at a positive price
    other_storage_load      sum of ESRNWSLAMTTOT, $, with the same sign

    Rule: `ercot.energy.real-time-resource-node`.
    """
    hours = rule("ercot.energy.real-time-resource-node", on).params["hours_per_interval"]
    return -(
        resource_revenue
        + wholesale_storage_load
        + other_storage_load
        + price * position.net_supply * hours
    )


@dataclass(frozen=True)
class CommittedHour:
    """One hour of a resource's day-ahead commitment.

    award_mw             DAESR, energy cleared from the three-part offer, MW
    low_sustained_limit  DALSL, MW
    minimum_energy_offer, minimum_energy_cap  DAMEO, DAMECAP, $/MWh
    incremental_cost     DAAIEC, average incremental energy cost above the low sustained limit
                         after the energy offer curve cost cap, $/MWh
    """

    award_mw: float
    low_sustained_limit: float
    minimum_energy_offer: float
    minimum_energy_cap: float
    incremental_cost: float


def ercot_day_ahead_guaranteed_amount(
    hours: Sequence[CommittedHour], *, on: date, start_up_offer: float, start_up_cap: float
) -> float:
    """DAMGCOST, what the day-ahead market guarantees one committed resource, $.

    start_up_offer, start_up_cap  DASUO, DASUCAP, $ per start

    Not for combined cycle trains or aggregate generation resources, whose formulas differ.
    Rule: `ercot.uplift.day-ahead-make-whole-payment`.
    """
    rule("ercot.uplift.day-ahead-make-whole-payment", on)
    energy = sum(
        min(h.minimum_energy_offer, h.minimum_energy_cap) * h.low_sustained_limit
        + h.incremental_cost * (h.award_mw - h.low_sustained_limit)
        for h in hours
    )
    return min(start_up_offer, start_up_cap) + energy


def ercot_day_ahead_make_whole_payment(
    guaranteed_amount: float,
    award_mw: Sequence[float],
    *,
    on: date,
    energy_revenue: float,
    ancillary_service_revenue: float = 0.0,
) -> list[float]:
    """DAMWAMT for each hour of a commitment period, $. Negative is paid to the QSE.

    guaranteed_amount          DAMGCOST, $
    award_mw                   DAESR in each hour, MW
    energy_revenue             day-ahead energy revenue over the period, $, as a positive number;
                               ERCOT's DAEREV has the opposite sign
    ancillary_service_revenue  the same for ancillary services (DAASREV)

    Eligibility is not tested here. Rule: `ercot.uplift.day-ahead-make-whole-payment`.
    """
    rule("ercot.uplift.day-ahead-make-whole-payment", on)
    total_mw = sum(award_mw)
    if total_mw <= 0:
        raise ValueError("the commitment period needs a positive day-ahead award")
    shortfall = max(guaranteed_amount - energy_revenue - ancillary_service_revenue, 0.0)
    return [0.0 - shortfall * mw / total_mw for mw in award_mw]
