"""Battery back test: a hand-computed day, physical invariants and no peeking at later prices.

All prices here are invented. No test reads the network.
"""

import inspect
from datetime import date, timedelta

import httpx
import numpy as np
import pandas as pd
import pytest
from typer.testing import CliRunner

from usgrid import battery, battery_cli
from usgrid.battery import Battery, backtest, check_prices, isone_hours, optimize
from usgrid.client import EmptyResult, USGrid, UsgridError

CASES = ("perfect_da", "perfect_rt", "policy_da", "policy_rt")


def table(da, rt, day="2025-01-06", tz="America/New_York"):
    start = pd.date_range(pd.Timestamp(day, tz=tz), periods=len(da), freq="h")
    return pd.DataFrame({"Interval Start": start, "DA": da, "RT": rt}).astype(
        {"DA": float, "RT": float}
    )


def flat(value=30.0, **hours):
    """24 prices, all `value` except the hours named h0 to h23."""
    out = np.full(24, float(value))
    for name, price in hours.items():
        out[int(name[1:])] = price
    return out


def random_prices(seed, days=3):
    rng = np.random.default_rng(seed)
    da = 40 + 30 * np.sin(np.arange(24 * days) * 2 * np.pi / 24) + rng.normal(0, 15, 24 * days)
    return table(da, da + rng.normal(0, 40, 24 * days))  # some hours fall below zero


# ---------------------------------------------------------------------- worked by hand


def test_hand_computed_day():
    """1 MW, 2 h, 80% round trip, one cycle a day, $2 per MWh delivered.

    Day-ahead. Delivering 2 MWh takes 2 / 0.8 = 2.5 MWh: 1 at $10, 1 at $12, 0.5 at $20 = $32.
    It sells 1 at $50 and 1 at $60 = $110. Position: 110 - 32 = $78. Wear: 2 x 2 = $4. Net $74.

    Real time. Hour 10 jumps to $200 and hour 19 falls to $30, the rest is as day-ahead. The best
    dispatch moves one MWh from hour 19 to hour 10. Deviations: +1 x 200 - 1 x 30 = $170. The
    position still earns $78, wear is the same: 78 + 170 - 4 = $244.
    """
    da = flat(h2=10, h3=12, h4=20, h18=50, h19=60)
    rt = flat(h2=10, h3=12, h4=20, h10=200, h18=50, h19=30)
    result = backtest(table(da, rt), Battery(1, 2, 0.8, 1, 2))
    plan = result.hours

    assert plan["perfect_da_charge"].to_numpy() == pytest.approx(flat(0, h2=1, h3=1, h4=0.5))
    assert plan["perfect_da_discharge"].to_numpy() == pytest.approx(flat(0, h18=1, h19=1))
    assert plan["perfect_rt_discharge"].to_numpy() == pytest.approx(flat(0, h10=1, h18=1))
    row = result.summary.loc["perfect_da"]
    assert (row["day_ahead"], row["real_time"], row["variable_cost"], row["margin"]) == (
        pytest.approx((78, 0, 4, 74))
    )
    row = result.summary.loc["perfect_rt"]
    assert (row["day_ahead"], row["real_time"], row["variable_cost"], row["margin"]) == (
        pytest.approx((78, 170, 4, 244))
    )
    assert row["margin_per_kw"] == pytest.approx(0.244)
    assert row["cycles_per_day"] == pytest.approx(1)


def test_tied_day_ahead_schedules_move_only_the_real_time_row():
    """Hours 18 and 19 both sell at $60, so either is the best day-ahead position.

    Net day-ahead is 60 - 30 / 0.8 = $22.50 both ways. Real time pays $100 in hour 18 and $20 in
    hour 19, and the battery delivers in hour 18. Sold in hour 18: 22.50. Sold in hour 19: it also
    earns 100 and buys back at 20, so 22.50 + 100 - 20 = $102.50. The solver may pick either.
    """
    result = backtest(table(flat(h18=60, h19=60), flat(h18=100, h19=20)), Battery(1, 1, 0.8, 1, 0))
    margin = result.summary["margin"]
    assert margin["perfect_da"] == pytest.approx(22.5)
    sold_at_19 = result.hours["perfect_da_position"][19]
    assert margin["perfect_rt"] == pytest.approx(22.5 + 80 * sold_at_19)


