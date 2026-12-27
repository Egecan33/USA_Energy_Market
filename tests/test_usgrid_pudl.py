"""The PUDL backend against small parquet files written here. No network."""

import json
from datetime import UTC, date, datetime, timedelta

import pandas as pd
import pytest

pa = pytest.importorskip("pyarrow")
pq = pytest.importorskip("pyarrow.parquet")
pafs = pytest.importorskip("pyarrow.fs")

from typer.testing import CliRunner  # noqa: E402

from usgrid import catalog, checks, cli, pudl  # noqa: E402
from usgrid.client import EmptyResult, USGrid, UsgridError  # noqa: E402
from usgrid.ledger import Ledger  # noqa: E402

BEGIN = datetime(2025, 7, 1)


def _write(root, path, frame, categories=(), row_group_size=None):
    """Timestamps in microseconds and dictionary text columns, as PUDL writes them."""
    table = pa.Table.from_pandas(frame, preserve_index=False)
    for i, column in enumerate(table.schema):
        if column.name in categories:
            table = table.set_column(i, column.name, table[column.name].dictionary_encode())
        elif pa.types.is_timestamp(column.type):
            table = table.set_column(i, column.name, table[column.name].cast(pa.timestamp("us")))
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(table, target, row_group_size=row_group_size)


def _operations(root, start, hours, release=pudl.RELEASE, bump=0.0):
    """Two authorities, hour-ending UTC stamps; PJM load is 100,000 plus the row number."""
    rows = []
    for code, base in (("ERCO", 50_000.0), ("PJM", 100_000.0)):
        for i in range(hours):
            load = base + i + bump
            rows.append({
                "datetime_utc": start + timedelta(hours=i + 1),
                "balancing_authority_code_eia": code,
                "demand_reported_mwh": load, "demand_forecast_mwh": load - 10,
                "net_generation_reported_mwh": load + 5, "interchange_reported_mwh": 5.0,
                "demand_adjusted_mwh": load, "net_generation_adjusted_mwh": load + 5,
                "interchange_adjusted_mwh": 5.0,
            })
    _write(root, f"{release}/core_eia930__hourly_operations.parquet", pd.DataFrame(rows),
           row_group_size=24)


def _sale(begin, price, seller="C1", buyer="PJM Settlement, Inc.", zone="EP", point="WESTERN HUB",
          ba="PJM", product="ENERGY", increment="H", units="$/MWH"):
    return {
        "transaction_begin_date": begin, "transaction_end_date": begin + timedelta(hours=1),
        "timezone": zone, "point_of_delivery_balancing_authority": ba,
        "point_of_delivery_specific_location": point, "seller_company_id_ferc": seller,
        "seller_company_name": f"Seller {seller}", "customer_company_name": buyer,
        "product_name": product, "increment_name": increment, "rate_units": units,
        "transaction_quantity": 1.0, "price": price,
    }


def _eqr(root, quarter, rows, row_group_size=None):
    _write(root, f"ferceqr/core_ferceqr__transactions/{quarter}.parquet", pd.DataFrame(rows),
           categories=("timezone", "product_name", "increment_name", "rate_units"),
           row_group_size=row_group_size)


@pytest.fixture
def backend(tmp_path):
    return pudl.PUDL(filesystem=pafs.LocalFileSystem(), root=tmp_path.as_posix())


@pytest.fixture
def client(backend):
    return USGrid(factory=lambda dataset: backend)


def test_pjm_load_is_one_eastern_day_and_moves_hour_ending_to_interval_start(tmp_path, client):
    _operations(tmp_path, BEGIN, 72)
    frame = client.call("pjm-load-930", "2025-07-02")
    assert len(frame) == 24 and set(frame["Location"]) == {"PJM"}
    assert str(frame["Interval Start"].iloc[0]) == "2025-07-02 00:00:00-04:00"
    assert str(frame["Interval End"].iloc[-1]) == "2025-07-03 00:00:00-04:00"
    # The hour that ends 05:00 UTC is hour ending 1 in the East, row 28 of the fixture.
    assert frame["Load"].iloc[0] == 100_028.0
    assert checks.interval_counts(frame, "pjm", 60)["status"] == "ok"


@pytest.mark.parametrize(("day", "hours"), [("2025-03-09", 23), ("2025-11-02", 25)])
def test_daylight_saving_days_have_their_real_length(tmp_path, client, day, hours):
    start = datetime.fromisoformat(day) - timedelta(days=1)
    _operations(tmp_path, start, 72)
    frame = client.call("pjm-load-930", day)
    assert len(frame) == hours
    assert checks.interval_counts(frame, "pjm", 60)["status"] == "ok"


