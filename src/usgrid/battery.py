"""Battery energy arbitrage: a day-ahead schedule, then the same battery re-dispatched in real time.

`backtest` runs one battery through hourly prices four ways, so that what foresight is worth
stays visible:

    perfect_da   best schedule on the actual day-ahead prices, delivered as scheduled
    perfect_rt   that schedule as a day-ahead position, re-dispatched on the actual real-time prices
    policy_da    a schedule made from earlier days' prices only, delivered as scheduled
    policy_rt    that schedule as a position, re-dispatched hour by hour on what is known by then

Money follows two-settlement (`usgrid.settlement.two_settlement`): the position earns the
day-ahead price, and only the deviation from it sees the real-time price.

The battery is a price taker with one-hour steps, so MW and MWh per hour are the same number.
Stored energy is counted in MWh it can still deliver to the grid, which puts the whole
round-trip loss on charging: a 1 MW, 4-hour battery at 85% delivers 4 MWh and buys 4 / 0.85.

Each dispatch is a linear program, with a yes/no variable in the hours where wasting energy
would pay, solved to optimality by HiGHS inside `scipy.optimize.milp`. The optimal value is
unique, the schedule is not: where two day-ahead schedules earn the same, the solver's pick moves
`perfect_rt`, because the position settles against real time. See docs/battery-backtest.md for how
much, for the rules behind the timing and for what is not covered.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass, replace
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from usgrid.catalog import get
from usgrid.client import EmptyResult, USGrid, UsgridError, _import_library
from usgrid.settlement import two_settlement

CACHE = Path("data/cache/battery")
HOUR = timedelta(hours=1)
LOOKBACK_DAYS = 7
SPREAD_DAYS = 30
# ISO-NE takes offer changes until 30 minutes before the hour (Market Rule 1, III.1.10.9(c)), so
# the last hour whose average price is complete by then began two hours before.
LAG_HOURS = 2
# One workbook a year. ISO-NE's folder number changes, so only an address that was opened is here.
ISONE_WORKBOOKS = {
    2025: "https://www.iso-ne.com/static-assets/documents/100020/2025_smd_hourly.xlsx",
}
ISONE_HUB_SHEET = "ISO NE CA"


@dataclass(frozen=True)
class Battery:
    """What the battery can do. No field that moves the result has a hidden default.

    power_mw        limit on charging and on discharging, MW at the grid connection
    duration_h      hours of discharge at full power, so capacity is power_mw * duration_h MWh
    efficiency      round trip: MWh delivered per MWh bought, 0 to 1
    cycles_per_day  limit on MWh delivered per market day, in full capacities
    variable_cost   $ per MWh delivered, such as wear
    start_charge    share of capacity stored when the run begins, 0 to 1
    end_charge      share of capacity that must be stored at the end of every market day
    """

    power_mw: float
    duration_h: float
    efficiency: float
    cycles_per_day: float
    variable_cost: float
    start_charge: float = 0.0
    end_charge: float = 0.0

    def __post_init__(self):
        if not (self.power_mw > 0 and self.duration_h > 0):
            raise ValueError("power_mw and duration_h must be positive")
        if not 0 < self.efficiency <= 1:
            raise ValueError("efficiency is a share above 0 and at most 1, such as 0.85")
        if not (self.cycles_per_day >= 0 and self.variable_cost >= 0):
            raise ValueError("cycles_per_day and variable_cost cannot be negative")
        if not (0 <= self.start_charge <= 1 and 0 <= self.end_charge <= 1):
            raise ValueError("start_charge and end_charge are shares of capacity, 0 to 1")

    @property
    def capacity_mwh(self) -> float:
        return self.power_mw * self.duration_h

    @property
    def daily_limit_mwh(self) -> float:
        return self.cycles_per_day * self.capacity_mwh


@dataclass(frozen=True)
class Dispatch:
    """MWh bought and delivered in each hour, and MWh stored at the end of it."""

    charge: np.ndarray
    discharge: np.ndarray
    stored: np.ndarray

    @property
    def net(self) -> np.ndarray:
        """Injection to the grid, MWh. Negative while charging."""
        return self.discharge - self.charge


def optimize(
    price: Sequence[float],
    battery: Battery,
    *,
    start: float,
    end: float,
    day: Sequence[int] | None = None,
    limit: float | None = None,
) -> Dispatch:
    r"""The dispatch that earns the most at known hourly prices.

    $$\max \sum_t p_t (d_t - c_t) - k\,d_t \quad\text{with}\quad
      e_t = e_{t-1} + \eta c_t - d_t,\; 0 \le c_t, d_t \le P,\; 0 \le e_t \le E$$

    and $\sum_{t \in \text{day}} d_t \le N E$. The battery never buys and delivers in the same
    hour. Burning energy that way pays only where $p_t (1/\eta - 1) + k \le 0$, at negative
    prices, so only those hours get a yes/no variable; elsewhere the optimum excludes it.

    price       p, $/MWh, one per hour
    start, end  MWh stored before the first hour and after the last
    day         market day number of each hour, 0, 1, 2, ...; one day when omitted
    limit       MWh that may be delivered per day, when not the battery's own daily limit
    """
    solver = _import_library("scipy.optimize")
    sparse = _import_library("scipy.sparse")
    p = np.asarray(price, dtype=float)
    n = len(p)
    if n == 0 or not np.isfinite(p).all():
        raise ValueError("prices must be finite numbers, at least one")
    day = np.zeros(n, dtype=int) if day is None else np.asarray(day)
    days = int(day.max()) + 1
    limit = battery.daily_limit_mwh if limit is None else limit
    power, capacity = battery.power_mw, battery.capacity_mwh
    eta, cost = battery.efficiency, battery.variable_cost

    # Columns: charge, discharge, stored, then one yes/no per hour where burning would pay.
    t = np.arange(n)
    either = np.flatnonzero(p * (1 / eta - 1) + cost <= 1e-9)
    m = len(either)
    yes, low, high = 3 * n + np.arange(m), n + days + np.arange(m), n + days + m + np.arange(m)
    ones = np.ones
    parts = [  # (row, column, value)
        (t, t, -eta * ones(n)),
        (t, n + t, ones(n)),
        (t, 2 * n + t, ones(n)),
        (t[1:], 2 * n + t[:-1], -ones(n - 1)),
        (n + day, n + t, ones(n)),
        (low, either, ones(m)),
        (low, yes, -power * ones(m)),
        (high, n + either, ones(m)),
        (high, yes, power * ones(m)),
    ]
    row, column, value = (np.concatenate([part[i] for part in parts]) for i in range(3))
    matrix = sparse.csc_array((value, (row, column)), shape=(n + days + 2 * m, 3 * n + m))
    balance = np.zeros(n)
    balance[0] = start
    lower = np.concatenate([balance, np.full(days + 2 * m, -np.inf)])
    upper = np.concatenate([balance, np.full(days, limit), np.zeros(m), np.full(m, power)])
    floor = np.zeros(3 * n + m)
    ceiling = np.concatenate([np.full(2 * n, power), np.full(n, capacity), ones(m)])
    floor[3 * n - 1] = ceiling[3 * n - 1] = end

    found = solver.milp(
        np.concatenate([p, cost - p, np.zeros(n + m)]),
        constraints=solver.LinearConstraint(matrix, lower, upper),
        bounds=solver.Bounds(floor, ceiling),
        integrality=np.concatenate([np.zeros(3 * n), ones(m)]),
        options={"mip_rel_gap": 0.0},
    )
    if found.x is None or found.status != 0:
        raise UsgridError(
            f"No dispatch takes the battery from {start:g} to {end:g} MWh in {n} hour(s) within "
            f"its limits. Solver: {found.message}"
        )
    x = np.where(np.abs(found.x) < 1e-9, 0.0, found.x)
    charge, discharge = np.clip(x[:n], 0, power), np.clip(x[n : 2 * n], 0, power)
    return Dispatch(charge, discharge, start + np.cumsum(eta * charge - discharge))


# ---------------------------------------------------------------------- what is known when


def forecast_day_ahead(
    price: np.ndarray, hour: np.ndarray, day: np.ndarray, target: int, lookback: int
) -> np.ndarray | None:
    """Day-ahead prices of day `target` as guessed the morning before, when offers are due.

    The guess for each clock hour is its average over the `lookback` days before `target`. The
    last of those is the offer day itself, whose day-ahead prices came out a day earlier. None
    when there is no earlier day.
    """
    past = (day < target) & (day >= target - lookback)
    if not past.any():
        return None
    mean = pd.Series(price[past]).groupby(hour[past]).mean()
    return mean.reindex(range(24)).interpolate(limit_direction="both")[hour[day == target]].values


def persistence(spread: np.ndarray) -> float:
    """Share of one hour's real-time minus day-ahead gap that was still there an hour later.

    Least squares through zero over the hours given, held to 0 to 1.
    """
    before, after = spread[:-1], spread[1:]
    size = float(before @ before)
    return float(np.clip(before @ after / size, 0.0, 1.0)) if size > 0 else 0.0


def _follow(da, rt, days, battery, lag, spread_days) -> Dispatch:
    """Hour-by-hour dispatch on known prices only.

    At hour t the battery knows the day's day-ahead prices and real-time prices up to hour
    t - lag. It expects each later hour at the day-ahead price plus what is left of the last
    known gap, solves the rest of the day, acts on the first hour and starts again.
    """
    gap = rt - da
    charge, discharge = np.zeros(len(da)), np.zeros(len(da))
    stored = battery.start_charge * battery.capacity_mwh
    end = battery.end_charge * battery.capacity_mwh
    for first, last in days:
        seen = gap[max(first - lag + 1 - 24 * spread_days, 0) : max(first - lag + 1, 0)]
        keep = persistence(seen)
        left = battery.daily_limit_mwh
        for t in range(first, last):
            known = t - lag
            decay = keep ** (np.arange(t, last) - known)
            expected = da[t:last] + (gap[known] * decay if known >= 0 else 0.0)
            plan = optimize(expected, battery, start=stored, end=end, limit=left)
            charge[t], discharge[t] = plan.charge[0], plan.discharge[0]
            stored = min(max(plan.stored[0], 0.0), battery.capacity_mwh)
            left = max(left - discharge[t], 0.0)
    begin = battery.start_charge * battery.capacity_mwh
    return Dispatch(charge, discharge, begin + np.cumsum(battery.efficiency * charge - discharge))


# ---------------------------------------------------------------------- the back test


@dataclass(frozen=True)
class Backtest:
    """`hours` has one row per hour; `summary` one row per case, in dollars and MWh."""

    battery: Battery
    hours: pd.DataFrame
    summary: pd.DataFrame


def backtest(
    prices: pd.DataFrame,
    battery: Battery,
    *,
    lookback_days: int = LOOKBACK_DAYS,
    lag_hours: int = LAG_HOURS,
    spread_days: int = SPREAD_DAYS,
) -> Backtest:
    """Run the four cases over whole market days of `Interval Start`, `DA` and `RT`, $/MWh.

    Every case is planned one market day at a time and ends each day at the battery's end
    charge. The three settings shape the policy only; docs/battery-backtest.md explains them.
    """
    if lookback_days < 1 or spread_days < 1 or lag_hours < 1:
        raise ValueError("lookback_days, spread_days and lag_hours are whole numbers from 1")
    prices = check_prices(prices)
    clock = prices["Interval Start"]
    da, rt = prices["DA"].to_numpy(float), prices["RT"].to_numpy(float)
    day = pd.factorize(clock.dt.date)[0]
    hour = clock.dt.hour.to_numpy()
    edges = np.flatnonzero(np.diff(day, prepend=-1, append=-1))
    days = list(zip(edges[:-1], edges[1:], strict=True))
    start, end = (s * battery.capacity_mwh for s in (battery.start_charge, battery.end_charge))

    def by_day(plan) -> Dispatch:
        """Join one dispatch per day; each day begins where the day before had to end."""
        parts = [plan(k, a, b, start if k == 0 else end) for k, (a, b) in enumerate(days)]
        return Dispatch(
            *(
                np.concatenate([getattr(p, f) for p in parts])
                for f in ("charge", "discharge", "stored")
            )
        )

    guess = np.full(len(da), np.nan)
    # With nothing to go on, a flat price and an extra $1 of cost move only what end_charge needs.
    idle = replace(battery, variable_cost=battery.variable_cost + 1)

    def scheduled(k, a, b, stored) -> Dispatch:
        forecast = forecast_day_ahead(da, hour, day, k, lookback_days)
        if forecast is None:
            return optimize(np.ones(b - a), idle, start=stored, end=end)
        guess[a:b] = forecast
        return optimize(forecast, battery, start=stored, end=end)

    perfect_da = by_day(lambda k, a, b, e: optimize(da[a:b], battery, start=e, end=end))
    perfect_rt = by_day(lambda k, a, b, e: optimize(rt[a:b], battery, start=e, end=end))
    policy_da = by_day(scheduled)
    policy_rt = _follow(da, rt, days, battery, lag_hours, spread_days)

    cases = {  # name: (day-ahead position, what the battery did)
        "perfect_da": (perfect_da, perfect_da),
        "perfect_rt": (perfect_da, perfect_rt),
        "policy_da": (policy_da, policy_da),
        "policy_rt": (policy_da, policy_rt),
    }
    hours = prices.assign(**{"DA Forecast": guess})
    rows = []
    for name, (position, done) in cases.items():
        cash = two_settlement(position.net, da, done.net, rt)
        cost = battery.variable_cost * done.discharge
        for label, series in (
            ("position", position.net),
            ("charge", done.charge),
            ("discharge", done.discharge),
            ("stored", done.stored),
            ("margin", cash - cost),
        ):
            hours[f"{name}_{label}"] = series
        day_ahead, delivered = float(position.net @ da), float(done.discharge.sum())
        rows.append(
            {
                "case": name,
                "day_ahead": day_ahead,
                "real_time": float(cash.sum()) - day_ahead,
                "variable_cost": float(cost.sum()),
                "margin": float((cash - cost).sum()),
                "margin_per_kw": float((cash - cost).sum()) / (1000 * battery.power_mw),
                "bought_mwh": float(done.charge.sum()),
                "delivered_mwh": delivered,
                "cycles_per_day": delivered / battery.capacity_mwh / len(days),
            }
        )
    return Backtest(battery, hours, pd.DataFrame(rows).set_index("case"))


# ---------------------------------------------------------------------- prices


def check_prices(prices: pd.DataFrame) -> pd.DataFrame:
    """Return the three price columns in time order, or say what is wrong with them.

    The run needs every hour of whole market days: a gap would let the battery skip time.
    """
    missing = {"Interval Start", "DA", "RT"} - set(prices.columns)
    if missing:
        raise UsgridError(f"The price table lacks {', '.join(sorted(missing))}.")
    out = prices[["Interval Start", "DA", "RT"]].sort_values("Interval Start", ignore_index=True)
    clock = out["Interval Start"]
    if out.empty or getattr(clock.dtype, "tz", None) is None:
        raise UsgridError("Interval Start must hold times with a time zone, the market's own.")
    empty = out[["DA", "RT"]].isna().any(axis=1)
    if empty.any():
        first = clock[empty].iloc[0]
        raise UsgridError(f"{int(empty.sum())} hour(s) have no price, first {first}.")
    step = clock.diff().iloc[1:]
    odd = step[step != HOUR]
    if len(odd):
        raise UsgridError(f"Hours are missing or repeated just before {clock[odd.index[0]]}.")
    after = clock.iloc[-1] + HOUR
    if any(edge != edge.normalize() for edge in (clock.iloc[0], after)):
        raise UsgridError(f"Prices must cover whole market days, not {clock.iloc[0]} to {after}.")
    return out


def _hourly(frame: pd.DataFrame, day: date, what: str) -> pd.Series:
    """Average price of every hour of market day `day`, in UTC. A day that is not whole is an error.

    A repeated interval is looked for by itself, because it makes up the count of a missing one.
    """
    price = next((c for c in ("LMP", "SPP", "Price") if c in frame.columns), None)
    if price is None:
        raise UsgridError(f"{what} has no price column: {', '.join(map(str, frame.columns))}")
    length = (frame["Interval End"] - frame["Interval Start"]).iloc[0]
    zone = frame["Interval Start"].dt.tz
    edges = (pd.Timestamp(d, tz=zone) for d in (day, day + timedelta(days=1)))
    whole = pd.date_range(*edges, freq="h", inclusive="left").tz_convert("UTC")
    begin = frame["Interval Start"].dt.tz_convert("UTC")
    count = frame.groupby(begin.dt.floor("h"))[price].agg(["mean", "count"])
    priced = begin[frame[price].notna()]
    twice = pd.DatetimeIndex(priced[priced.duplicated()].dt.floor("h").unique())
    wrong = count.index[count["count"] != HOUR / length].union(twice)
    wrong = wrong.union(whole.symmetric_difference(count.index))
    if len(wrong):
        raise UsgridError(
            f"{what}: {len(wrong)} hour(s) with missing or repeated prices, first {wrong[0]}."
        )
    return count["mean"]


def catalog_prices(
    da_key: str,
    rt_key: str,
    location: str,
    start: date,
    end: date,
    client: USGrid | None = None,
    root: Path = CACHE,
) -> pd.DataFrame:
    """Hourly prices at one location for the days [start, end) through the usgrid catalog.

    One request per key and day, in order. The rows of `location` are kept under `root` once the
    day is whole, so a stopped run continues where it was and a day that was not complete is asked
    for again. Five-minute real-time prices are averaged to the hour.
    """
    client = client or USGrid()
    slug = re.sub(r"[^A-Za-z0-9]+", "-", location).strip("-")
    series, zone = {}, None
    for column, key in (("DA", da_key), ("RT", rt_key)):
        extra = {"location": location} if "location" in get(key).params else {}
        parts, day = [], start
        while day < end:
            path = root / key / slug / f"{day}.parquet"
            rows = pd.read_parquet(path) if path.exists() else None
            # Two names can share a folder, such as A.B and A_B.
            stored = rows is not None and set(rows["Location"].astype(str)) == {location}
            if not stored:
                frame = client.call(key, day.isoformat(), **extra)
                rows = frame[frame["Location"].astype(str) == location]
                if rows.empty:
                    raise EmptyResult(f"{key} has no location {location!r} on {day}.")
            parts.append(_hourly(rows, day, f"{key} {day}"))
            if not stored:
                path.parent.mkdir(parents=True, exist_ok=True)
                rows.to_parquet(path, index=False)
            zone = zone or rows["Interval Start"].dt.tz
            day += timedelta(days=1)
        if not parts:
            raise UsgridError(f"end {end} must be after {start}; it is exclusive.")
        series[column] = pd.concat(parts)
    table = pd.DataFrame(series).rename_axis("Interval Start").reset_index()
    table["Interval Start"] = table["Interval Start"].dt.tz_convert(zone)
    return check_prices(table)


def isone_hours(sheet: pd.DataFrame) -> pd.DataFrame:
    """Prices from one sheet of ISO-NE's yearly "SMD Hourly" workbook.

    `Hr_End` is the hour ending in local time. The spring day has no 02 and the repeated hour of
    the autumn day is 02X, so each day's labels are checked before they become times.
    """
    parts = []
    for day, rows in sheet.groupby("Date", sort=True):
        first = pd.Timestamp(day).tz_localize("America/New_York")
        last = (pd.Timestamp(day) + timedelta(days=1)).tz_localize("America/New_York")
        hours = pd.date_range(first, last, freq="h", inclusive="left")
        labels = [f"{h:02d}" for h in range(1, 25)]
        if len(hours) == 23:
            labels.remove("02")
        elif len(hours) == 25:
            labels.insert(2, "02X")
        found = [str(h).zfill(2) for h in rows["Hr_End"]]
        if found != labels:
            raise UsgridError(f"Hours of {day:%Y-%m-%d} read {found}, not {labels}.")
        parts.append(
            pd.DataFrame(
                {
                    "Interval Start": hours,
                    "DA": rows["DA_LMP"].to_numpy(float),
                    "RT": rows["RT_LMP"].to_numpy(float),
                }
            )
        )
    return check_prices(pd.concat(parts, ignore_index=True))


def isone_year(
    year: int, sheet: str = ISONE_HUB_SHEET, url: str | None = None, root: Path = CACHE
) -> pd.DataFrame:
    """A full year of ISO-NE hourly prices from one public file of about 8 MB.

    sheet  `ISO NE CA` holds the Hub; ME, NH, VT, CT, RI, SEMA, WCMA and NEMA the load zones
    url    the workbook's address, for a year that is not in `ISONE_WORKBOOKS`
    """
    path = root / "isone-smd" / f"{year}_smd_hourly.xlsx"
    if not path.exists():
        url = url or ISONE_WORKBOOKS.get(year)
        if url is None:
            raise UsgridError(
                f"No address is recorded for {year}. Find '{year} SMD Hourly' on iso-ne.com and "
                "pass its url."
            )
        import httpx

        answer = httpx.get(url, timeout=100, follow_redirects=True)
        answer.raise_for_status()
        if not answer.content.startswith(b"PK"):  # .xlsx is a zip; a web page must not be kept
            raise UsgridError(f"{url} did not answer with a workbook.")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(answer.content)
    prices = isone_hours(pd.read_excel(path, sheet_name=sheet))
    if set(prices["Interval Start"].dt.year) != {year}:
        raise UsgridError(f"{path} does not hold {year}.")
    return prices


def read_prices(path: Path, tz: str | None = None) -> pd.DataFrame:
    """Prices from .parquet, or from .csv whose `Interval Start` carries a UTC offset.

    `tz` is the clock that defines the market day. A CSV has no time zone name and a table in UTC
    has the wrong one, so both need it. Other tables keep their own unless `tz` is given.
    """
    if path.suffix != ".csv":
        table = pd.read_parquet(path)
        zone = getattr(table.get("Interval Start", pd.Series()).dtype, "tz", None)
        if zone is not None and tz is None and str(zone) == "UTC":
            raise UsgridError("Times in UTC need --tz, the market's own clock.")
        if zone is not None and tz is not None:
            table["Interval Start"] = table["Interval Start"].dt.tz_convert(tz)
        return check_prices(table)
    if tz is None:
        raise UsgridError("A CSV needs --tz, such as America/New_York, or EST for MISO.")
    table = pd.read_csv(path)
    if "Interval Start" in table:
        if not table["Interval Start"].astype(str).str.contains(r"(?:Z|[+-]\d\d:?\d\d)$").all():
            raise UsgridError("Interval Start needs a UTC offset in every row, like -05:00.")
        clock = pd.to_datetime(table["Interval Start"], utc=True)
        table["Interval Start"] = clock.dt.tz_convert(tz)
    return check_prices(table)
