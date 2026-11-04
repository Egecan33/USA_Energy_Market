"""Invariant checks that teach how a US price file is built, and catch broken fetches.

Each check returns a plain dict so the CLI can print it and a test can assert on it.
`expected_intervals` needs only the standard library; the frame checks need pandas.

Column names follow gridstatus' normalized LMP frames: `Interval Start`, `Location`,
`LMP`, `Energy`, `Congestion`, `Loss` (CAISO adds `GHG`).
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

# Operator market-time conventions from the EPTR report, "Kimlik ve zaman kuralları".
# MISO keeps EST all year, so its market day is always 24 hours.
MARKET_TZ = {
    "pjm": "America/New_York",
    "miso": "Etc/GMT+5",
    "ercot": "America/Chicago",
    "spp": "America/Chicago",
    "caiso": "America/Los_Angeles",
    "nyiso": "America/New_York",
    "isone": "America/New_York",
}


def expected_intervals(day: date, tz: str, minutes: int) -> int:
    """Intervals in one local market day. A fall-back day has 25 hours: 300 five-minute
    intervals, not 288. A spring-forward day has 23 hours: 276."""
    zone = ZoneInfo(tz)
    start = datetime(day.year, day.month, day.day, tzinfo=zone)
    nxt = day + timedelta(days=1)
    end = datetime(nxt.year, nxt.month, nxt.day, tzinfo=zone)
    seconds = (end.astimezone(ZoneInfo("UTC")) - start.astimezone(ZoneInfo("UTC"))).total_seconds()
    return int(seconds // (minutes * 60))


def lmp_components(frame, tolerance: float = 0.01, extra: tuple[str, ...] = ()) -> dict:
    """Check LMP = Energy + Congestion + Loss (+ extra columns such as CAISO's GHG).

    ISO-NE's 2026-10-01 files held this with zero error on 28,968 rows. ERCOT publishes no
    components, so the check reports `skipped` there instead of failing.
    """
    parts = ["Energy", "Congestion", "Loss", *extra]
    missing = [c for c in ["LMP", *parts] if c not in frame.columns]
    if missing:
        return {"check": "lmp_components", "status": "skipped", "missing": missing}
    rows = frame.dropna(subset=["LMP", *parts])
    error = (rows["LMP"] - rows[parts].sum(axis=1)).abs()
    failing = int((error > tolerance).sum())
    return {
        "check": "lmp_components",
        "status": "ok" if failing == 0 else "fail",
        "rows": int(len(rows)),
        "failing": failing,
        "max_abs_error": float(error.max()) if len(rows) else 0.0,
        "tolerance": tolerance,
    }


def interval_counts(
    frame,
    operator: str,
    minutes: int,
    time_col: str = "Interval Start",
    location_col: str = "Location",
) -> dict:
    """Count intervals per location per local market day and compare with the expected
    number. Catches dropped days, duplicated revisions and daylight-saving mistakes."""
    tz = MARKET_TZ[operator]
    times = frame[time_col]
    local = times.dt.tz_convert(tz) if times.dt.tz is not None else times.dt.tz_localize(tz)
    days = local.dt.date
    counts = frame.assign(_day=days).groupby(["_day", location_col]).size()
    problems = []
    for (day, location), n in counts.items():
        want = expected_intervals(day, tz, minutes)
        if n != want:
            problems.append({"day": str(day), "location": location, "rows": int(n), "want": want})
    return {
        "check": "interval_counts",
        "status": "ok" if not problems else "fail",
        "groups": int(len(counts)),
        "problems": problems[:20],
        "problem_count": len(problems),
    }


def duplicates(frame, keys: tuple[str, ...] = ("Interval Start", "Location", "Market")) -> dict:
    """Duplicate rows on the natural key usually mean two revisions were concatenated."""
    present = [k for k in keys if k in frame.columns]
    n = int(frame.duplicated(subset=present).sum())
    return {"check": "duplicates", "status": "ok" if n == 0 else "fail", "keys": present,
            "duplicates": n}