def test_wear_is_paid_on_what_was_delivered_not_on_the_position():
    """Position: buy 1.25 at $30, sell 1 at $60, $22.50. Wear of $2 leaves $20.50 if delivered.

    Real time is $30 all day, so the battery stays still: it buys back 1 MWh for $30 and sells the
    1.25 MWh it did not take for $37.50. That adds $7.50, and nothing wore out: $30.
    """
    margin = backtest(table(flat(h18=60), flat()), Battery(1, 1, 0.8, 1, 2)).summary["margin"]
    assert margin["perfect_da"] == pytest.approx(20.5)
    assert margin["perfect_rt"] == pytest.approx(30)


def test_negative_prices_pay_for_charging_but_not_for_burning():
    """At -$10 in both hours: buy 1 MWh (+$10), then deliver the 0.5 MWh kept (-$5), net $5.

    Buying and delivering in the same hour would earn $5 per hour, $10 in all. It is not allowed.
    """
    plan = optimize([-10, -10], Battery(1, 1, 0.5, 4, 0), start=0, end=0)
    assert plan.net @ np.array([-10, -10]) == pytest.approx(5)
    assert np.minimum(plan.charge, plan.discharge).max() == 0


def test_cost_above_the_spread_keeps_the_battery_still():
    # 40 x 1 - 30 / 0.8 = $2.50 per MWh delivered, so wear of $3 stops it.
    prices = flat(h18=40)
    assert optimize(prices, Battery(1, 1, 0.8, 1, 2), start=0, end=0).discharge.sum() == 1
    assert optimize(prices, Battery(1, 1, 0.8, 1, 3), start=0, end=0).discharge.sum() == 0


@pytest.mark.parametrize("seed", range(12))
def test_optimum_equals_exhaustive_search(seed):
    """Every path of a 1 MW, 2 h, 50% battery over seven hours, in steps of half a MWh."""
    prices = np.random.default_rng(seed).integers(-30, 80, 7)
    moves = [(0, 0), (1, 0), (0, 0.5), (0, 1)]  # MWh bought, MWh delivered
    best = {(0.0, 0.0): 0.0}  # (stored, delivered so far): most money made
    for p in prices:
        after = {}
        for (stored, sent), money in best.items():
            for buy, sell in moves:
                state = (stored + 0.5 * buy - sell, sent + sell)
                if 0 <= state[0] <= 2 and state[1] <= 2:
                    earned = money + p * (sell - buy) - 3 * sell
                    after[state] = max(after.get(state, -np.inf), earned)
        best = after
    wanted = max(money for (stored, _), money in best.items() if stored == 0)
    plan = optimize(prices, Battery(1, 2, 0.5, 1, 3), start=0, end=0)
    assert plan.net @ prices - 3 * plan.discharge.sum() == pytest.approx(wanted)


# ---------------------------------------------------------------------- invariants

UNITS = [
    Battery(1, 4, 0.85, 1, 0),
    Battery(10, 2, 0.9, 1.5, 5),
    Battery(3, 1, 1.0, 2, 0),
    Battery(2, 4, 0.7, 0.75, 12, start_charge=1.0, end_charge=0.25),
]


@pytest.mark.parametrize("unit", UNITS)
@pytest.mark.parametrize("seed", [1, 2])
def test_energy_balance_efficiency_and_limits(unit, seed):
    result = backtest(random_prices(seed), unit)
    hours = result.hours
    capacity = unit.power_mw * unit.duration_h
    for case in CASES:
        bought, sent, stored = (
            hours[f"{case}_{c}"].to_numpy() for c in ("charge", "discharge", "stored")
        )
        before = np.r_[unit.start_charge * capacity, stored[:-1]]
        assert stored == pytest.approx(before + unit.efficiency * bought - sent, abs=1e-6)
        # Whatever was bought came out again at the round-trip efficiency, or is still inside.
        kept = (unit.end_charge - unit.start_charge) * capacity
        assert sent.sum() == pytest.approx(unit.efficiency * bought.sum() - kept, abs=1e-6)
        assert stored[23::24] == pytest.approx(unit.end_charge * capacity, abs=1e-6)
        assert stored.min() >= -1e-6 and stored.max() <= capacity + 1e-6
        assert min(bought.min(), sent.min()) >= 0
        assert max(bought.max(), sent.max()) <= unit.power_mw
        assert np.minimum(bought, sent).max() < 1e-6
        assert sent.reshape(-1, 24).sum(axis=1).max() <= unit.cycles_per_day * capacity + 1e-6


