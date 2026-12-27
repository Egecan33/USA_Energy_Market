"""Daily snapshot of the datasets that lose earlier versions.

`run()` walks `PLAN`, fetches each feed for the market days that matter now, and records a
vintage in the ledger when the content differs from the last one stored for that key and day.
Each fetch stands alone: an error or a hung host costs one row of the result, not the run.

Every row ends in one of three states:

    ok       a new vintage was stored
    skipped  nothing to store: unchanged, not published yet, or already replaced by the final
    failed   the version should have been there and was not stored

`compare_day()` pairs MISO's preliminary prices with the final ones for the same market day.
"""

from __future__ import annotations

import hashlib
import io
import os
import threading
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import UTC, date, datetime, time, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from usgrid import catalog
from usgrid.checks import MARKET_TZ
from usgrid.client import EmptyResult, USGrid
from usgrid.env import load_keys
from usgrid.ledger import Ledger

TIMEOUT_SECONDS = 180
# A preliminary day whose final never appeared is no longer asked for after this many days.
FINAL_WINDOW_DAYS = 30


@dataclass(frozen=True)
class Feed:
    """One catalog key and the market days to ask for, as offsets from the operator's today.

    days      empty means the source serves one current page and takes no date
    due       time after the start of the market day by which the version must be out;
              a 404 before that is "not out yet", after it a failure
    final_of  ask only for days whose vintage of this other key still lacks a final
    vanishes  the source removes the file, so a 404 on an older day is expected
    """

    key: str
    why: str
    days: tuple[int, ...] = ()
    due: timedelta = timedelta(0)
    final_of: str | None = None
    vanishes: bool = False


PLAN: tuple[Feed, ...] = (
    Feed(
        "miso-rt-lmp-hourly-prelim",
        "Deleted when the final file appears (catalog). Checked 2026-12-27: prelim files were "
        "up for 12-23 to 12-26 only, finals up to 12-22, and no day had both.",
        days=(-1, -2, -3, -4, -5),
        due=timedelta(hours=36),
        vanishes=True,
    ),
    Feed(
        "miso-rt-lmp-hourly-final",
        "Not lost, but it is the other half of the prelim/final pair. Asked for only on days "
        "with a stored prelim and no stored final.",
        due=timedelta(days=12),
        final_of="miso-rt-lmp-hourly-prelim",
    ),
    Feed(
        "isone-load-forecast",
        "Overwritten in place several times a day. Checked 2026-12-27: each hour came back with "
        "one creation time, the latest, and there is no way to ask for an earlier one.",
        days=(0, 1),
    ),
    Feed(
        "eia-daily-spots-futures",
        "One page showing the latest close only (catalog); gridstatus notes the prices are "
        "'not persisted'.",
    ),
    Feed(
        "isone-rt-lmp-hourly",
        "Rewritten through the operating day; the final is a separate file that gridstatus "
        "does not read. Checked 2026-12-27: old prelim files stay up (2025-06-01 answered), so "
        "this guards against a later change, not a known deletion.",
        days=(-1, -2, -3),
        due=timedelta(hours=30),
    ),
    Feed(
        "miso-wind-forecast",
        "One file per day, posted about 18:50 EST. Checked 2026-12-27: dated files stay up "
        "(2025-06-01 answered), so this too is a guard and not a rescue.",
        days=(-1, -2, -3),
        due=timedelta(hours=36),
    ),
)

# preliminary key -> final key
PAIRS = {f.final_of: f.key for f in PLAN if f.final_of}


@dataclass(frozen=True)
class Row:
    key: str
    day: date | None
    status: str
    detail: str
    rows: int | None = None


def market_today(operator: str, now: datetime) -> date:
    """Today on the operator's clock, which is not always today on this machine's clock."""
    return now.astimezone(ZoneInfo(MARKET_TZ[operator])).date()


def _params(day: date | None) -> dict[str, str]:
    return {} if day is None else {"date": day.isoformat()}


def _latest(ledger: Ledger, key: str, params: dict[str, str]) -> dict[str, Any] | None:
    entries = [e for e in ledger.entries(key) if e["params"] == params]
    return max(entries, key=lambda e: e["fetched_at"], default=None)


