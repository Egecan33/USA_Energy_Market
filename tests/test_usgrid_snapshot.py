"""The daily snapshot: what is stored, what a 404 means, and prelim/final comparison."""

import threading
from datetime import UTC, date, datetime, timedelta
from urllib.error import HTTPError

import pandas as pd
import pytest
from typer.testing import CliRunner

from usgrid import catalog, snapshot
from usgrid.cli import app
from usgrid.client import USGrid
from usgrid.ledger import Ledger

PRELIM, FINAL = "miso-rt-lmp-hourly-prelim", "miso-rt-lmp-hourly-final"
NOW = datetime(2026, 12, 27, 21, 0, tzinfo=UTC)  # 16:00 EST
YESTERDAY = "2026-12-26"


def prices(day, values):
    start = pd.Timestamp(day, tz="EST")
    return pd.DataFrame({
        "Interval Start": pd.date_range(start, periods=len(values), freq="h"),
        "Location": "HUB",
        "LMP": values,
    })


def not_found():
    return HTTPError("https://example.test/file.csv", 404, "Not Found", None, None)


class FakeMISO:
    def __init__(self):
        self.prelim, self.final, self.asked = {}, {}, []

    def _file(self, kind, date):
        self.asked.append((kind, date))
        files = getattr(self, kind)
        if date not in files:
            raise not_found()
        return files[date]

    def get_lmp_real_time_hourly_prelim(self, date, end=None, verbose=False):
        return self._file("prelim", date)

    def get_lmp_real_time_hourly_final(self, date, end=None, verbose=False):
        return self._file("final", date)

    def get_wind_forecast(self, date, verbose=False):
        return pd.DataFrame({"MISO": [100.0], "day": [date]})


class FakeISONE:
    def get_lmp_real_time_hourly(self, date, end=None, verbose=False):
        return prices(date, [30.0, 31.0])

    def get_load_forecast(self, date, end=None, verbose=False):
        return pd.DataFrame({"Load Forecast": [15000], "day": [date]})


class FakeEIA:
    gas_rows = 1

    def get_daily_spots_and_futures(self, verbose=False):
        return {
            "petroleum": pd.DataFrame({"price": [86.64]}),
            "natural_gas": pd.DataFrame({"natural_gas_price": [1.4] * self.gas_rows}),
        }


class World:
    """Fake operators, a ledger with a clock the test can move, and a client over both."""

    def __init__(self, root):
        self.now = NOW
        self.miso, self.isone, self.eia = FakeMISO(), FakeISONE(), FakeEIA()
        self.ledger = Ledger(root, clock=self.tick)
        self.backends = {"MISO": self.miso, "ISONE": self.isone, "EIA": self.eia}
        self.client = USGrid(factory=lambda d: self.backends[d.backend.cls])

    def tick(self):
        """The ledger names files by fetch time, so two records must not share one."""
        self.now += timedelta(microseconds=1)
        return self.now

    def run(self, *only, **kw):
        rows = snapshot.run(self.ledger, self.client, only=only, **kw)
        return {(r.key, str(r.day)): r for r in rows}


@pytest.fixture
def world(tmp_path):
    w = World(tmp_path)
    w.miso.prelim = {f"2026-12-{d}": prices(f"2026-12-{d}", [20.0, 21.0]) for d in range(23, 27)}
    return w


def test_plan_names_real_catalog_keys_and_says_why():
    keys = [f.key for f in snapshot.PLAN]
    assert len(keys) == len(set(keys))
    for feed in snapshot.PLAN:
        assert catalog.get(feed.key)
        assert feed.why
    assert snapshot.PAIRS == {PRELIM: FINAL}


def test_run_stores_a_dated_vintage_of_every_feed(world):
    rows = world.run()
    assert {r.status for r in rows.values()} == {"ok", "skipped"}
    assert {k for (k, _), r in rows.items() if r.status == "ok"} == (
        {f.key for f in snapshot.PLAN} - {FINAL}
    )
    entry = world.ledger.entries(PRELIM)[0]
    assert entry["params"] == {"date": YESTERDAY}
    assert entry["fetched_at"].startswith("2026-12-27T21:00")
    assert entry["path"].startswith(f"{PRELIM}/")  # forward slash on Windows too
    eia = world.ledger.as_of("eia-daily-spots-futures", world.now)
    assert list(eia["table"]) == ["petroleum", "natural_gas"]