@pytest.mark.parametrize("unit", UNITS)
def test_foresight_is_a_ceiling_where_it_is_claimed_to_be(unit):
    prices = random_prices(5, days=6)
    result = backtest(prices, unit)
    margin, hours = result.summary["margin"], result.hours
    assert margin["policy_da"] <= margin["perfect_da"] + 1e-6
    # Following the position is one of the choices open in real time, so moving cannot cost.
    assert margin["perfect_rt"] >= margin["perfect_da"] - 1e-6

    def physical(case):
        net = hours[f"{case}_discharge"] - hours[f"{case}_charge"]
        return net @ prices["RT"] - unit.variable_cost * hours[f"{case}_discharge"].sum()

    assert physical("policy_rt") <= physical("perfect_rt") + 1e-6


def test_one_problem_over_all_days_does_at_least_as_well():
    prices, unit = random_prices(3), UNITS[0]
    together = optimize(prices["DA"], unit, start=0, end=0, day=np.repeat([0, 1, 2], 24))
    assert together.discharge.reshape(-1, 24).sum(axis=1).max() <= 4 + 1e-6
    daily = backtest(prices, unit).summary.loc["perfect_da", "margin"]
    assert together.net @ prices["DA"] >= daily - 1e-6


# ---------------------------------------------------------------------- the policy cannot peek


def decisions(prices):
    return backtest(prices, UNITS[0]).hours


def test_policy_ignores_day_ahead_prices_it_could_not_know():
    prices = random_prices(7, days=5)
    changed = prices.copy()
    changed.loc[72:95, "DA"] = changed.loc[72:95, "DA"].to_numpy()[::-1] * 2  # day 3
    a, b = decisions(prices), decisions(changed)
    # Day 3 is offered before its prices exist, so only the position of day 4 can react.
    pd.testing.assert_series_equal(a["policy_da_position"][:96], b["policy_da_position"][:96])
    assert not np.allclose(a["policy_da_position"][96:], b["policy_da_position"][96:])
    # Real-time dispatch may use day 3's day-ahead prices on day 3, and not before.
    assert np.array_equal(a["policy_rt_discharge"][:72], b["policy_rt_discharge"][:72])


def test_policy_ignores_real_time_prices_it_could_not_know():
    """The price of hour h may first move the decision for hour h + 2, and there it does."""
    rng = np.random.default_rng(8)
    da = random_prices(8)["DA"].to_numpy()
    gap = np.zeros(72)  # real time strays from day-ahead and comes back slowly
    for t in range(1, 72):
        gap[t] = 0.9 * gap[t - 1] + rng.normal(0, 15)
    prices = table(da, da + gap)
    before = decisions(prices)
    moved_at_once = 0
    for h in range(26, 66, 2):
        changed = prices.copy()
        changed.loc[h, "RT"] += 300
        after = decisions(changed)
        first = h + battery.LAG_HOURS
        for column in ("policy_rt_charge", "policy_rt_discharge"):
            assert np.array_equal(before[column][:first], after[column][:first])
            moved_at_once += before[column][first] != after[column][first]
    assert moved_at_once > 2


def test_forecast_is_the_average_of_the_days_just_before():
    day, hour = np.repeat(range(6), 24), np.tile(range(24), 6)
    price = 10.0 * day + hour
    for lookback, wanted in ((1, 30), (2, 25), (3, 20), (9, 15)):  # days 3, 2 to 3, 1 to 3, 0 to 3
        got = battery.forecast_day_ahead(price, hour, day, 4, lookback)
        assert got == pytest.approx(wanted + np.arange(24))
    assert battery.forecast_day_ahead(price, hour, day, 0, 7) is None


def test_persistence_is_the_share_left_an_hour_later():
    assert battery.persistence(np.array([8.0, 4, 2, 1])) == pytest.approx(0.5)
    assert battery.persistence(np.array([1.0, 2, 4])) == 1  # a growing gap is not projected to grow
    assert battery.persistence(np.array([1.0, -1, 1])) == 0
    assert battery.persistence(np.zeros(5)) == battery.persistence(np.array([])) == 0


