"""Day-ahead to real-time spreads: hourly averages, clock-change days, gaps and sign.

Prices are invented. The interval weights are the worked examples in MISO BPM-002 r27, section
9.1.5.1, PDF p. 321, opened 2026-12-28.
"""

import itertools
from datetime import UTC, date, datetime, timedelta
from urllib.error import HTTPError

import httpx
import numpy as np
import pandas as pd
import pytest
from typer.testing import CliRunner

from usgrid import catalog
from usgrid import spreads as sp
from usgrid.client import USGrid
from usgrid.ledger import Ledger
from usgrid.spreads_cli import app

EASTERN, CENTRAL, EST = "America/New_York", "America/Chicago", "Etc/GMT+5"
SPRING, AUTUMN = date(2026, 3, 8), date(2026, 11, 1)
DAY = date(2026, 6, 1)


def frame(times, prices, location="HUB"):
    return pd.DataFrame({"Interval Start": times, "Location": location, "LMP": prices})


def series(first, last, tz, value, minutes=60, location="HUB"):
    """One price per interval of the period; `value` takes the hour's position in it."""
    hours = sp.market_hours(first, last, tz)["hour_start"]
    times = [t + timedelta(minutes=m) for t in hours for m in range(0, 60, minutes)]
    prices = [value(i) for i in range(len(hours)) for _ in range(0, 60, minutes)]
    return frame(pd.DatetimeIndex(times), prices, location)


def table(da, rt, first=DAY, last=DAY, tz=EASTERN, locations=("HUB",), **options):
    return sp.spread_table(da, rt, tz=tz, first=first, last=last, locations=locations, **options)


# ------------------------------------------------------------------ the market's hours


@pytest.mark.parametrize("tz", [EASTERN, CENTRAL])
def test_clock_change_days_have_23_and_25_hours(tz):
    spring = sp.market_hours(SPRING, SPRING, tz)
    assert spring["hour_ending"].tolist() == [1, 2, *range(4, 25)]
    assert not spring["repeated"].any()
    autumn = sp.market_hours(AUTUMN, AUTUMN, tz)
    assert autumn["hour_ending"].tolist() == [1, 2, 2, *range(3, 25)]
    assert autumn.index[autumn["repeated"]].tolist() == [2]
    for hours in (spring, autumn):  # real hours, one after the other
        assert (hours["hour_start"].diff().dropna() == timedelta(hours=1)).all()


@pytest.mark.parametrize("day", [SPRING, AUTUMN])
def test_miso_keeps_24_hours_on_est(day):
    hours = sp.market_hours(day, day, EST)
    assert hours["hour_ending"].tolist() == list(range(1, 25))
    assert hours["hour_start"].iloc[0] == pd.Timestamp(f"{day}T05:00", tz="UTC")


def test_a_period_includes_both_ends():
    hours = sp.market_hours(date(2026, 10, 31), date(2026, 11, 2), EASTERN)
    assert hours.groupby("operating_day").size().tolist() == [24, 25, 24]
    assert hours.groupby("month").size().to_dict() == {"2026-10": 24, "2026-11": 49}
    with pytest.raises(ValueError, match="before the first"):
        sp.market_hours(DAY, DAY - timedelta(days=1), EASTERN)


# ------------------------------------------------------------------ real time to the hour


@pytest.mark.parametrize(
    ("missing", "minutes"),
    [
        (["1225"], {"1220": 7.5, "1230": 7.5}),
        (["1225", "1230"], {"1220": 10, "1235": 10}),
        (["1205"], {"1210": 10}),
        (["1300"], {"1255": 10}),
    ],
)
def test_miso_published_weights_for_missing_intervals(missing, minutes):
    """MISO BPM-002 r27, section 9.1.5.1, PDF p. 321. Intervals carry their ending time."""
    labels = [f"12{m:02d}" for m in range(5, 60, 5)] + ["1300"]
    weights = sp.split_weights(tuple(label not in missing for label in labels))
    got = {label: 5 * w for label, w in zip(labels, weights, strict=True)}
    want = {label: 0 if label in missing else minutes.get(label, 5) for label in labels}
    assert got == want
    assert sum(got.values()) == 60


