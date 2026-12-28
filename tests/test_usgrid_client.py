"""The client's added behaviour: loud failures, empty-is-error, credentials, ledger."""

import functools
from datetime import UTC, datetime

import pandas as pd
import pytest

from usgrid.client import EmptyResult, MissingCredentials, USGrid, UsgridError
from usgrid.ledger import Ledger


def _date_range(func):
    """Stand-in for gridstatus' support_date_range: wraps and accepts `error`."""

    @functools.wraps(func)
    def wrapper(self, date, end=None, error="ignore", verbose=False):
        self.last_error_mode = error
        return func(self, date, end=end, verbose=verbose)

    return wrapper


class FakeISONE:
    rows = 3
    last_error_mode = None

    @_date_range
    def get_lmp_day_ahead_hourly(self, date, end=None, verbose=False):
        self.last_call = {"date": date, "end": end}
        return pd.DataFrame({"LMP": [1.0] * self.rows})

    def get_load(self, date, end=None, verbose=False):
        return pd.DataFrame()


class FakeEIA:
    def get_grid_monitor(self, area_id=None, area_type=None, n_workers=4, verbose=False):
        return pd.DataFrame({"x": [1]})


def client(**kw):
    fakes = {"ISONE": FakeISONE(), "EIA": FakeEIA()}
    return USGrid(factory=lambda d: fakes[d.backend.cls], **kw), fakes


def test_range_call_raises_instead_of_dropping_days():
    c, fakes = client()
    frame = c.call("isone-da-lmp", "2026-10-01", "2026-10-03")
    assert len(frame) == 3
    assert fakes["ISONE"].last_error_mode == "raise"
    assert fakes["ISONE"].last_call == {"date": "2026-10-01", "end": "2026-10-03"}


def test_empty_frame_is_an_error():
    c, _ = client()
    with pytest.raises(EmptyResult):
        c.call("isone-load", "2026-10-01")


def test_snapshot_dataset_rejects_a_date(monkeypatch):
    monkeypatch.setenv("EIA_API_KEY", "x")
    c, _ = client()
    with pytest.raises(UsgridError, match="current snapshot"):
        c.call("eia-930-grid-monitor", "2026-10-01")
    assert len(c.call("eia-930-grid-monitor")) == 1


def test_missing_key_is_named(monkeypatch, tmp_path):
    monkeypatch.delenv("EIA_API_KEY", raising=False)
    monkeypatch.chdir(tmp_path)  # a real .env in the repo must not answer
    c, _ = client()
    with pytest.raises(MissingCredentials, match="EIA_API_KEY"):
        c.call("eia-930-grid-monitor")


def test_unknown_parameter_lists_the_real_ones():
    c, _ = client()
    with pytest.raises(UsgridError, match="does not take 'node'"):
        c.call("isone-da-lmp", "2026-10-01", node="4000")


def test_ledger_keeps_two_records_of_the_same_clock_tick(tmp_path):
    at = datetime(2026, 11, 1, 12, tzinfo=UTC)
    ledger = Ledger(tmp_path, clock=lambda: at)
    first = ledger.record("isone-da-lmp", pd.DataFrame({"lmp": [1.0]}), {"date": "2026-10-01"})
    second = ledger.record("isone-da-lmp", pd.DataFrame({"lmp": [2.0]}), {"date": "2026-10-02"})
    assert first["path"] != second["path"]
    assert pd.read_parquet(tmp_path / first["path"])["lmp"].tolist() == [1.0]
    assert pd.read_parquet(tmp_path / second["path"])["lmp"].tolist() == [2.0]


def test_ledger_returns_what_was_known_at_a_time(tmp_path):
    times = iter([datetime(2026, 11, 1, 12, tzinfo=UTC), datetime(2026, 11, 2, 12, tzinfo=UTC)])
    ledger = Ledger(tmp_path, clock=lambda: next(times))
    c, fakes = client(ledger=ledger)
    c.call("isone-da-lmp", "2026-10-01")
    fakes["ISONE"].rows = 5
    c.call("isone-da-lmp", "2026-10-01")

    early = ledger.as_of("isone-da-lmp", datetime(2026, 11, 1, 18, tzinfo=UTC), date="2026-10-01")
    late = ledger.as_of("isone-da-lmp", datetime(2026, 11, 3, tzinfo=UTC), date="2026-10-01")
    assert (len(early), len(late)) == (3, 5)
    with pytest.raises(LookupError):
        ledger.as_of("isone-da-lmp", datetime(2026, 10, 31, tzinfo=UTC), date="2026-10-01")
    entry = ledger.entries("isone-da-lmp")[0]
    assert entry["rows"] == 3 and len(entry["sha256"]) == 64