def _stored_days(ledger: Ledger, key: str) -> set[date]:
    params = [e["params"] for e in ledger.entries(key)]
    return {date.fromisoformat(p["date"]) for p in params if set(p) == {"date"}}


def feed_days(feed: Feed, ledger: Ledger, now: datetime) -> list[date | None]:
    if feed.final_of:
        today = market_today(catalog.get(feed.key).operator, now)
        waiting = _stored_days(ledger, feed.final_of) - _stored_days(ledger, feed.key)
        return sorted(d for d in waiting if 0 < (today - d).days <= FINAL_WINDOW_DAYS)
    if not feed.days:
        return [None]
    today = market_today(catalog.get(feed.key).operator, now)
    return [today + timedelta(days=n) for n in feed.days]


def _factory(dataset: catalog.Dataset) -> Any:
    """The client's own factory, except for EIA pages that need no key.

    gridstatus' `EIA()` refuses to start without a key even for the public daily prices page,
    whose request never sends one.
    """
    if dataset.operator == "eia" and not dataset.env:
        import gridstatus

        load_keys(["EIA_API_KEY"])
        return gridstatus.EIA(api_key=os.environ.get("EIA_API_KEY", ""))
    return USGrid._default_factory(dataset)


def _within(seconds: float, func: Callable[[], Any]) -> Any:
    """Run `func` with a time limit. gridstatus sets no timeout on most requests.

    The worker only fetches; the caller writes to the ledger, so an abandoned worker cannot
    store anything late.
    """
    box: dict[str, Any] = {}

    def work() -> None:
        try:
            box["value"] = func()
        except Exception as exc:
            box["error"] = exc

    worker = threading.Thread(target=work, daemon=True)
    worker.start()
    worker.join(seconds)
    if worker.is_alive():
        raise TimeoutError(f"no answer within {seconds:g} s")
    if "error" in box:
        raise box["error"]
    return box["value"]


def _as_frame(key: str, value: Any) -> Any:
    """gridstatus returns the EIA daily page as a dict of tables; stack them into one frame."""
    if not isinstance(value, dict):
        return value
    import pandas as pd

    empty = [name for name, table in value.items() if len(table) == 0]
    if empty:
        raise EmptyResult(f"{key}: no rows in {', '.join(empty)}.")
    return pd.concat([t.assign(table=name) for name, t in value.items()], ignore_index=True)


def _unchanged(ledger: Ledger, entry: dict[str, Any], frame: Any) -> bool:
    """True if `frame` holds the same rows as the stored vintage, in any order."""
    import pandas as pd

    buffer = io.BytesIO()
    frame.to_parquet(buffer, index=False)
    if hashlib.sha256(buffer.getvalue()).hexdigest() == entry["sha256"]:
        return True
    try:
        old = pd.read_parquet(ledger.root / entry["path"])
    except Exception:  # missing or damaged file: storing it again is the safe answer
        return False
    new = pd.read_parquet(buffer)  # same round trip as `old`, so dtypes are comparable
    if list(old.columns) != list(new.columns) or len(old) != len(new):
        return False
    hashes = [pd.util.hash_pandas_object(f, index=False).sort_values() for f in (old, new)]
    return bool((hashes[0].to_numpy() == hashes[1].to_numpy()).all())


def _not_found(exc: Exception) -> bool:
    return getattr(exc, "code", None) == 404 or type(exc).__name__ == "NoDataFoundException"


def _missing_row(feed: Feed, day: date, stored: bool, now: datetime, exc: Exception) -> Row:
    """Say what a 404 means for this feed and day."""
    operator = catalog.get(feed.key).operator
    start = datetime.combine(day, time(), ZoneInfo(MARKET_TZ[operator]))
    due = (start + feed.due).astimezone(UTC)
    if now < due:
        return Row(feed.key, day, "skipped", f"not out yet; overdue after {due:%Y-%m-%d %H:%M}Z")
    if feed.vanishes and (market_today(operator, now) - day).days > 1:
        note = "a vintage is stored" if stored else "never stored, cannot be recovered"
        return Row(feed.key, day, "skipped", f"no longer served; {note}")
    return Row(feed.key, day, "failed", f"overdue since {due:%Y-%m-%d %H:%M}Z: {exc}")