def test_unchanged_content_is_not_stored_twice(world):
    world.run()
    before = world.ledger.entries()
    world.now += timedelta(hours=2)
    world.miso.prelim[YESTERDAY] = world.miso.prelim[YESTERDAY].iloc[::-1]  # same rows, new order
    rows = world.run()
    assert {r.status for r in rows.values()} == {"skipped"}
    assert rows[PRELIM, YESTERDAY].detail == "same as 2026-12-27 21:00Z"
    assert world.ledger.entries() == before


def test_changed_content_is_a_new_vintage_and_the_old_one_stays(world):
    world.run(PRELIM)
    first = world.now
    world.now += timedelta(hours=2)
    world.miso.prelim[YESTERDAY] = prices(YESTERDAY, [20.0, 99.0])
    row = world.run(PRELIM)[PRELIM, YESTERDAY]
    assert (row.status, row.detail) == ("ok", "new version")
    old = world.ledger.as_of(PRELIM, first, date=YESTERDAY)
    new = world.ledger.as_of(PRELIM, world.now, date=YESTERDAY)
    assert (list(old["LMP"]), list(new["LMP"])) == ([20.0, 21.0], [20.0, 99.0])


def test_a_lost_parquet_file_is_stored_again(world):
    world.run(PRELIM)
    entry = next(e for e in world.ledger.entries(PRELIM) if e["params"]["date"] == YESTERDAY)
    (world.ledger.root / entry["path"]).write_bytes(b"damaged")
    world.miso.prelim[YESTERDAY] = world.miso.prelim[YESTERDAY].iloc[::-1]
    world.now += timedelta(hours=1)
    assert world.run(PRELIM)[PRELIM, YESTERDAY].status == "ok"


def test_one_failure_does_not_stop_the_others(world):
    def broken(date, end=None, verbose=False):
        raise RuntimeError("Failed to get\n   data")

    world.isone.get_load_forecast = broken
    world.eia.gas_rows = 0
    rows = world.run()
    failed = {k: r.detail for (k, _), r in rows.items() if r.status == "failed"}
    assert failed == {
        "isone-load-forecast": "RuntimeError: Failed to get data",
        "eia-daily-spots-futures": (
            "EmptyResult: eia-daily-spots-futures: no rows in natural_gas."
        ),
    }
    assert rows["miso-wind-forecast", YESTERDAY].status == "ok"  # last in the plan


def test_a_hung_host_costs_one_row(world):
    release = threading.Event()

    def hangs(date, end=None, verbose=False):
        release.wait(30)

    world.isone.get_load_forecast = hangs
    try:
        rows = world.run("isone-load-forecast", "miso-wind-forecast", timeout=0.2)
    finally:
        release.set()
    assert "no answer within 0.2 s" in rows["isone-load-forecast", "2026-12-27"].detail
    assert rows["isone-load-forecast", "2026-12-27"].status == "failed"
    assert rows["miso-wind-forecast", YESTERDAY].status == "ok"


def test_what_a_404_means_depends_on_the_day(world):
    rows = world.run(PRELIM)
    gone = rows[PRELIM, "2026-12-22"]
    assert gone.status == "skipped" and "never stored" in gone.detail

    del world.miso.prelim["2026-12-23"], world.miso.prelim[YESTERDAY]
    rows = world.run(PRELIM)
    assert "a vintage is stored" in rows[PRELIM, "2026-12-23"].detail
    assert rows[PRELIM, YESTERDAY].status == "failed"  # noon EST has passed

    world.now = datetime(2026, 12, 27, 16, 59, tzinfo=UTC)  # 11:59 EST
    early = world.run(PRELIM)[PRELIM, YESTERDAY]
    assert early.status == "skipped"
    assert early.detail == "not out yet; overdue after 2026-12-27 17:00Z"


def test_market_day_follows_the_operator_clock():
    late = datetime(2026, 12, 28, 4, 30, tzinfo=UTC)
    assert snapshot.market_today("miso", late) == date(2026, 12, 27)
    assert snapshot.market_today("miso", late + timedelta(minutes=30)) == date(2026, 12, 28)
    summer = datetime(2026, 7, 2, 4, 30, tzinfo=UTC)  # MISO stays on EST, ISO-NE does not
    assert snapshot.market_today("miso", summer) == date(2026, 7, 1)
    assert snapshot.market_today("isone", summer) == date(2026, 7, 2)