def test_persistence_is_measured_on_finished_hours_only(monkeypatch):
    lengths = []
    monkeypatch.setattr(battery, "persistence", lambda gap: lengths.append(len(gap)) or 0.0)
    decisions(random_prices(8))
    # The first change of day 1 is due at 23:30, when the hours up to 22:00 to 23:00 are complete.
    assert lengths == [0, 23, 47]


def test_policy_matches_foresight_when_every_day_is_alike():
    day = 40 + 20 * np.sin(np.arange(24) / 3.7) + np.arange(24) / 10
    prices = table(np.tile(day, 4), np.tile(day, 4))
    result = backtest(prices, UNITS[0])
    hours = result.hours
    # No forecast exists on the first day, so the battery offers nothing.
    assert hours["DA Forecast"][:24].isna().all()
    assert (hours["policy_da_position"][:24] == 0).all()
    assert hours["policy_da_margin"][24:].sum() == pytest.approx(
        hours["perfect_da_margin"][24:].sum()
    )
    # Real time equals day-ahead, so the first day's trade is all there is left to gain.
    assert result.summary.loc["policy_rt", "margin"] == pytest.approx(
        result.summary.loc["perfect_da", "margin"]
    )


# ---------------------------------------------------------------------- inputs


@pytest.mark.parametrize("day, hours", [("2025-03-09", 23), ("2025-11-02", 25)])
def test_clock_change_days_run_whole(day, hours):
    prices = random_prices(4, days=3)["DA"].to_numpy()
    start = pd.Timestamp(day, tz="America/New_York") - timedelta(hours=24)
    count = 48 + hours
    clock = pd.date_range(start, periods=count, freq="h")
    values = np.resize(prices, count)
    result = backtest(pd.DataFrame({"Interval Start": clock, "DA": values, "RT": values}), UNITS[0])
    stored = result.hours.set_index("Interval Start")["policy_rt_stored"]
    assert stored.groupby(stored.index.date).count().tolist() == [24, hours, 24]
    assert stored.groupby(stored.index.date).last().tolist() == pytest.approx([0, 0, 0], abs=1e-6)


def test_price_table_must_be_whole():
    good = table(flat(), flat())
    assert len(check_prices(good.sample(frac=1, random_state=1))) == 24
    with pytest.raises(UsgridError, match="lacks RT"):
        check_prices(good.drop(columns="RT"))
    with pytest.raises(UsgridError, match="missing or repeated"):
        check_prices(good.drop(index=5))
    with pytest.raises(UsgridError, match="whole market days"):
        check_prices(good.iloc[:-1])
    with pytest.raises(UsgridError, match="1 hour"):
        check_prices(good.assign(RT=good["RT"].where(good.index != 7)))
    with pytest.raises(UsgridError, match="time zone"):
        naive = good["Interval Start"].dt.tz_localize(None)
        check_prices(good.assign(**{"Interval Start": naive}))
    with pytest.raises(UsgridError, match="whole market days"):
        late = good["Interval Start"] + timedelta(minutes=30)
        check_prices(good.assign(**{"Interval Start": late}))


def test_the_market_day_is_never_taken_from_utc(tmp_path):
    """24 hours from midnight in New York are 05:00 to 05:00 UTC, two halves of a UTC day."""
    local, path = table(flat(), flat(h0=99)), tmp_path / "prices.parquet"
    local.assign(**{"Interval Start": local["Interval Start"].dt.tz_convert("UTC")}).to_parquet(
        path
    )
    with pytest.raises(UsgridError, match="UTC need --tz"):
        battery.read_prices(path)
    read = battery.read_prices(path, "America/New_York")
    assert read["Interval Start"].iloc[0] == pd.Timestamp("2025-01-06", tz="America/New_York")
    assert read["Interval Start"].dt.hour.iloc[0] == 0 and read["RT"].iloc[0] == 99
    # 24 hours that are whole only on the UTC clock are not a market day.
    table(flat(), flat(), tz="UTC").to_parquet(path)
    with pytest.raises(UsgridError, match="whole market days"):
        battery.read_prices(path, "America/New_York")


