"""Day-ahead to real-time price spreads for hubs or nodes, hour by hour, with every gap listed.

Spread = real-time price minus day-ahead price, $/MWh. Above zero, real time was higher.

The steps, each a function that needs no network:

1. `market_hours` lists every hour of the operating days on the market's own clock. A day has
   23 or 25 hours when the clock changes; MISO stays on EST and always has 24.
2. `to_hourly` averages real-time prices to the hour. An hour with a missing five-minute price
   gets no average, unless MISO's own rule for splitting the gap is asked for.
3. `spread_table` puts both prices on that list of hours. An hour without a spread stays in the
   table and says why, so nothing drops out in a join.
4. `distribution` describes the spreads by month and hour, and `day_bootstrap` gives the
   confidence interval by redrawing whole days.
5. `gaps` lists every run of hours that has no spread.

`monitor` fetches the files of a period, one operating day at a time, and runs step 3. Files go
through the as-of ledger, so a second run downloads nothing and the data stays in `data/cache/`.
docs/spread-monitor.md has the rules, their sources and the live test.
"""

from __future__ import annotations

import csv
import difflib
import hashlib
import io
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from functools import cache
from typing import Any
from zoneinfo import ZoneInfo

import httpx
import numpy as np
import pandas as pd

from usgrid.checks import MARKET_TZ
from usgrid.client import USGrid, UsgridError
from usgrid.ledger import Ledger
from usgrid.snapshot import TIMEOUT_SECONDS, _latest, _not_found, _within

QUANTILES = {"p5": 0.05, "p25": 0.25, "p75": 0.75, "p95": 0.95}
# Our choice, not a rule: redrawing a handful of days gives an interval that is far too narrow.
MIN_DAYS = 10

OK = "ok"
SPLIT = "used, with missing real-time intervals split between neighbors"
NO_DA = "no day-ahead price"
NO_RT = "no real-time price"
NEITHER = "no price on either side"
PART = "real-time hour incomplete"
USED = (OK, SPLIT)


class NotPublished(UsgridError):
    """The operator has no file for this day yet."""


class UnknownLocation(UsgridError):
    """A location that is in none of the files read."""


# ------------------------------------------------------------------ markets


@dataclass(frozen=True)
class Feed:
    """One price file per operating day.

    key      name in the ledger; also the catalog key when `usgrid.client` does the fetching
    url      the file, or None where the client builds the address
    minutes  length of one price interval
    direct   read here with `isone_prices` instead of through the client
    """

    key: str
    url: str | None = None
    minutes: int = 60
    params: dict[str, Any] = field(default_factory=dict)
    direct: bool = False


@dataclass(frozen=True)
class Market:
    name: str
    day_ahead: Feed
    real_time: Feed
    hubs: tuple[str, ...]
    clock: str
    averaging: str
    live: str

    @property
    def tz(self) -> str:
        return MARKET_TZ[self.name]


_MISO = "https://docs.misoenergy.org/marketreports/{day:%Y%m%d}_"
_ISONE = "https://www.iso-ne.com/static-transform/csv/histRpts/"
ISONE_PAGE = "https://www.iso-ne.com/isoexpress/web/reports/operations/-/tree/gen-fuel-mix"

