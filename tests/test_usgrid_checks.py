from datetime import date

import pandas as pd

from usgrid import checks


def test_expected_intervals_on_daylight_saving_days():
    ny = "America/New_York"
    assert checks.expected_intervals(date(2026, 11, 1), ny, 5) == 300
    assert checks.expected_intervals(date(2026, 3, 8), ny, 5) == 276
    assert checks.expected_intervals(date(2026, 10, 1), ny, 60) == 24
    # MISO keeps EST all year: still 24 hours on the fall-back day.
    assert checks.expected_intervals(date(2026, 11, 1), checks.MARKET_TZ["miso"], 60) == 24


def test_lmp_components():
    good = pd.DataFrame({"LMP": [40.0, 55.5], "Energy": [38.0, 38.0],
                         "Congestion": [1.5, 16.0], "Loss": [0.5, 1.5]})
    assert checks.lmp_components(good)["status"] == "ok"
    bad = good.assign(LMP=[40.0, 60.0])
    result = checks.lmp_components(bad)
    assert (result["status"], result["failing"]) == ("fail", 1)
    assert checks.lmp_components(good[["LMP"]])["status"] == "skipped"


def test_interval_counts_finds_a_missing_hour_and_accepts_fall_back():
    starts = pd.date_range("2026-11-01 00:00", periods=25, freq="h", tz="America/New_York")
    frame = pd.DataFrame({"Interval Start": starts, "Location": "4000"})
    assert checks.interval_counts(frame, "isone", 60)["status"] == "ok"
    short = frame.iloc[:-1]
    result = checks.interval_counts(short, "isone", 60)
    assert result["status"] == "fail"
    assert result["problems"][0]["want"] == 25


def test_duplicates():
    frame = pd.DataFrame({"Interval Start": [1, 1], "Location": ["a", "a"], "Market": ["DA", "DA"]})
    assert checks.duplicates(frame)["duplicates"] == 1