def test_impossible_requests_are_refused():
    for wrong in (
        (0, 4, 0.85, 1, 0),
        (1, 4, 85, 1, 0),
        (1, 4, 0.85, -1, 0),
        (1, 4, 0.85, 1, -1),
        (1, 4, 0.85, 1, 0, 1.5),
    ):
        with pytest.raises(ValueError):
            Battery(*wrong)
    with pytest.raises(UsgridError, match="No dispatch"):
        optimize([10, 20], Battery(1, 4, 0.85, 1, 0), start=0, end=4)
    with pytest.raises(ValueError, match="finite"):
        optimize([10, np.nan], Battery(1, 4, 0.85, 1, 0), start=0, end=0)


def smd(day, labels):
    return pd.DataFrame(
        {
            "Date": pd.Timestamp(day),
            "Hr_End": labels,
            "DA_LMP": np.arange(len(labels)),
            "RT_LMP": 1.0,
        }
    )


def test_isone_workbook_hours_become_times():
    labels = [f"{h:02d}" for h in range(1, 25)]
    spring = isone_hours(smd("2025-03-09", [x for x in labels if x != "02"]))
    assert len(spring) == 23
    # The hour that begins at 01:00 ends when the clock jumps from 02:00 to 03:00, so it is "03".
    assert [str(t) for t in spring["Interval Start"][1:3]] == [
        "2025-03-09 01:00:00-05:00",
        "2025-03-09 03:00:00-04:00",
    ]
    autumn = isone_hours(smd("2025-11-02", [*labels[:2], "02X", *labels[2:]]))
    assert [str(t) for t in autumn["Interval Start"][1:3]] == [
        "2025-11-02 01:00:00-04:00",
        "2025-11-02 01:00:00-05:00",
    ]
    assert autumn["DA"][2] == 2
    with pytest.raises(UsgridError, match="2025-03-10"):
        isone_hours(smd("2025-03-10", labels[:-1]))


class FakeISONE:
    def __init__(self):
        self.asked, self.drop = [], False

    def frame(self, day, minutes, price):
        n = 24 * 60 // minutes
        start = pd.date_range(pd.Timestamp(day, tz="US/Eastern"), periods=n, freq=f"{minutes}min")
        out = pd.DataFrame(
            {
                "Interval Start": start,
                "Interval End": start + timedelta(minutes=minutes),
                "Location": "HUB",
                "LMP": price,
            }
        )
        return pd.concat([out, out.assign(Location="OTHER", LMP=-1.0)])

    def get_lmp_day_ahead_hourly(self, date, end=None, verbose=False):
        self.asked.append(("da", date))
        return self.frame(date, 60, 40.0)

    def get_lmp_real_time_5_min(self, date, end=None, verbose=False):
        self.asked.append(("rt", date))
        frame = self.frame(date, 5, np.tile(np.arange(12.0), 24))
        return frame.iloc[1:] if self.drop else frame


def test_prices_through_the_catalog(tmp_path):
    source = FakeISONE()
    client = USGrid(factory=lambda dataset: source)
    ask = (
        "isone-da-lmp",
        "isone-rt-lmp-5min",
        "HUB",
        date(2025, 1, 6),
        date(2025, 1, 8),
        client,
        tmp_path,
    )
    prices = battery.catalog_prices(*ask)
    assert len(prices) == 48 and len(source.asked) == 4
    assert set(prices["DA"]) == {40.0}
    assert set(prices["RT"]) == {5.5}  # average of 0 to 11
    pd.testing.assert_frame_equal(battery.catalog_prices(*ask), prices)
    assert len(source.asked) == 4  # the second call read the saved days

    source.drop = True
    with pytest.raises(UsgridError, match="missing or repeated"):
        battery.catalog_prices(*ask[:5], client, tmp_path / "gap")
    with pytest.raises(EmptyResult, match="no location"):
        battery.catalog_prices(*ask[:2], "NOWHERE", *ask[3:])