MARKETS = {
    m.name: m
    for m in (
        Market(
            name="miso",
            day_ahead=Feed("miso-da-lmp", _MISO + "da_expost_lmp.csv"),
            real_time=Feed("miso-rt-lmp-hourly-final", _MISO + "rt_lmp_final.csv"),
            hubs=(
                "ARKANSAS.HUB",
                "ILLINOIS.HUB",
                "INDIANA.HUB",
                "LOUISIANA.HUB",
                "MICHIGAN.HUB",
                "MINN.HUB",
                "MS.HUB",
                "TEXAS.HUB",
            ),
            clock="Eastern Standard Time all year, 24 hours every day",
            averaging="MISO publishes the hourly price: the time-weighted average of five-minute "
            "ex-post prices, a missing interval split between its neighbors (BPM-002 r27, "
            "section 9.1.5.1, PDF p. 321)",
            live="run on 2026-12-28",
        ),
        Market(
            name="isone",
            day_ahead=Feed(
                "isone-da-lmp-file", _ISONE + "da-lmp/WW_DALMP_ISO_{day:%Y%m%d}.csv", direct=True
            ),
            real_time=Feed(
                "isone-rt-lmp-final-file",
                _ISONE + "rt-lmp/lmp_rt_final_{day:%Y%m%d}.csv",
                direct=True,
            ),
            hubs=(".H.INTERNAL_HUB",),
            clock="Eastern prevailing time, 23 or 25 hours when the clock changes",
            averaging="ISO-NE publishes the hourly price: its five-minute prices integrated over "
            "the hour (Market Rule 1, section III.2.5(b), PDF p. 107)",
            live="run on 2026-12-28",
        ),
        Market(
            name="spp",
            day_ahead=Feed("spp-da-lmp"),
            real_time=Feed("spp-rt-lmp", minutes=5, params={"use_daily_files": True}),
            hubs=("SPPNORTH_HUB", "SPPSOUTH_HUB"),
            clock="Central prevailing time, 23 or 25 hours when the clock changes",
            averaging="Averaged here, the plain mean of the twelve five-minute prices, because we "
            "found no rule for an hourly real-time price in Protocols 121. It averages one part of "
            "the price that way: the congestion component at a hub, when it stands in for a failed "
            "day-ahead market (section 7.1.1, PDF p. 327). After an outage SPP "
            "fills prices itself: from the last good run for up to twelve intervals, and with "
            "day-ahead prices beyond that (section 7.1.2, PDF p. 328). So a hole in the file "
            "stays a gap here, and equal prices on both sides can be such a fill",
            live="NOT run: portal.spp.org timed out from this network on 2026-12-28. Each day of "
            "five-minute prices is one large file with every location",
        ),
    )
}


# ------------------------------------------------------------------ hours


def _day_start(day: date, tz: str) -> pd.Timestamp:
    return pd.Timestamp(datetime(day.year, day.month, day.day, tzinfo=ZoneInfo(tz)))


def market_hours(first: date, last: date, tz: str) -> pd.DataFrame:
    """Every hour of the operating days `first` to `last`, both included.

    hour_start     start of the hour, UTC
    operating_day  date on the market's clock
    month          YYYY-MM of the operating day
    hour_ending    1 to 24 on the market's clock; the spring change day has no hour 3
    repeated       True for the second hour ending 2 of the autumn change day
    """
    if last < first:
        raise ValueError(f"the last operating day, {last}, is before the first, {first}")
    start = _day_start(first, tz).tz_convert("UTC")
    end = _day_start(last + timedelta(days=1), tz).tz_convert("UTC")
    hours = pd.date_range(start, end, freq="h", inclusive="left")
    clock = hours.tz_convert(tz).tz_localize(None)
    return pd.DataFrame(
        {
            "hour_start": hours,
            "operating_day": clock.date,
            "month": clock.strftime("%Y-%m"),
            "hour_ending": clock.hour + 1,
            "repeated": clock.duplicated(),
        }
    )


def hour_label(day: date, hour_ending: int, repeated: bool) -> str:
    """`2026-11-01 HE02X`: X marks the repeated autumn hour, as in ISO-NE's files."""
    return f"{day} HE{hour_ending:02d}{'X' if repeated else ''}"


# ------------------------------------------------------------------ real time to the hour