def test_generic_key_uses_utc_days_and_takes_several_areas(tmp_path, client):
    _operations(tmp_path, BEGIN, 48)
    frame = client.call("eia-930-operations", "2025-07-01", "2025-07-03", area="PJM, ERCO")
    assert frame.groupby("Location").size().to_dict() == {"ERCO": 48, "PJM": 48}
    assert str(frame["Interval Start"].iloc[0]) == "2025-07-01 00:00:00+00:00"


def test_only_matching_row_groups_are_read(tmp_path, client):
    _operations(tmp_path, BEGIN, 240)
    source = client.call("eia-930-operations", "2025-07-03", area="PJM").attrs["source"]
    assert source["row_groups_read"] == "1 of 20"


def test_many_row_groups_read_in_parallel_stay_in_order(tmp_path):
    """Threads sharing one pre-buffering reader crashed the process; each read has its own."""
    n = 15_000
    _write(tmp_path, "r/t.parquet", pd.DataFrame({"k": "x", "i": range(n)}), row_group_size=50)
    for _ in range(5):
        backend = pudl.PUDL(filesystem=pafs.LocalFileSystem(), root=tmp_path.as_posix())
        table, source = backend._read("r/t.parquet", ["i"], [("k", "==", "x")])
        assert table["i"].to_pylist() == list(range(n))
        assert source["row_groups_read"] == "300 of 300"


def test_reads_over_the_limit_are_refused(tmp_path, client):
    _operations(tmp_path, BEGIN, 48)
    with pytest.raises(UsgridError, match="over the limit"):
        client.call("pjm-load-930", "2025-07-01", max_mb="0.0001")


def test_release_is_pinned_recorded_and_can_be_overridden(tmp_path, client):
    _operations(tmp_path, BEGIN, 48)
    _operations(tmp_path, BEGIN, 48, release="v2025.9.1", bump=7)
    now = client.call("eia-930-operations", "2025-07-01", area="PJM")
    then = client.call("eia-930-operations", "2025-07-01", area="PJM", release="v2025.9.1")
    assert now.attrs["source"]["release"] == pudl.RELEASE
    assert now.attrs["source"]["licence"] == "CC-BY-4.0"
    assert then.attrs["source"]["release"] == "v2025.9.1"
    assert (then["Load"] - now["Load"]).unique().tolist() == [7.0]
    with pytest.raises(UsgridError, match="no file"):
        client.call("eia-930-operations", "2025-07-01", release="v1900.1.0")


def test_source_survives_the_ledger(tmp_path, backend):
    _operations(tmp_path, BEGIN, 48)
    ledger = Ledger(tmp_path / "ledger", clock=lambda: datetime(2026, 1, 1, tzinfo=UTC))
    USGrid(factory=lambda d: backend, ledger=ledger).call("pjm-load-930", "2025-07-01")
    saved = ledger.as_of("pjm-load-930", datetime(2026, 1, 2, tzinfo=UTC), date="2025-07-01")
    assert saved.attrs["source"]["release"] == pudl.RELEASE


def test_dates_outside_the_release_and_words_for_dates_are_named(tmp_path, client):
    _operations(tmp_path, BEGIN, 48)
    with pytest.raises(EmptyResult, match="covers 2025-07-01 01:00:00 to 2025-07-03 00:00:00"):
        client.call("pjm-load-930", "2026-07-01")
    with pytest.raises(UsgridError, match="YYYY-MM-DD"):
        client.call("pjm-load-930", "latest")
    with pytest.raises(UsgridError, match="exclusive"):
        client.call("pjm-load-930", "2025-07-01", "2025-07-01")


def test_a_fixed_argument_cannot_be_changed(tmp_path, client):
    _operations(tmp_path, BEGIN, 48)
    with pytest.raises(UsgridError, match="fixes area='PJM'"):
        client.call("pjm-load-930", "2025-07-01", area="MISO")
    with pytest.raises(UsgridError, match="does not take 'node'.*release") as error:
        client.call("pjm-load-930", "2025-07-01", node="x")
    assert "area" not in str(error.value)


def test_generation_by_source_keeps_unreported_sources_as_missing(tmp_path, client):
    rows = [
        {"datetime_utc": BEGIN + timedelta(hours=h + 1), "balancing_authority_code_eia": "PJM",
         "generation_energy_source": source, "net_generation_reported_mwh": value,
         "net_generation_adjusted_mwh": value}
        for h in range(48) for source, value in (("coal", 10.0), ("geothermal", None))
    ]
    _write(tmp_path, f"{pudl.RELEASE}/core_eia930__hourly_net_generation_by_energy_source.parquet",
           pd.DataFrame(rows), categories=("generation_energy_source",))
    frame = client.call("pjm-fuel-mix-930", "2025-07-01")
    assert len(frame) == 48
    by_source = frame.groupby("Energy Source")["Net Generation"].count().to_dict()
    assert by_source == {"coal": 24, "geothermal": 0}