def test_final_is_asked_for_only_while_a_stored_prelim_waits(world):
    assert world.run(FINAL) == {}
    world.run(PRELIM)
    world.miso.asked.clear()
    world.miso.final = {"2026-12-23": prices("2026-12-23", [20.0, 25.0])}
    rows = world.run(FINAL)
    assert [d for _, d in world.miso.asked] == [f"2026-12-{d}" for d in range(23, 27)]
    assert rows[FINAL, "2026-12-23"].status == "ok"
    assert rows[FINAL, "2026-12-24"].status == "skipped"
    assert (FINAL, "2026-12-23") not in world.run(FINAL)

    world.now = datetime(2027, 1, 6, tzinfo=UTC)  # 24 December is now past its 12 days
    rows = world.run(FINAL)
    assert rows[FINAL, "2026-12-24"].status == "failed"
    assert rows[FINAL, "2026-12-25"].status == "skipped"
    world.now = datetime(2027, 3, 1, tzinfo=UTC)
    assert world.run(FINAL) == {}


def test_compare_counts_and_sizes_the_changes():
    prelim = prices("2026-12-23", [10.0, 20.0, 30.0, 40.0, None])
    final = prices("2026-12-23", [10.0, 20.004, 31.0, 37.0, 50.0])
    result = snapshot.compare(prelim, final)
    assert (result["matched"], result["changed"], result["changed_share"]) == (4, 2, 0.5)
    assert (result["only_prelim"], result["only_final"]) == (0, 1)
    assert result["mean_abs_change"] == pytest.approx(2.0)
    assert result["max_abs_change"] == pytest.approx(3.0)
    assert result["largest"] == {
        "location": "HUB", "interval_start": "2026-12-23T03:00:00-05:00",
        "prelim": 40.0, "final": 37.0,
    }
    same = snapshot.compare(prelim, prelim)
    assert (same["changed"], same["largest"]) == (0, None)
    with pytest.raises(pd.errors.MergeError):  # two revisions in one frame
        snapshot.compare(pd.concat([prelim, prelim]), final)


def test_compare_day_uses_the_stored_pair(world):
    world.run(PRELIM)
    assert snapshot.paired_days(world.ledger) == []
    world.miso.final = {"2026-12-23": prices("2026-12-23", [20.0, 25.0])}
    world.run(FINAL)
    assert snapshot.paired_days(world.ledger) == [date(2026, 12, 23)]
    result = snapshot.compare_day(world.ledger, date(2026, 12, 23))
    assert (result["day"], result["matched"], result["changed"]) == ("2026-12-23", 2, 1)
    assert result["max_abs_change"] == pytest.approx(4.0)


def test_cli_run_reports_and_sets_the_exit_code(world, monkeypatch):
    monkeypatch.setattr(snapshot, "_factory", lambda d: world.backends[d.backend.cls])
    root = ["--root", str(world.ledger.root)]
    runner = CliRunner()
    good = runner.invoke(app, ["snapshot", "run", "--only", "miso-wind-forecast", *root])
    assert good.exit_code == 0 and "3 ok, 0 failed, 0 skipped" in good.output

    world.eia.gas_rows = 0
    bad = runner.invoke(app, ["snapshot", "run", "--only", "eia-daily-spots-futures",
                              "--only", "miso-wind-forecast", *root])
    assert bad.exit_code == 1 and "0 ok, 1 failed, 3 skipped" in bad.output

    unknown = runner.invoke(app, ["snapshot", "run", "--only", "miso-load", *root])
    assert unknown.exit_code == 2 and not isinstance(unknown.exception, KeyError)


def test_cli_list_and_compare(world):
    runner = CliRunner()
    assert PRELIM in runner.invoke(app, ["snapshot", "list"]).output
    root = ["--root", str(world.ledger.root)]
    none = runner.invoke(app, ["snapshot", "compare", *root])
    assert none.exit_code == 1 and "No stored day has both" in none.output
    world.run(PRELIM)
    world.miso.final = {"2026-12-23": prices("2026-12-23", [20.0, 25.0])}
    world.run(FINAL)
    out = runner.invoke(app, ["snapshot", "compare", "--date", "2026-12-23", *root])
    assert out.exit_code == 0 and "50.0%" in out.output and "4.00" in out.output


def test_open_eia_page_needs_no_key(monkeypatch, tmp_path):
    pytest.importorskip("gridstatus")
    monkeypatch.setenv("EIA_API_KEY", "placeholder")
    monkeypatch.delenv("EIA_API_KEY")
    monkeypatch.chdir(tmp_path)
    assert snapshot._factory(catalog.get("eia-daily-spots-futures")).api_key == ""