def _capture(
    feed: Feed, day: date | None, client: USGrid, ledger: Ledger, now: datetime, timeout: float
) -> Row:
    params = _params(day)
    stored = None
    try:
        stored = _latest(ledger, feed.key, params)
        fetched = _within(timeout, lambda: client.call(feed.key, params.get("date")))
        frame = _as_frame(feed.key, fetched)
        if stored and _unchanged(ledger, stored, frame):
            when = datetime.fromisoformat(stored["fetched_at"])
            return Row(feed.key, day, "skipped", f"same as {when:%Y-%m-%d %H:%M}Z", len(frame))
        entry = ledger.record(feed.key, frame, params)
    except Exception as exc:  # one bad feed must not stop the rest
        if day is not None and _not_found(exc):
            return _missing_row(feed, day, stored is not None, now, exc)
        return Row(feed.key, day, "failed", " ".join(f"{type(exc).__name__}: {exc}".split()))
    return Row(feed.key, day, "ok", "new version" if stored else "first vintage", entry["rows"])


def run(
    ledger: Ledger | None = None,
    client: USGrid | None = None,
    only: Iterable[str] | None = None,
    timeout: float = TIMEOUT_SECONDS,
) -> list[Row]:
    """Fetch every planned feed and store what changed. Never raises for a failed feed."""
    ledger = ledger or Ledger()
    client = client or USGrid(factory=_factory)
    wanted = set(only or ())
    unknown = wanted - {f.key for f in PLAN}
    if unknown:
        raise KeyError(f"Not in the snapshot plan: {', '.join(sorted(unknown))}")
    now = ledger.clock()
    return [
        _capture(feed, day, client, ledger, now, timeout)
        for feed in PLAN
        if not wanted or feed.key in wanted
        for day in feed_days(feed, ledger, now)
    ]


def compare(prelim: Any, final: Any, value: str = "LMP", tolerance: float = 0.005) -> dict:
    """Match two versions of a price file on interval and location, and size the changes.

    A price counts as changed when it moved by more than `tolerance`; the default is half a
    cent, below the precision the operators publish. Change means final minus preliminary.
    """
    keys = ["Interval Start", "Location"]
    old, new = (f[[*keys, value]].dropna(subset=[value]) for f in (prelim, final))
    both = old.merge(new, on=keys, how="outer", suffixes=("_prelim", "_final"),
                     indicator=True, validate="one_to_one")
    matched = both[both["_merge"] == "both"]
    change = matched[f"{value}_final"] - matched[f"{value}_prelim"]
    moved = change[change.abs() > tolerance]
    result = {
        "value": value,
        "matched": int(len(matched)),
        "only_prelim": int((both["_merge"] == "left_only").sum()),
        "only_final": int((both["_merge"] == "right_only").sum()),
        "changed": int(len(moved)),
        "changed_share": len(moved) / len(matched) if len(matched) else 0.0,
        "mean_abs_change": float(moved.abs().mean()) if len(moved) else 0.0,
        "median_abs_change": float(moved.abs().median()) if len(moved) else 0.0,
        "max_abs_change": float(moved.abs().max()) if len(moved) else 0.0,
        "largest": None,
    }
    if len(moved):
        top = matched.loc[moved.abs().idxmax()]
        result["largest"] = {
            "location": top["Location"],
            "interval_start": top["Interval Start"].isoformat(),
            "prelim": float(top[f"{value}_prelim"]),
            "final": float(top[f"{value}_final"]),
        }
    return result


def paired_days(ledger: Ledger, prelim_key: str = "miso-rt-lmp-hourly-prelim") -> list[date]:
    """Market days with both versions in the ledger."""
    return sorted(_stored_days(ledger, prelim_key) & _stored_days(ledger, PAIRS[prelim_key]))


def compare_day(
    ledger: Ledger, day: date, prelim_key: str = "miso-rt-lmp-hourly-prelim"
) -> dict:
    """Compare the last stored preliminary vintage of `day` with its last stored final."""
    now = ledger.clock()
    prelim, final = (
        ledger.as_of(key, now, **_params(day)) for key in (prelim_key, PAIRS[prelim_key])
    )
    return {"day": day.isoformat(), **compare(prelim, final)}