@pytest.mark.parametrize("day, hours", [("2025-03-09", 23), ("2025-06-02", 24), ("2025-11-02", 25)])
def test_five_minute_prices_become_the_hours_of_the_market_day(day, hours):
    start = pd.date_range(day, periods=hours * 12, freq="5min", tz="America/New_York")
    frame = pd.DataFrame(
        {
            "Interval Start": start,
            "Interval End": start + timedelta(minutes=5),
            "LMP": np.repeat(np.arange(hours), 12),
        }
    )
    got = battery._hourly(frame, date.fromisoformat(day), "rt")
    assert got.tolist() == list(range(hours))
    with pytest.raises(UsgridError, match=r"rt: 2 hour\(s\) with missing"):
        battery._hourly(frame.iloc[24:], date.fromisoformat(day), "rt")
    # A second copy of one interval must not make up for another that is missing.
    twin = frame.copy()
    twin.loc[3, ["Interval Start", "Interval End"]] = twin.loc[
        11, ["Interval Start", "Interval End"]
    ].to_numpy()
    with pytest.raises(UsgridError, match=r"rt: 1 hour\(s\) with missing or repeated"):
        battery._hourly(twin, date.fromisoformat(day), "rt")


def test_an_incomplete_day_is_not_kept(tmp_path):
    source = FakeISONE()
    client = USGrid(factory=lambda dataset: source)
    ask = (
        "isone-da-lmp",
        "isone-rt-lmp-5min",
        "HUB",
        date(2025, 1, 6),
        date(2025, 1, 7),
        client,
        tmp_path,
    )
    source.drop = True
    with pytest.raises(UsgridError, match="missing or repeated"):
        battery.catalog_prices(*ask)
    source.drop = False  # the operator has filled the hole
    assert set(battery.catalog_prices(*ask)["RT"]) == {5.5}
    assert [side for side, _ in source.asked] == ["da", "rt", "rt"]


def test_two_locations_that_share_a_folder_keep_their_own_prices(tmp_path):
    class Source(FakeISONE):
        def frame(self, day, minutes, price):
            hub = super().frame(day, minutes, price).query("Location == 'HUB'")
            return pd.concat(
                [hub.assign(Location="A.B", LMP=1.0), hub.assign(Location="A_B", LMP=2.0)]
            )

    client = USGrid(factory=lambda dataset: Source())
    for name, price in (("A.B", 1.0), ("A_B", 2.0)):
        got = battery.catalog_prices(
            "isone-da-lmp",
            "isone-rt-lmp-5min",
            name,
            date(2025, 1, 6),
            date(2025, 1, 7),
            client,
            tmp_path,
        )
        assert set(got["DA"]) == {price}


def test_a_web_page_is_not_kept_as_a_workbook(tmp_path, monkeypatch):
    """ISO-NE answers 200 with a sentence for a file it does not have."""

    def page(url, **options):
        return httpx.Response(200, text="No data exists", request=httpx.Request("GET", url))

    monkeypatch.setattr(httpx, "get", page)
    with pytest.raises(UsgridError, match="did not answer with a workbook"):
        battery.isone_year(2024, url="https://example.test/2024.xlsx", root=tmp_path)
    assert not list(tmp_path.rglob("*.xlsx"))


# ---------------------------------------------------------------------- command line

UNIT = ["--power", "1", "--duration", "2", "--efficiency", "0.8", "--cycles", "1", "--cost", "2"]


def test_run_command_labels_foresight(tmp_path):
    da = flat(h2=10, h3=12, h4=20, h18=50, h19=60)
    path = tmp_path / "prices.csv"
    table(da, da).to_csv(path, index=False)
    out = tmp_path / "hours.csv"
    done = CliRunner().invoke(
        battery_cli.app, ["run", str(path), *UNIT, "--tz", "America/New_York", "--out", str(out)]
    )
    assert done.exit_code == 0, done.output
    assert done.output.count("PERFECT FORESIGHT") == 2 and done.output.count("no foresight") == 2
    assert "74" in done.output
    assert len(pd.read_csv(out)) == 24

    assert "what-if" not in done.output
    early = CliRunner().invoke(
        battery_cli.app, ["run", str(path), *UNIT, "--tz", "America/New_York", "--lag", "1"]
    )
    assert early.exit_code == 0 and "what-if" in early.output

    refused = CliRunner().invoke(battery_cli.app, ["run", str(path), *UNIT])
    assert refused.exit_code == 1 and "needs --tz" in refused.output


def test_command_defaults_match_the_module():
    defaults = inspect.signature(battery_cli.run_cmd).parameters
    assert defaults["lookback"].default == battery.LOOKBACK_DAYS
    assert defaults["lag"].default == battery.LAG_HOURS