def test_interval_check_counts_each_energy_source_on_its_own(capsys):
    starts = pd.date_range("2025-07-01", periods=24, freq="h", tz="America/New_York")
    frame = pd.concat([
        pd.DataFrame({"Interval Start": starts, "Location": "PJM", "Energy Source": source})
        for source in ("coal", "gas")
    ])
    cli._run_checks("pjm-fuel-mix-930", frame)
    assert capsys.readouterr().out.count('"status": "ok"') == 2
    cli._run_checks("pjm-fuel-mix-930", frame.iloc[1:])
    assert "PJM / coal" in capsys.readouterr().out


def test_generators_are_the_rows_valid_on_the_date(tmp_path, client):
    rows = [
        ("1", "P", date(2025, 1, 1), date(2025, 6, 1)),
        ("1", "OP", date(2025, 6, 1), date(2025, 9, 1)),
        ("2", "RE", date(2024, 1, 1), date(2025, 9, 1)),
    ]
    frame = pd.DataFrame(rows, columns=["generator_id", "operational_status_code",
                                        "report_date", "valid_until_date"])
    frame = frame.assign(plant_id_eia=3, state="PA", balancing_authority_code_eia="PJM")
    _write(tmp_path, f"{pudl.RELEASE}/core_eia860m__changelog_generators.parquet", frame)
    status = {
        day: client.call("eia-860m-generators", day, state="PA")["operational_status_code"].tolist()
        for day in ("2025-05-31", "2025-06-01")
    }
    assert status == {"2025-05-31": ["P", "RE"], "2025-06-01": ["OP", "RE"]}
    with pytest.raises(EmptyResult, match="holds reports for 2024-01-01 to 2025-06-01"):
        client.call("eia-860m-generators", "2025-09-01")


def test_plant_generation_reads_whole_months(tmp_path, client):
    frame = pd.DataFrame([
        {"report_date": date(2025, m, 1), "plant_id_eia": plant, "energy_source_code": "NG",
         "prime_mover_code": "CT", "net_generation_mwh": float(m)}
        for m in range(1, 7) for plant in (3, 10)
    ])
    _write(tmp_path, f"{pudl.RELEASE}/core_eia923__monthly_generation_fuel.parquet", frame)
    one = client.call("eia-923-generation-fuel", "2025-02-14", plant="3")
    assert one["net_generation_mwh"].tolist() == [2.0]
    span = client.call("eia-923-generation-fuel", "2025-02-01", "2025-05-01")
    assert sorted(set(span["net_generation_mwh"])) == [2.0, 3.0, 4.0]


def test_eqr_price_is_the_median_of_sales_to_pjm(tmp_path, client):
    hours = [datetime(2025, 7, 1) + timedelta(hours=h) for h in range(48)]
    rows = [_sale(h, 40.0 + h.hour, seller=s) for h in hours for s in ("C1", "C2", "C3")]
    noon = datetime(2025, 7, 1, 12)
    rows += [
        _sale(noon, 52.01, seller="C4"),                         # rounds differently
        _sale(noon, 99.0, seller="C5", buyer="Some Utility"),     # bilateral deal
        _sale(noon, 98.0, seller="C6", increment="5"),            # real time
        _sale(noon, 97.0, seller="C7", product="CAPACITY"),
        _sale(noon, 96.0, seller="C8", point="Western Hub"),      # another spelling
    ]
    _eqr(tmp_path, "2025q3", rows)
    frame = client.call("pjm-eqr-da-prices", "2025-07-01")
    assert len(frame) == 24
    assert checks.interval_counts(frame, "pjm", 60)["status"] == "ok"
    row = frame[frame["Interval Start"].dt.hour == 12].iloc[0]
    assert (row["Price"], row["Price Min"], row["Price Max"], row["Sellers"]) == (52, 52, 52.01, 4)
    assert row["Market"] == "DAY_AHEAD_HOURLY"
    five = client.call("pjm-eqr-rt-prices", "2025-07-01")
    assert five["Price"].tolist() == [98.0]
    assert five["Interval End"].iloc[0] - five["Interval Start"].iloc[0] == timedelta(minutes=5)
    with pytest.raises(EmptyResult, match="pjm-eqr-locations"):
        client.call("pjm-eqr-da-prices", "2025-07-01", location="NOWHERE")