def five_minutes(prices, start="2026-06-01T16:00"):
    times = pd.date_range(start, periods=len(prices), freq="5min", tz="UTC")
    return frame(times, prices)


def test_an_hour_is_the_mean_of_its_twelve_prices():
    hourly = sp.to_hourly(five_minutes([10] * 11 + [130]), minutes=5)
    assert hourly["price"].tolist() == [20]
    assert hourly["intervals"].tolist() == [12]


@pytest.mark.parametrize("hole", ["absent", "blank"])
def test_an_incomplete_hour_has_no_price_unless_the_gap_is_split(hole):
    prices = five_minutes([10, 10, 10, 40, 100, 70, 10, 10, 10, 10, 10, 10])
    if hole == "absent":
        prices = prices.drop(index=4)
    else:
        prices.loc[4, "LMP"] = np.nan
    plain = sp.to_hourly(prices, minutes=5)
    assert plain["price"].isna().all()
    assert plain["intervals"].tolist() == [11]
    split = sp.to_hourly(prices, minutes=5, split_missing=True)
    assert split["price"].item() == pytest.approx((9 * 10 + 1.5 * 40 + 1.5 * 70) / 12)


def test_an_interval_stamped_at_its_end_belongs_to_the_hour_before():
    """The 17:00 stamp closes the hour from 16:00. Read as a start it would open the next one."""
    prices = five_minutes([10] * 11 + [130], start="2026-06-01T16:05")
    hourly = sp.to_hourly(prices, minutes=5, stamp="end")
    assert hourly.index.get_level_values("hour_start") == [pd.Timestamp("2026-06-01T16", tz="UTC")]
    assert hourly["price"].tolist() == [20]
    assert sp.to_hourly(prices, minutes=5)["price"].isna().all()


def test_the_repeated_autumn_hour_is_averaged_on_its_own():
    rt = series(AUTUMN, AUTUMN, EASTERN, lambda i: 100 if i == 2 else 10, minutes=5)
    rt["Interval Start"] = rt["Interval Start"].dt.tz_convert(EASTERN)
    hourly = sp.to_hourly(rt, minutes=5)
    assert len(hourly) == 25
    assert hourly["price"].tolist() == [10, 10, 100] + [10] * 22


def test_bad_price_tables_are_refused():
    good = five_minutes([10] * 12)
    with pytest.raises(ValueError, match="no time zone"):
        sp.to_hourly(good.assign(**{"Interval Start": good["Interval Start"].dt.tz_localize(None)}))
    with pytest.raises(ValueError, match="two different prices"):
        sp.to_hourly(pd.concat([good, good.assign(LMP=11)]), minutes=5)
    with pytest.raises(ValueError, match="5-minute mark"):
        late = good["Interval Start"] + timedelta(minutes=2)
        sp.to_hourly(good.assign(**{"Interval Start": late}), minutes=5)
    with pytest.raises(ValueError, match="do not fill an hour"):
        sp.to_hourly(good, minutes=7)
    repeated = sp.to_hourly(pd.concat([good, good]), minutes=5)  # the same row twice is harmless
    assert repeated["price"].tolist() == [10]


# ------------------------------------------------------------------ alignment and sign


def test_sign_is_real_time_minus_day_ahead():
    da = series(DAY, DAY, EASTERN, lambda i: 40)
    rt = series(DAY, DAY, EASTERN, lambda i: {0: 55, 1: 40, 2: -5}.get(i, 30))
    t = table(da, rt)
    assert t["spread"].tolist()[:4] == [15, 0, -45, -10]
    whole = sp.distribution(t).iloc[0]
    assert whole["mean"] == pytest.approx((15 - 45 - 21 * 10) / 24)
    assert whole["above"] == pytest.approx(1 / 24)  # the tie at hour 2 is not above


def test_twelve_equal_prices_are_a_tie_with_the_same_day_ahead_price():
    """SPP can fill a long outage with day-ahead prices; a rounding error must not count."""
    da = series(DAY, DAY, CENTRAL, lambda i: 0.1 + 1.1 * i)
    rt = series(DAY, DAY, CENTRAL, lambda i: 0.1 + 1.1 * i, minutes=5)
    assert (table(da, rt, tz=CENTRAL, minutes=5)["spread"] == 0).all()


