r"""CAISO energy settlement for one resource, from the dated rules in `rules/caiso.yaml`.

Amounts keep CAISO's sign: positive is a charge to the scheduling coordinator, negative is a
payment to it. Supply is positive and demand negative, so a generator that produces at a
positive price gets a negative amount. docs/settlement-rules-caiso.md has the formulas.

Every function takes the operating day as `on` and refuses a day the table does not cover.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from usgrid.rules import rule


def caiso_day_ahead_energy(schedule_mwh: float, price: float, *, on: date) -> float:
    """Day-ahead energy amount for one resource and one hour, $ (charge code 6011).

    schedule_mwh  day-ahead schedule net of transmission contract rights, MWh; negative for demand
    price         day-ahead LMP at the resource, $/MWh

    Rule: `caiso.energy.day-ahead`.
    """
    rule("caiso.energy.day-ahead", on)
    return -schedule_mwh * price


@dataclass(frozen=True)
class ImbalanceSettlement:
    """Energy (MWh) and dollars of one five-minute interval, by charge code.

    fmm            fifteen-minute market instructed energy, CC 6460
    rtd            real-time dispatch instructed energy, CC 6470
    uninstructed   metered energy that nothing above explains, CC 6475
    """

    fmm_mwh: float
    rtd_mwh: float
    uninstructed_mwh: float
    fmm: float
    rtd: float
    uninstructed: float

    @property
    def total(self) -> float:
        return self.fmm + self.rtd + self.uninstructed


def caiso_generator_imbalance(
    *,
    on: date,
    fmm_mw: float,
    rtd_mw: float,
    meter_mw: float,
    fmm_price: float,
    rtd_price: float,
    day_ahead_mw: float = 0.0,
    regulation_mwh: float = 0.0,
) -> ImbalanceSettlement:
    """Real-time imbalance energy of a generator for one five-minute settlement interval, $.

    day_ahead_mw, fmm_mw, rtd_mw  day-ahead schedule, fifteen-minute market schedule and
                                  five-minute dispatch, MW
    meter_mw                      metered output, average MW over the interval
    fmm_price, rtd_price          LMP of the fifteen-minute and five-minute markets, $/MWh
    regulation_mwh                regulation energy in the interval, MWh, taken out of the
                                  uninstructed energy; it settles elsewhere

    Assumes that the changes from one schedule to the next are ordinary market energy: no
    standard ramping, residual, exceptional dispatch, manual dispatch or transfer energy.
    Rules: `caiso.energy.fmm-instructed`, `caiso.energy.rtd-instructed`,
    `caiso.energy.uninstructed-generation`.
    """
    fmm_mwh = (fmm_mw - day_ahead_mw) / _intervals("caiso.energy.fmm-instructed", on)
    rtd_mwh = (rtd_mw - fmm_mw) / _intervals("caiso.energy.rtd-instructed", on)
    n = _intervals("caiso.energy.uninstructed-generation", on)
    uninstructed_mwh = (meter_mw - day_ahead_mw) / n - fmm_mwh - rtd_mwh - regulation_mwh
    return ImbalanceSettlement(
        fmm_mwh=fmm_mwh,
        rtd_mwh=rtd_mwh,
        uninstructed_mwh=uninstructed_mwh,
        fmm=-fmm_mwh * fmm_price,
        rtd=-rtd_mwh * rtd_price,
        uninstructed=-uninstructed_mwh * rtd_price,
    )


def _intervals(rule_id: str, on: date) -> int:
    return rule(rule_id, on).params["intervals_per_hour"]


def caiso_load_imbalance(
    day_ahead_mwh: float, metered_mwh: float, hourly_lap_price: float, *, on: date
) -> float:
    """Uninstructed imbalance amount of load for one hour, $ (charge code 6475).

    day_ahead_mwh     day-ahead load schedule, MWh, entered as a positive load
    metered_mwh       metered load, MWh, entered as a positive load
    hourly_lap_price  hourly real-time price of the load aggregation point, $/MWh

    Load above its schedule is charged and load below it is paid. The neutrality amount of the
    same charge code is not included. Rule: `caiso.energy.uninstructed-load`.
    """
    rule("caiso.energy.uninstructed-load", on)
    uninstructed_mwh = -(metered_mwh - day_ahead_mwh)
    return -uninstructed_mwh * hourly_lap_price