def test_eqr_time_zone_codes_become_one_clock(tmp_path, client):
    """One instant filed under four clocks, and a row whose local date is the day before."""
    _eqr(tmp_path, "2025q3", [
        _sale(datetime(2025, 7, 2, 12), 1.0, seller="C1", zone="EP"),
        _sale(datetime(2025, 7, 2, 11), 2.0, seller="C1", zone="ES"),
        _sale(datetime(2025, 7, 2, 11), 3.0, seller="C1", zone="CD"),
        _sale(datetime(2025, 7, 2, 16), 4.0, seller="C1", zone="UT"),
        _sale(datetime(2025, 7, 1, 23), 5.0, seller="C1", zone="CP"),
        _sale(datetime(2025, 7, 2, 23), 6.0, seller="C1", zone="CP"),
    ])
    frame = client.call("ferc-eqr-transactions", "2025-07-02", seller_id="C1",
                        tz="America/New_York")
    got = frame.set_index("Price")["Interval Start"].astype(str).to_dict()
    assert {got[p] for p in (1.0, 2.0, 3.0, 4.0)} == {"2025-07-02 12:00:00-04:00"}
    assert got[5.0] == "2025-07-02 00:00:00-04:00"
    assert 6.0 not in got


def test_eqr_repeated_hour_is_left_out_of_prices_and_kept_in_transactions(tmp_path, client):
    clock = [datetime(2025, 11, 2) + timedelta(hours=h) for h in range(24)]
    rows = [_sale(h, 30.0) for h in clock] + [_sale(clock[1], 31.0)]
    _eqr(tmp_path, "2025q4", rows)
    prices = client.call("pjm-eqr-da-prices", "2025-11-02")
    assert len(prices) == 23
    assert prices.attrs["source"]["rows_without_utc_time"] == 2
    problem = checks.interval_counts(prices, "pjm", 60)["problems"][0]
    assert (problem["rows"], problem["want"]) == (23, 25)
    sales = client.call("ferc-eqr-transactions", "2025-11-02", location="WESTERN HUB",
                        tz="America/New_York")
    assert len(sales) == 25 and sales["Interval Start"].isna().sum() == 2


def test_eqr_range_crosses_quarter_files(tmp_path, client):
    _eqr(tmp_path, "2025q2", [_sale(datetime(2025, 6, 30, 5), 10.0)])
    _eqr(tmp_path, "2025q3", [_sale(datetime(2025, 7, 1, 5), 20.0)])
    frame = client.call("pjm-eqr-da-prices", "2025-06-30", "2025-07-02")
    assert frame["Price"].tolist() == [10.0, 20.0]
    assert len(frame.attrs["source"]["files"]) == 2


def test_eqr_transactions_need_a_narrow_question(client):
    with pytest.raises(UsgridError, match="location= or seller_id="):
        client.call("ferc-eqr-transactions", "2025-07-01")


def test_eqr_locations_count_rows_and_sellers(tmp_path, client):
    day = datetime(2025, 7, 1)
    _eqr(tmp_path, "2025q3", [
        _sale(day, 1.0, seller="C1"), _sale(day, 1.0, seller="C2"),
        _sale(day, 1.0, seller="C1", increment="5"),
        _sale(day, 1.0, point="BUS 13 KV"), _sale(day, 1.0, point="INDIANA.HUB", ba="MISO"),
    ], row_group_size=2)
    frame = client.call("pjm-eqr-locations", "2025-08-15")
    top = frame.iloc[0]
    assert (top["Location"], top["Rows"], top["Hourly Rows"], top["5-Minute Rows"],
            top["Sellers"]) == ("WESTERN HUB", 3, 2, 1, 2)
    assert set(frame["Location"]) == {"WESTERN HUB", "BUS 13 KV"}
    assert client.call("pjm-eqr-locations", "2025-08-15", contains="bus")["Rows"].tolist() == [1]


def test_describe_shows_the_release_and_the_fixed_arguments():
    out = json.loads(CliRunner().invoke(cli.app, ["describe", "pjm-load-930"]).output)
    assert out["release"] == pudl.RELEASE and out["fixed"]["area"] == "PJM"
    assert catalog.get("pjm-eqr-da-prices").release is None
    assert catalog.get("isone-da-lmp").release is None


def test_command_line_call_checks_and_prints_the_source(tmp_path, backend, monkeypatch):
    _operations(tmp_path, BEGIN, 48)
    monkeypatch.setattr(USGrid, "_default_factory", staticmethod(lambda dataset: backend))
    result = CliRunner().invoke(cli.app, ["call", "pjm-load-930", "--date", "2025-07-01",
                                          "--check"])
    assert result.exit_code == 0, result.output
    text = "".join(result.output.split())
    assert f'"release":"{pudl.RELEASE}"' in text
    assert text.count('"status":"ok"') == 2