@pytest.mark.parametrize(("day", "hours"), [(SPRING, 23), (AUTUMN, 25)])
@pytest.mark.parametrize("minutes", [5, 60])
def test_both_sides_line_up_hour_by_hour_on_clock_change_days(day, hours, minutes):
    """Every hour has its own price, so a join that slips or folds an hour changes a spread."""
    first, last = day - timedelta(days=1), day + timedelta(days=1)
    da = series(first, last, EASTERN, lambda i: 10 * i)
    rt = series(first, last, EASTERN, lambda i: 10 * i + 1, minutes=minutes)
    da["Interval Start"] = da["Interval Start"].dt.tz_convert(EASTERN)
    t = table(da, rt, first, last, minutes=minutes)
    assert (t["spread"] == 1).all()
    assert (t["status"] == sp.OK).all()
    assert (t["operating_day"] == day).sum() == hours
    assert sp.clock_change_days(t) == {day: hours}


def test_the_repeated_hour_counts_under_hour_ending_2():
    da = series(AUTUMN, AUTUMN, EASTERN, lambda i: 0)
    rt = series(AUTUMN, AUTUMN, EASTERN, lambda i: {1: 4, 2: 8}.get(i, 0))
    by_hour = sp.distribution(table(da, rt, AUTUMN, AUTUMN), ["hour_ending"])
    two = by_hour.set_index("hour_ending").loc[2]
    assert (two["used"], two["mean"]) == (2, 6)
    spring = table(da.iloc[:0], rt.iloc[:0], SPRING, SPRING)
    assert 3 not in sp.distribution(spring, ["hour_ending"])["hour_ending"].tolist()


def test_miso_hours_are_one_behind_the_eastern_clock_in_summer():
    prices = series(DAY, DAY, EST, lambda i: i)
    miso = table(prices, prices, tz=EST)
    eastern = table(prices, prices, tz=EASTERN)
    noon = pd.Timestamp("2026-06-01T16:00", tz="UTC")
    assert miso.set_index("hour_start").loc[noon, "hour_ending"] == 12
    assert eastern.set_index("hour_start").loc[noon, "hour_ending"] == 13
    assert eastern["status"].iloc[0] == sp.NEITHER  # 00:00 EDT is the MISO day before


# ------------------------------------------------------------------ gaps


def test_every_missing_hour_keeps_its_row_and_its_reason():
    da = series(DAY, DAY, EASTERN, lambda i: 40).drop(index=[0, 5])
    rt = series(DAY, DAY, EASTERN, lambda i: 50, minutes=5)
    rt = rt.drop(index=[*range(12), *range(24, 48), 7 * 12 + 3])  # hours 1, 3, 4; part of 8
    t = table(da, rt, minutes=5)
    assert len(t) == 24
    status = dict(zip(t["hour_ending"], t["status"], strict=True))
    assert {h: s for h, s in status.items() if s != sp.OK} == {
        1: sp.NEITHER,
        3: sp.NO_RT,
        4: sp.NO_RT,
        6: sp.NO_DA,
        8: sp.PART,
    }
    assert t.loc[t["status"] != sp.OK, "spread"].isna().all()
    whole = sp.distribution(t).iloc[0]
    assert (whole["expected"], whole["used"], whole["missing"]) == (24, 19, 5)
    assert whole["mean"] == 10  # the gaps are not counted as zero

    split = table(da, rt, minutes=5, split_missing=True).set_index("hour_ending")
    assert split.loc[8, "status"] == sp.SPLIT and split.loc[8, "spread"] == pytest.approx(10)
    assert sp.SPLIT in sp.gaps(split.reset_index())["status"].tolist()  # used, still reported


def test_gaps_are_runs_of_hours_shared_by_locations():
    both = pd.concat([series(AUTUMN, AUTUMN, EASTERN, lambda i: 1, location=n) for n in "AB"])
    rt = both[~both["Interval Start"].isin(both["Interval Start"].iloc[[1, 2]])]
    rt = rt[~((rt["Location"] == "B") & (rt["Interval Start"] == both["Interval Start"].iloc[24]))]
    found = sp.gaps(table(both, rt, AUTUMN, AUTUMN, locations=["A", "B"]))
    assert found.values.tolist() == [
        [sp.NO_RT, "2026-11-01 HE02", "2026-11-01 HE02X", 2, "A, B"],
        [sp.NO_RT, "2026-11-01 HE24", "2026-11-01 HE24", 1, "B"],
    ]
    assert sp.gaps(table(both, both, AUTUMN, AUTUMN, locations=["A", "B"])).empty