@cache
def split_weights(present: tuple[bool, ...]) -> tuple[float, ...]:
    """Weight of each interval in the hourly average, in intervals, when some are missing.

    A run of missing intervals is split evenly between the present intervals on either side of
    it. At the start or end of the hour it goes to the one neighbor inside the hour. Source:
    MISO BPM-002 r27, section 9.1.5.1, PDF p. 321. The weights add up to the whole hour.
    """
    if not any(present):
        raise ValueError("no interval of the hour is present")
    weights = [float(p) for p in present]
    i = 0
    while i < len(present):
        if present[i]:
            i += 1
            continue
        end = i
        while end < len(present) and not present[end]:
            end += 1
        neighbors = [j for j in (i - 1, end) if 0 <= j < len(present)]
        for j in neighbors:
            weights[j] += (end - i) / len(neighbors)
        i = end
    return tuple(weights)


def to_hourly(
    prices: pd.DataFrame, *, minutes: int = 60, stamp: str = "start", split_missing: bool = False
) -> pd.DataFrame:
    """Average interval prices to the hour: columns `price` and `intervals`, the number found.

    prices         gridstatus columns `Interval Start` (with a time zone), `Location`, `LMP`
    minutes        interval length
    stamp          "end" if the time column really holds the end of the interval. MISO's weekly
                   five-minute file does, although gridstatus 0.37 calls it `Interval Start`
    split_missing  False: an incomplete hour has no price. True: MISO's rule, `split_weights`

    The index is location and `hour_start` in UTC, so the repeated autumn hour stays apart. An
    hour with no price at all is absent. Two different prices for one interval are an error.
    """
    if stamp not in ("start", "end"):
        raise ValueError(f"stamp must be 'start' or 'end', not {stamp!r}")
    if minutes <= 0 or 60 % minutes:
        raise ValueError(f"{minutes}-minute intervals do not fill an hour")
    times = prices["Interval Start"]
    if getattr(times.dtype, "tz", None) is None:
        raise ValueError("Interval Start has no time zone, so its hours cannot be placed")
    step = timedelta(minutes=minutes)
    start = times.dt.tz_convert("UTC") - (step if stamp == "end" else timedelta(0))
    frame = (
        pd.DataFrame(
            {
                "location": prices["Location"].astype(str),
                "start": start,
                "price": pd.to_numeric(prices["LMP"]),
            }
        )
        .dropna(subset=["price"])
        .drop_duplicates()
    )
    clash = frame[frame.duplicated(["location", "start"])]
    if len(clash):
        row = clash.iloc[0]
        raise ValueError(
            f"{len(clash)} interval(s) have two different prices, first {row['location']} at "
            f"{row['start']}: two versions, or two balancing areas, in one table"
        )
    frame["hour_start"] = frame["start"].dt.floor("h")
    offset = frame["start"] - frame["hour_start"]
    if (offset % step != timedelta(0)).any():
        raise ValueError(f"some intervals do not start on a {minutes}-minute mark")
    n = 60 // minutes
    frame["slot"] = offset // step
    wide = frame.pivot(index=["location", "hour_start"], columns="slot", values="price")
    values = wide.reindex(columns=range(n)).to_numpy(dtype=float)
    present = ~np.isnan(values)
    weights = present.astype(float)
    if split_missing:
        weights = np.array([split_weights(tuple(row)) for row in present.tolist()])
        weights = weights.reshape(present.shape)
    usable = present.any(axis=1) if split_missing else present.all(axis=1)
    price = np.where(usable, (np.nan_to_num(values) * weights).sum(axis=1) / n, np.nan)
    return pd.DataFrame({"price": price, "intervals": present.sum(axis=1)}, index=wide.index)


# ------------------------------------------------------------------ alignment