def test_a_group_with_no_prices_stays_in_the_statistics():
    da = series(date(2026, 5, 31), DAY, EASTERN, lambda i: 40)
    rt = da[da["Interval Start"] >= pd.Timestamp(DAY, tz=EASTERN)]
    months = sp.distribution(table(da, rt, date(2026, 5, 31), DAY), ["month"]).set_index("month")
    assert months.loc["2026-05", ["used", "missing"]].tolist() == [0, 24]
    assert np.isnan(months.loc["2026-05", ["mean", "above"]].astype(float)).all()
    assert months.loc["2026-06", "used"] == 24


# ------------------------------------------------------------------ distribution and interval


def test_distribution_by_month_and_hour():
    first, last = date(2026, 5, 31), date(2026, 6, 4)
    da = series(first, last, EASTERN, lambda i: 0)
    rt = series(first, last, EASTERN, lambda i: 10 * (i // 24) if i % 24 == 6 else -1)
    out = sp.distribution(table(da, rt, first, last), ["month", "hour_ending"])
    assert len(out) == 48
    june = out[(out["month"] == "2026-06") & (out["hour_ending"] == 7)].iloc[0]  # 10, 20, 30, 40
    assert june["used"] == june["days"] == 4
    assert june["mean"] == june["median"] == 25
    got = june[["p5", "p25", "p75", "p95"]].astype(float).tolist()
    assert got == pytest.approx([11.5, 17.5, 32.5, 38.5])
    assert june["above"] == 1
    with pytest.raises(ValueError, match="cannot split by weekday"):
        sp.distribution(table(da, rt, first, last), ["weekday"])


def daily_values(n=30):
    return np.random.default_rng(7).normal(0, 10, n)


def test_hours_of_one_day_add_no_certainty_when_they_move_together():
    """24 equal hours carry one day's information, so the interval is that of 30 daily values.
    Counting 720 separate hours would make it about sqrt(24) = 4.9 times too narrow."""
    values = daily_values()
    days = np.arange(30)
    daily = sp.day_bootstrap(values, days)
    hourly = sp.day_bootstrap(np.repeat(values, 24), np.repeat(days, 24))
    assert hourly == pytest.approx(daily)
    apart = sp.day_bootstrap(np.repeat(values, 24), np.arange(720))
    ratio = (hourly["mean_high"] - hourly["mean_low"]) / (apart["mean_high"] - apart["mean_low"])
    assert ratio == pytest.approx(24**0.5, rel=0.1)


def test_interval_matches_the_textbook_width_and_repeats_with_its_seed():
    values = daily_values()
    got = sp.day_bootstrap(values, range(30), draws=20_000)
    half = 1.96 * values.std() / 30**0.5
    assert got["mean_low"] == pytest.approx(values.mean() - half, abs=0.05 * 2 * half)
    assert got["mean_high"] == pytest.approx(values.mean() + half, abs=0.05 * 2 * half)
    share = (values > 0).mean()
    assert got["above_low"] < share < got["above_high"]
    assert got == sp.day_bootstrap(values, range(30), draws=20_000)
    assert got != sp.day_bootstrap(values, range(30), draws=20_000, seed=1)


def test_a_day_with_missing_hours_counts_with_the_hours_it_has():
    """29 days of 24 hours at 0 and one hour at 720 have an hourly mean of 720 / 697."""
    spread, day = [0.0] * 29 * 24 + [720.0], [*np.repeat(range(29), 24), 29]
    got = sp.day_bootstrap(spread, day)
    assert got["mean_low"] == 0
    assert got["mean_high"] == pytest.approx(3 * 720 / (27 * 24 + 3), rel=0.01)  # drawn 3 times


def correlated_days(r, n, rng):
    """Daily values with mean 0 and variance 1; each keeps the share r of the day before."""
    values = [rng.normal()]
    while len(values) < n:
        values.append(r * values[-1] + rng.normal() * (1 - r * r) ** 0.5)
    return np.array(values)


def test_days_that_move_together_make_the_interval_too_narrow():
    """The 95% interval holds the true mean of 30 separate days about 94% of the time, but only
    about 77% when each day keeps 0.4 of the day before. The factor for that is 1.53."""
    held, width, means = {}, {}, {}
    for r in (0, 0.4):
        rng, found = np.random.default_rng(3), []
        for seed in range(300):
            values = correlated_days(r, 30, rng)
            got = sp.day_bootstrap(values, range(30), draws=300, seed=seed)
            found.append((got["mean_low"], got["mean_high"], values.mean()))
        low, high, mean = np.array(found).T
        held[r], width[r], means[r] = ((low <= 0) & (high >= 0)).mean(), (high - low).mean(), mean
    assert held[0] > 0.9 and held[0.4] < 0.85
    needed = 2 * 1.96 * means[0.4].std() / width[0.4]
    assert sp.too_narrow(0.4) == pytest.approx((1.4 / 0.6) ** 0.5) == pytest.approx(1.53, abs=0.01)
    assert needed == pytest.approx(sp.too_narrow(0.4), rel=0.15)


def test_day_correlation_pairs_each_day_with_the_next_one():
    days = [DAY + timedelta(days=n) for n in range(400)]
    values = correlated_days(0.6, 400, np.random.default_rng(1))
    whole = sp.day_correlation(np.repeat(values, 24), np.repeat(days, 24))
    assert whole == pytest.approx(np.corrcoef(values[:-1], values[1:])[0, 1])
    # Without day 200, days 199 and 201 are not neighbors, and an empty hour changes nothing.
    keep = [n for n in range(400) if n != 200]
    pairs = np.array([(values[n], values[n + 1]) for n in range(399) if n not in (199, 200)])
    holed = sp.day_correlation([*values[keep], np.nan], [*(days[n] for n in keep), days[5]])
    assert holed == pytest.approx(np.corrcoef(pairs.T)[0, 1])
    assert np.isnan(sp.day_correlation(values[:10], days[:10]))  # nine pairs
    assert np.isnan(sp.day_correlation([5.0] * 20, days[:20]))
    assert sp.too_narrow(0) == 1 and sp.too_narrow(1) == np.inf


def test_too_few_days_give_no_interval():
    nine = sp.day_bootstrap([1.0] * 9, range(9))
    assert all(np.isnan(v) for v in nine.values())
    assert sp.day_bootstrap([1.0] * 10, range(10))["mean_low"] == 1
    assert sp.day_bootstrap([0.0] * 10, range(10))["above_high"] == 0  # a tie is not above
    with pytest.raises(ValueError, match="level"):
        sp.day_bootstrap([1.0], [1], level=95)


# ------------------------------------------------------------------ ISO-NE files


def isone_file(day, labels, lines=None, location=".H.INTERNAL_HUB", price=20):
    head = [
        "Date",
        "Hour Ending",
        "Location ID",
        "Location Name",
        "Location Type",
        "Locational Marginal Price",
        "Energy Component",
        "Congestion Component",
        "Marginal Loss Component",
    ]
    rows = [
        '"C","Hourly LMP Report"',
        '"H",' + ",".join(f'"{h}"' for h in head),
        '"H","Date","HE","String","String","String","Number","Number","Number","Number"',
    ]
    rows += [
        f'"D","{day:%m/%d/%Y}","{h}","4000","{location}","HUB",{price + i},0,0,0'
        for i, h in enumerate(labels)
    ]
    return "\n".join([*rows, f'"T","{len(labels) if lines is None else lines} lines"'])


AUTUMN_LABELS = ["01", "02", "02X", *(f"{h:02d}" for h in range(3, 25))]
SPRING_LABELS = ["01", "02", *(f"{h:02d}" for h in range(4, 25))]
LABELS = [f"{h:02d}" for h in range(1, 25)]


class Isone:
    """A stand-in for the site: a session cookie from the public page, then the files."""

    def __init__(self, files):
        self.files, self.asked = files, []

    def __call__(self, request):
        if str(request.url) == sp.ISONE_PAGE:
            return httpx.Response(200, headers={"set-cookie": "session=1; Path=/"})
        if "session" not in request.headers.get("cookie", ""):
            return httpx.Response(403)
        name = request.url.path.rsplit("/", 1)[1]
        self.asked.append(name)
        return httpx.Response(200, text=self.files.get(name, "No data exists for this period.\n"))

    def client(self):
        return httpx.Client(transport=httpx.MockTransport(self))


def read_isone(text, day):
    with Isone({"f.csv": text}).client() as http:
        return sp.isone_prices("https://www.iso-ne.com/x/f.csv", day, http)


@pytest.mark.parametrize(("day", "labels"), [(SPRING, SPRING_LABELS), (AUTUMN, AUTUMN_LABELS)])
def test_isone_labels_land_on_the_right_hours(day, labels):
    prices = read_isone(isone_file(day, labels), day)
    assert prices["Interval Start"].tolist() == (
        sp.market_hours(day, day, EASTERN)["hour_start"].tolist()
    )


def test_isone_repeated_hour_is_known_by_its_label_when_the_first_is_missing():
    labels = [h for h in AUTUMN_LABELS if h != "02"]
    prices = read_isone(isone_file(AUTUMN, labels), AUTUMN)
    t = table(prices, prices, AUTUMN, AUTUMN, locations=[".H.INTERNAL_HUB"])
    assert sp.gaps(t)["from"].tolist() == ["2026-11-01 HE02"]


@pytest.mark.parametrize(("day", "label"), [(SPRING, "03"), (SPRING, "02X"), (DAY, "02X")])
def test_isone_hours_the_day_does_not_have_are_refused(day, label):
    with pytest.raises(ValueError, match="no hour ending"):
        sp.isone_hour_start(day, label)


def test_isone_unusable_files_are_errors():
    with pytest.raises(sp.NotPublished):
        read_isone("No data exists for this period.\n", DAY)
    with pytest.raises(sp.UsgridError, match="23 rows, and the file says 24 lines"):
        read_isone(isone_file(DAY, LABELS[:23], lines=24), DAY)
    with pytest.raises(sp.UsgridError, match="no closing line"):
        read_isone("<html>Sign in</html>", DAY)
    with pytest.raises(sp.UsgridError, match="06/02/2026, not 2026-06-01"):
        read_isone(isone_file(DAY + timedelta(days=1), LABELS), DAY)


# ------------------------------------------------------------------ fetching a period


class FakeClient(USGrid):
    """Answers like the client, from a table of frames. A missing day is a 404."""

    def __init__(self, frames):
        super().__init__()
        self.frames, self.asked = frames, []

    def call(self, key, date=None, end=None, **params):
        self.asked.append((key, date, params))
        if (key, date) not in self.frames:
            raise HTTPError("https://example.test/f.csv", 404, "Not Found", None, None)
        return self.frames[key, date]


def miso_client(days, final=None):
    frames = {}
    for day in days:
        for key, price in (("miso-da-lmp", 40), ("miso-rt-lmp-hourly-final", 45)):
            if price == 40 or final is None or day in final:
                frames[key, day.isoformat()] = pd.concat(
                    series(day, day, EST, lambda i, p=price: p, location=name)
                    for name in ("INDIANA.HUB", "MINN.HUB")
                )
    return FakeClient(frames)


def ticking_ledger(root):
    """One second per fetch. The ledger names files by fetch time, so equal times overwrite."""
    ticks = itertools.count()
    start = datetime(2026, 12, 28, 12, tzinfo=UTC)
    return Ledger(root, clock=lambda: start + timedelta(seconds=next(ticks)))


@pytest.fixture
def ledger(tmp_path):
    return ticking_ledger(tmp_path)


def test_a_day_that_is_not_out_is_a_gap_and_not_a_shorter_period(ledger):
    days = [DAY, DAY + timedelta(days=1)]
    report = sp.monitor(
        "miso",
        ["INDIANA.HUB"],
        first=days[0],
        last=days[1],
        ledger=ledger,
        client=miso_client(days, final=days[:1]),
    )
    assert len(report.table) == 48
    assert report.table["spread"].dropna().tolist() == [5] * 24
    [failed] = report.failed
    assert (failed.side, failed.day) == ("real-time", days[1])
    assert "not published" in failed.error and "404" in failed.error
    assert sp.gaps(report.table).values.tolist() == [
        [sp.NO_RT, "2026-06-02 HE01", "2026-06-02 HE24", 24, "INDIANA.HUB"]
    ]


def test_stored_days_are_not_fetched_again(ledger):
    client = miso_client([DAY])
    for location in ("INDIANA.HUB", "MINN.HUB"):  # another hub needs no new download either
        report = sp.monitor("miso", [location], first=DAY, last=DAY, ledger=ledger, client=client)
        assert (report.table["spread"] == 5).all()
    assert len(client.asked) == 2
    sp.monitor(
        "miso", ["MINN.HUB"], first=DAY, last=DAY, ledger=ledger, client=client, refresh=True
    )
    assert len(client.asked) == 4


def test_a_stored_file_that_changed_is_fetched_again(ledger):
    client = miso_client([DAY])
    period = {"first": DAY, "last": DAY, "ledger": ledger, "client": client}
    sp.monitor("miso", ["MINN.HUB"], **period)
    [path] = (ledger.root / "miso-da-lmp").glob("*.parquet")
    pd.read_parquet(path).assign(LMP=999.0).to_parquet(path, index=False)
    report = sp.monitor("miso", ["MINN.HUB"], **period)
    assert (report.table["spread"] == 5).all()
    assert [key for key, _, _ in client.asked].count("miso-da-lmp") == 2


def test_an_unknown_location_is_an_error_with_a_hint(ledger):
    with pytest.raises(sp.UnknownLocation, match=r"INDIANA\. Similar names: INDIANA\.HUB"):
        sp.monitor(
            "miso", ["INDIANA"], first=DAY, last=DAY, ledger=ledger, client=miso_client([DAY])
        )
    with pytest.raises(sp.UsgridError, match="Unknown market 'pjm'"):
        sp.monitor("pjm", first=DAY, last=DAY, ledger=ledger)


def test_isone_period_reads_the_final_file_across_the_autumn_change(ledger):
    after = AUTUMN + timedelta(days=1)
    files = {}
    for day, labels in ((AUTUMN, AUTUMN_LABELS), (after, LABELS)):
        files[f"WW_DALMP_ISO_{day:%Y%m%d}.csv"] = isone_file(day, labels, price=20)
        files[f"lmp_rt_final_{day:%Y%m%d}.csv"] = isone_file(day, labels, price=18)
    site = Isone(files)
    with site.client() as http:
        report = sp.monitor("isone", first=AUTUMN, last=after, ledger=ledger, http=http)
    assert sorted(site.asked) == sorted(files)
    assert len(report.table) == 49
    assert (report.table["spread"] == -2).all()


def test_spp_hours_need_all_twelve_prices(ledger):
    da = series(AUTUMN, AUTUMN, CENTRAL, lambda i: 30, location="SPPNORTH_HUB")
    rt = series(AUTUMN, AUTUMN, CENTRAL, lambda i: 33, minutes=5, location="SPPNORTH_HUB")
    day = AUTUMN.isoformat()
    client = FakeClient({("spp-da-lmp", day): da, ("spp-rt-lmp", day): rt.drop(index=30)})
    report = sp.monitor(
        "spp", ["SPPNORTH_HUB"], first=AUTUMN, last=AUTUMN, ledger=ledger, client=client
    )
    assert ("spp-rt-lmp", day, {"use_daily_files": True}) in client.asked
    assert report.table["spread"].dropna().tolist() == [3] * 24
    assert sp.gaps(report.table).values.tolist() == [
        [sp.PART, "2026-11-01 HE02X", "2026-11-01 HE02X", 1, "SPPNORTH_HUB"]
    ]


def test_client_feeds_are_in_the_catalog():
    for m in sp.MARKETS.values():
        for feed, category in ((m.day_ahead, "price-da"), (m.real_time, "price-rt")):
            if not feed.direct:
                assert catalog.get(feed.key).operator == m.name
                assert catalog.get(feed.key).category == category


# ------------------------------------------------------------------ command line


def store(ledger, days, final):
    client = miso_client(days, final)
    for (key, day), prices in client.frames.items():
        ledger.record(key, prices, {"date": day})


def test_run_prints_sign_gaps_and_writes_every_hour(tmp_path, monkeypatch):
    days = [DAY + timedelta(days=n) for n in range(12)]
    store(ticking_ledger(tmp_path), days, final=days[:11])
    monkeypatch.setattr(USGrid, "call", FakeClient({}).call)
    out = tmp_path / "hours.csv"
    args = [
        "run",
        "miso",
        "--first",
        "2026-06-01",
        "--last",
        "2026-06-12",
        "--location",
        "MINN.HUB",
        "--root",
        str(tmp_path),
        "--out",
        str(out),
    ]
    result = CliRunner().invoke(app, args)
    assert result.exit_code == 1  # one day could not be read
    assert "real time minus day ahead" in result.output
    assert "24 of 288 location-hours have no spread" in result.output
    assert "2026-06-12 real-time file: not published" in result.output
    assert "2026-06-12 HE01  2026-06-12 HE24" in result.output
    assert "5.00 to 5.00" in result.output and "HE24" in result.output
    hours = pd.read_csv(out)
    assert len(hours) == 288 and hours["spread"].isna().sum() == 24

    full = [*args[:5], "2026-06-11", *args[6:-2], "--by", "month-hour"]
    result = CliRunner().invoke(app, full)
    assert result.exit_code == 0, result.output
    assert "0 of 264 location-hours have no spread" in result.output


def test_run_counts_equal_prices(tmp_path):
    ledger = ticking_ledger(tmp_path)
    prices = series(DAY, DAY, EST, lambda i: 40, location="MINN.HUB")
    for key, change in (("miso-da-lmp", 0), ("miso-rt-lmp-hourly-final", [0] * 20 + [1] * 4)):
        ledger.record(key, prices.assign(LMP=prices["LMP"] + change), {"date": "2026-06-01"})
    args = ["run", "miso", "--first", "2026-06-01", "--last", "2026-06-01"]
    result = CliRunner().invoke(app, [*args, "--location", "MINN.HUB", "--root", str(tmp_path)])
    assert result.exit_code == 0, result.output
    assert "Hours with equal prices on both sides: 20." in result.output
    assert "17%" in result.output  # 4 of 24


def test_run_says_when_the_interval_is_too_narrow(tmp_path):
    """Twenty days in a slow wave: one day resembles the next."""
    ledger = ticking_ledger(tmp_path)
    for n in range(20):
        day = DAY + timedelta(days=n)
        prices = series(day, day, EST, lambda i: 40, location="MINN.HUB")
        for key, change in (("miso-da-lmp", 0), ("miso-rt-lmp-hourly-final", 9 * np.sin(n / 3))):
            ledger.record(key, prices.assign(LMP=prices["LMP"] + change), {"date": day.isoformat()})
    args = ["run", "miso", "--first", "2026-06-01", "--last", "2026-06-20"]
    result = CliRunner().invoke(app, [*args, "--location", "MINN.HUB", "--root", str(tmp_path)])
    assert result.exit_code == 0, result.output
    assert "too narrow by a factor of about" in " ".join(result.output.split())


def test_run_refuses_bad_input(tmp_path):
    base = ["--first", "2026-06-02", "--root", str(tmp_path)]
    for args, message in (
        (["run", "miso", *base, "--last", "2026-06-01"], "before the first"),
        (["run", "ercot", *base, "--last", "2026-06-02"], "Unknown market"),
        (["run", "miso", *base, "--last", "2026-06-02", "--out", "x.txt"], ".parquet"),
    ):
        result = CliRunner().invoke(app, args)
        assert result.exit_code == 2
        assert message in " ".join(result.output.replace("│", " ").split())


def test_markets_names_each_rule_and_what_was_not_run():
    out = " ".join(CliRunner().invoke(app, ["markets"]).output.split())
    assert "BPM-002 r27" in out and "III.2.5(b)" in out
    assert "7.1.1" in out and "7.1.2" in out and "NOT run: portal.spp.org timed out" in out