def spread_table(
    day_ahead: pd.DataFrame,
    real_time: pd.DataFrame,
    *,
    tz: str,
    first: date,
    last: date,
    locations: Sequence[str],
    minutes: int = 60,
    stamp: str = "start",
    split_missing: bool = False,
) -> pd.DataFrame:
    """One row per location and market hour, whether or not both prices exist.

    `status` is `ok`, or says what is missing. `spread` is real time minus day ahead, $/MWh, and
    empty unless the hour is used. `minutes`, `stamp` and `split_missing` describe the real-time
    prices, as in `to_hourly`. Prices outside the period are ignored.
    """
    if not locations:
        raise ValueError("name at least one location")
    hours = market_hours(first, last, tz)
    names = pd.DataFrame({"location": list(dict.fromkeys(locations))})
    table = names.merge(hours, how="cross")
    keys = ["location", "hour_start"]
    da = to_hourly(day_ahead)["price"].rename("day_ahead").reset_index()
    rt = to_hourly(real_time, minutes=minutes, stamp=stamp, split_missing=split_missing)
    rt = rt.rename(columns={"price": "real_time", "intervals": "rt_intervals"}).reset_index()
    for side in (da, rt):
        side["hour_start"] = side["hour_start"].astype(table["hour_start"].dtype)
        table = table.merge(side, on=keys, how="left", validate="one_to_one")
    table["rt_intervals"] = table["rt_intervals"].fillna(0).astype(int)
    # The mean of twelve equal prices can differ from them in the 15th digit, which is no spread.
    table["spread"] = (table["real_time"] - table["day_ahead"]).round(6)

    no_da = table["day_ahead"].isna()
    found = table["rt_intervals"]
    table["status"] = np.select(
        [no_da & (found == 0), no_da, found == 0, table["real_time"].isna(), found < 60 // minutes],
        [NEITHER, NO_DA, NO_RT, PART, SPLIT],
        default=OK,
    )
    return table


def gaps(table: pd.DataFrame) -> pd.DataFrame:
    """Every run of hours that is not plain `ok`: what is missing, from, to, hours, where.

    Locations that share the same run share one line. An empty result means a complete period.
    """
    runs: dict[tuple[str, str, str, int], list[str]] = {}
    for location, part in table.groupby("location", sort=False):
        part = part.sort_values("hour_start")
        run = (part["status"] != part["status"].shift()).cumsum()
        for _, hours in part[part["status"] != OK].groupby(run):
            ends = [
                hour_label(r.operating_day, r.hour_ending, r.repeated)
                for r in hours.iloc[[0, -1]].itertuples()
            ]
            key = (hours["status"].iloc[0], ends[0], ends[1], len(hours))
            runs.setdefault(key, []).append(str(location))
    rows = [(*key, ", ".join(where)) for key, where in runs.items()]
    out = pd.DataFrame(rows, columns=["status", "from", "to", "hours", "locations"])
    return out.sort_values(["from", "status"], ignore_index=True)


def clock_change_days(table: pd.DataFrame) -> dict[date, int]:
    """Operating days that do not have 24 hours, with the number they have."""
    counts = table.drop_duplicates("hour_start").groupby("operating_day").size()
    return {day: int(n) for day, n in counts.items() if n != 24}


# ------------------------------------------------------------------ distribution


def day_bootstrap(
    spread: Sequence[float],
    day: Sequence[Any],
    *,
    draws: int = 2000,
    level: float = 0.95,
    seed: int = 0,
) -> dict[str, float]:
    """Percentile interval for the mean spread and for the share of hours with real time above.

    Hours of one day share weather, outages and the same day-ahead schedule, so they are not
    separate observations. Each draw takes as many operating days as there are, with replacement,
    and keeps every hour of a drawn day together. A day with missing hours counts with the hours
    it has. Days are treated as independent of each other: a cold spell or an outage that lasts
    several days makes the true uncertainty larger than this interval. `day_correlation` shows
    how far that is from the truth.

    Fewer than `MIN_DAYS` days gives no interval. The same seed gives the same result.
    """
    if not 0 < level < 1:
        raise ValueError(f"level must be between 0 and 1, not {level}")
    names = ("mean_low", "mean_high", "above_low", "above_high")
    hours = pd.DataFrame({"spread": np.asarray(spread, dtype=float), "day": list(day)})
    hours = hours.dropna(subset=["spread"])
    days = (
        hours.assign(above=hours["spread"] > 0)
        .groupby("day")
        .agg(total=("spread", "sum"), above=("above", "sum"), n=("spread", "size"))
    )
    count = len(days)
    if count < MIN_DAYS:
        return dict.fromkeys(names, float("nan"))
    rng = np.random.default_rng(seed)
    times_drawn = rng.multinomial(count, np.full(count, 1 / count), size=draws)
    n = times_drawn @ days["n"].to_numpy()
    tails = [(1 - level) / 2, (1 + level) / 2]
    ends = [
        np.quantile(times_drawn @ days[c].to_numpy(dtype=float) / n, tails)
        for c in ("total", "above")
    ]
    return dict(zip(names, map(float, np.concatenate(ends)), strict=True))


def day_correlation(spread: Sequence[float], day: Sequence[date]) -> float:
    """Correlation between one day's mean spread and the next day's.

    `day_bootstrap` takes it to be zero. When it is r, the error of a long period's mean is about
    `too_narrow(r)` times what the interval says. NaN with fewer than `MIN_DAYS` pairs of
    neighboring days, or when the daily means never change.
    """
    daily = pd.Series(np.asarray(spread, dtype=float), index=pd.to_datetime(list(day)))
    daily = daily.groupby(level=0).mean().dropna()
    following = daily.reindex(daily.index + timedelta(days=1)).to_numpy()
    pair = ~np.isnan(following)
    today, tomorrow = daily.to_numpy()[pair], following[pair]
    if pair.sum() < MIN_DAYS or np.ptp(today) == 0 or np.ptp(tomorrow) == 0:
        return float("nan")
    return float(np.corrcoef(today, tomorrow)[0, 1])


def too_narrow(correlation: float) -> float:
    r"""Factor $\sqrt{(1 + r) / (1 - r)}$ by which day-to-day correlation r widens the true error.

    For a series in which each day keeps the share r of the day before (first-order
    autoregression) and a long period.
    """
    if correlation >= 1:
        return float("inf")
    return float(np.sqrt((1 + correlation) / (1 - correlation)))


def distribution(
    table: pd.DataFrame,
    by: Iterable[str] = (),
    *,
    draws: int = 2000,
    level: float = 0.95,
    seed: int = 0,
) -> pd.DataFrame:
    """Describe the spreads per location, split by `month`, `hour_ending`, both or neither.

    expected    hours in the period            used     hours with a spread
    missing     expected minus used            days     operating days with a used hour
    mean, median, p5, p25, p75, p95            $/MWh, real time minus day ahead
    above       share of used hours with real time above day ahead; a tie is not above
    *_low, *_high                              `day_bootstrap` interval of the mean and share

    A group whose hours are all missing keeps its row, with empty statistics. The repeated autumn
    hour counts under hour ending 2. Quantiles interpolate linearly between sorted values.
    """
    by = list(by)
    unknown = set(by) - {"month", "hour_ending"}
    if unknown:
        raise ValueError(f"cannot split by {', '.join(sorted(unknown))}")
    rows = []
    for name, group in table.groupby(["location", *by], sort=True):
        used = group[group["status"].isin(USED)]
        spread = used["spread"]
        rows.append(
            {
                **dict(zip(["location", *by], name, strict=True)),
                "expected": len(group),
                "used": len(used),
                "missing": len(group) - len(used),
                "days": used["operating_day"].nunique(),
                "mean": spread.mean(),
                "median": spread.median(),
                **{label: spread.quantile(q) for label, q in QUANTILES.items()},
                "above": (spread > 0).mean() if len(used) else float("nan"),
                **day_bootstrap(spread, used["operating_day"], draws=draws, level=level, seed=seed),
            }
        )
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ files


def isone_hour_start(day: date, label: str) -> datetime:
    """Start of an ISO-NE hour, UTC, from the file's own label: 01 to 24, and 02X in autumn.

    The label settles which of the two autumn hours a row is, even if the other is missing.
    A label the day does not have, such as 03 on the spring change day, is an error.
    """
    zone = ZoneInfo(MARKET_TZ["isone"])
    second = label.endswith("X")
    hour = int(label.removesuffix("X")) - 1
    local = datetime(day.year, day.month, day.day, hour, tzinfo=zone, fold=int(second))
    instant = local.astimezone(ZoneInfo("UTC"))
    exists = instant.astimezone(zone).replace(tzinfo=None) == local.replace(tzinfo=None)
    twice = local.replace(fold=0).utcoffset() != local.replace(fold=1).utcoffset()
    if not exists or (second and not twice):
        raise ValueError(f"{day} has no hour ending {label} in ISO-NE's clock")
    return instant


def isone_prices(url: str, day: date, http: httpx.Client) -> pd.DataFrame:
    """Read one of ISO-NE's daily hourly price files, day-ahead or final real-time.

    gridstatus 0.37 reads the preliminary real-time file for every date, and that file can miss
    hours. The site wants a session, so a public page is opened first, and it then redirects to
    the file. A day that is not out answers 200 with a sentence instead of a table. The last line
    of a file gives its row count, which catches a download that was cut short.
    """
    for _ in range(2):
        if not http.cookies:
            http.get(ISONE_PAGE).raise_for_status()
        reply = http.get(url, follow_redirects=True)
        if reply.status_code == 200:
            break
        http.cookies.clear()
    reply.raise_for_status()
    if "No data exists" in reply.text[:200]:
        raise NotPublished("ISO-NE has no data for this day")

    rows = [r for r in csv.reader(io.StringIO(reply.text)) if r]
    data = [r for r in rows if r[0] == "D"]
    header = next((r for r in rows if r[0] == "H"), [])
    trailer = rows[-1] if rows and rows[-1][0] == "T" else None
    if trailer is None or trailer[1] != f"{len(data)} lines":
        said = trailer[1] if trailer else "no closing line"
        raise UsgridError(f"incomplete file: {len(data)} rows, and the file says {said}")
    frame = pd.DataFrame(data, columns=header)
    if set(frame["Date"]) != {f"{day:%m/%d/%Y}"}:
        raise UsgridError(f"the file holds {', '.join(sorted(set(frame['Date'])))}, not {day}")
    starts = {h: isone_hour_start(day, h) for h in frame["Hour Ending"].unique()}
    return pd.DataFrame(
        {
            "Interval Start": pd.to_datetime(frame["Hour Ending"].map(starts), utc=True),
            "Location": frame["Location Name"],
            "LMP": pd.to_numeric(frame["Locational Marginal Price"], errors="coerce"),
        }
    )


@dataclass(frozen=True)
class File:
    """What happened to one day's file. `error` is None when it was read."""

    side: str
    day: date
    key: str
    fetched_at: datetime | None = None
    error: str | None = None


@dataclass(frozen=True)
class Report:
    """The hours of a period and the files behind them."""

    market: Market
    first: date
    last: date
    table: pd.DataFrame
    files: tuple[File, ...]

    @property
    def failed(self) -> tuple[File, ...]:
        return tuple(f for f in self.files if f.error)


def _why(exc: Exception) -> str:
    if isinstance(exc, NotPublished) or _not_found(exc):
        return f"not published ({exc})"
    return " ".join(f"{type(exc).__name__}: {exc}".split())


def _stored(ledger: Ledger, key: str, params: dict[str, str]) -> tuple[pd.DataFrame, dict] | None:
    """The last copy in the ledger, unless its file is gone or is not the one recorded."""
    entry = _latest(ledger, key, params)
    path = ledger.root / entry["path"] if entry else None
    if path is None or not path.is_file():
        return None
    if hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
        return None
    return pd.read_parquet(path), entry


def _read(
    feed: Feed,
    day: date,
    client: USGrid,
    http: httpx.Client,
    ledger: Ledger,
    refresh: bool,
    timeout: float,
) -> tuple[pd.DataFrame, datetime]:
    """The stored copy of a day's file, or a fresh one that is then stored."""
    params = {"date": day.isoformat()}
    stored = None if refresh else _stored(ledger, feed.key, params)
    if stored:
        frame, entry = stored
    else:
        if feed.direct:
            frame = isone_prices(feed.url.format(day=day), day, http)
        else:
            frame = _within(timeout, lambda: client.call(feed.key, day.isoformat(), **feed.params))
        entry = ledger.record(feed.key, frame, params)
    return frame, datetime.fromisoformat(entry["fetched_at"])


def monitor(
    market: str,
    locations: Sequence[str] | None = None,
    *,
    first: date,
    last: date,
    ledger: Ledger | None = None,
    client: USGrid | None = None,
    http: httpx.Client | None = None,
    refresh: bool = False,
    timeout: float = TIMEOUT_SECONDS,
) -> Report:
    """Fetch day-ahead and real-time prices for a period and line them up.

    locations  hub or node names as the operator writes them; default the market's hubs
    first,last operating days, both included
    refresh    fetch again even if the ledger has the day, for example after a price correction

    A day that cannot be read does not stop the run: its hours are gaps in the table and its
    error is in `Report.files`. A location that is in no file is an error, since it is a typo.
    """
    if market not in MARKETS:
        raise UsgridError(f"Unknown market {market!r}. Known: {', '.join(MARKETS)}")
    m = MARKETS[market]
    if last < first:
        raise ValueError(f"the last operating day, {last}, is before the first, {first}")
    wanted = list(dict.fromkeys(locations or m.hubs))
    ledger = ledger or Ledger()
    client = client or USGrid()
    own_http = http is None
    http = http or httpx.Client(timeout=timeout)
    files: list[File] = []
    known: set[str] = set()
    empty = pd.DataFrame(
        {
            "Interval Start": pd.DatetimeIndex([], tz="UTC"),
            "Location": pd.Series(dtype=str),
            "LMP": pd.Series(dtype=float),
        }
    )
    sides = {"day-ahead": (m.day_ahead, [empty]), "real-time": (m.real_time, [empty])}
    try:
        for n in range((last - first).days + 1):
            day = first + timedelta(days=n)
            for side, (feed, frames) in sides.items():
                try:
                    frame, at = _read(feed, day, client, http, ledger, refresh, timeout)
                except Exception as exc:  # one bad day must not hide the others
                    files.append(File(side, day, feed.key, error=_why(exc)))
                    continue
                files.append(File(side, day, feed.key, fetched_at=at))
                known.update(frame["Location"].unique())
                picked = frame.loc[frame["Location"].isin(wanted), list(empty.columns)]
                utc = pd.to_datetime(picked["Interval Start"], utc=True)
                frames.append(picked.assign(**{"Interval Start": utc}))
    finally:
        if own_http:
            http.close()

    missing = [name for name in wanted if name not in known]
    if known and missing:
        near = {n for name in missing for n in _similar(name, known)}
        hint = f" Similar names: {', '.join(sorted(near))}." if near else ""
        raise UnknownLocation(f"{market} has no location {', '.join(missing)}.{hint}")
    da, rt = (
        pd.concat([f for f in frames if len(f)] or [empty], ignore_index=True)
        for _, frames in sides.values()
    )
    table = spread_table(
        da, rt, tz=m.tz, first=first, last=last, locations=wanted, minutes=m.real_time.minutes
    )
    return Report(m, first, last, table, tuple(files))


def _similar(name: str, known: set[str]) -> list[str]:
    part = [k for k in sorted(known) if name.lower() in k.lower()]
    return (part or difflib.get_close_matches(name.upper(), sorted(known), n=5, cutoff=0.5))[:5]
