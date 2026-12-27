"""PUDL backend: federal filings as parquet, read over https without a key.

PUDL (Catalyst Cooperative, CC-BY-4.0) publishes cleaned EIA and FERC tables in a public S3
bucket. This is the route to PJM data for users PJM gives no API key: hourly load from
EIA-930, and prices from the sales that sellers file in FERC's Electric Quarterly Report.

Nothing here downloads a whole table. A read takes the parquet footer, drops the row groups
whose column statistics rule out a match, looks at the small text columns of the rest, and
only then fetches the wanted columns of the row groups that hold matching rows. A read that
would still pass `max_mb` of compressed data stops before it starts.

Two kinds of source, versioned differently:

- EIA tables sit in dated releases. `RELEASE` pins one, and a release does not change.
- FERC EQR has one live set, replaced each quarter, so it cannot be pinned. The file's ETag
  and modification time are what identify the copy.

Every frame carries that identity in `frame.attrs["source"]`, which pandas also writes into
parquet files, so a saved copy still says where it came from.

Methods return `Interval Start` and `Interval End` like gridstatus. EIA-930 and PUDL stamp the
end of the hour; the conversion happens here.
"""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from usgrid.client import EmptyResult, UsgridError, _import_library

RELEASE = "v2026.12.0"  # the only place the pinned PUDL release is named
BUCKET = "pudl.catalyst.coop"
REGION = "us-west-2"
LICENCE = "CC-BY-4.0"
MAX_MB = 250
THREADS = 16

_OPERATIONS = {
    "datetime_utc": "Interval End",
    "balancing_authority_code_eia": "Location",
    "demand_reported_mwh": "Load",
    "demand_forecast_mwh": "Load Forecast",
    "net_generation_reported_mwh": "Net Generation",
    "interchange_reported_mwh": "Net Interchange",
    "demand_adjusted_mwh": "Load Adjusted",
    "net_generation_adjusted_mwh": "Net Generation Adjusted",
    "interchange_adjusted_mwh": "Net Interchange Adjusted",
}
_BY_SOURCE = {
    "datetime_utc": "Interval End",
    "balancing_authority_code_eia": "Location",
    "generation_energy_source": "Energy Source",
    "net_generation_reported_mwh": "Net Generation",
    "net_generation_adjusted_mwh": "Net Generation Adjusted",
}
_BEGIN = "transaction_begin_date"
_BA = "point_of_delivery_balancing_authority"
_POINT = "point_of_delivery_specific_location"
_SELLER = "seller_company_id_ferc"
_SALES = {
    _BEGIN: "Begin Reported",
    "transaction_end_date": "End Reported",
    "timezone": "Time Zone",
    _BA: "Balancing Authority",
    _POINT: "Location",
    _SELLER: "Seller Id",
    "seller_company_name": "Seller",
    "customer_company_name": "Buyer",
    "product_name": "Product",
    "increment_name": "Increment",
    "rate_units": "Rate Units",
    "transaction_quantity": "Quantity",
    "price": "Price",
}
# EQR time-zone codes: S is a fixed standard offset, D a fixed daylight offset, P the
# prevailing local clock. Offsets are from the PUDL description of the column.
_FIXED = {
    "AS": -4, "AD": -3, "ES": -5, "ED": -4, "CS": -6, "CD": -5,
    "MS": -7, "MD": -6, "PS": -8, "PD": -7, "UT": 0,
}
_PREVAILING = {
    "AP": "America/Halifax", "EP": "America/New_York", "CP": "America/Chicago",
    "MP": "America/Denver", "PP": "America/Los_Angeles",
}
_INCREMENTS = {"5": ("REAL_TIME_5_MIN", 5), "H": ("DAY_AHEAD_HOURLY", 60)}


def url(path: str) -> str:
    return f"https://s3.{REGION}.amazonaws.com/{BUCKET}/{path}"


def _day(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        raise UsgridError(
            f"PUDL tables are dated copies, so they need a date as YYYY-MM-DD, not {value!r}."
        ) from None


def _window(start, end, tz: str) -> tuple[datetime, datetime]:
    """[start, end) in local days of `tz`, as naive UTC. One day when `end` is not given."""
    first = _day(start)
    last = _day(end) if end is not None else first + timedelta(days=1)
    if last <= first:
        raise UsgridError(f"end {last} must be after {first}; it is exclusive.")
    zone = ZoneInfo(tz)
    return tuple(
        datetime(d.year, d.month, d.day, tzinfo=zone).astimezone(UTC).replace(tzinfo=None)
        for d in (first, last)
    )


def _names(value) -> list[str]:
    """One value, a list, or the comma-separated text the command line passes."""
    parts = value.split(",") if isinstance(value, str) else value
    return [str(p).strip() for p in parts]


def _possible(stats, op: str, value) -> bool:
    """Can a row group with these column statistics hold a match? Unknown means yes."""
    if stats is None or not stats.has_min_max:
        return True
    lo, hi = stats.min, stats.max
    if op == "in":
        return any(lo <= v <= hi for v in value)
    return {"==": lo <= value <= hi, ">=": hi >= value, ">": hi > value,
            "<=": lo <= value, "<": lo < value}[op]


class PUDL:
    """Reads PUDL tables. `filesystem` and `root` are for tests; the default is the bucket."""

    def __init__(self, filesystem=None, root: str = BUCKET):
        _import_library("pandas")
        self._pq = _import_library("pyarrow.parquet")
        if filesystem is None:
            fs = _import_library("pyarrow.fs")
            filesystem = fs.S3FileSystem(
                anonymous=True, region=REGION, connect_timeout=20, request_timeout=60
            )
        self.filesystem = filesystem
        self.root = root
        self._open: dict[str, tuple[Any, Any, dict[str, Any]]] = {}

    # ------------------------------------------------------------------ reading

    def _file(self, path: str):
        if path not in self._open:
            try:
                handle = self.filesystem.open_input_file(f"{self.root}/{path}")
            except FileNotFoundError:
                raise UsgridError(
                    f"PUDL has no file {url(path)}. Old releases can be withdrawn, and an EQR "
                    "quarter appears about two months after it ends."
                ) from None
            raw = {k: v.decode() if isinstance(v, bytes) else v
                   for k, v in dict(handle.metadata() or {}).items()}
            source = {
                "url": url(path),
                "etag": str(raw.get("ETag", "")).strip('"'),
                "last_modified": str(raw.get("Last-Modified", "")),
            }
            self._open[path] = (self._pq.ParquetFile(handle), handle, source)
        return self._open[path]

    def _read(self, path: str, columns, where, max_mb=MAX_MB, each=None):
        """Rows of one file that satisfy `where`, a list of (column, operator, value).

        `each` reduces the matching rows of one row group before they are joined, for reads
        whose full result would not fit in memory.
        """
        import pyarrow as pa

        pf, handle, source = self._file(path)
        meta = pf.metadata
        index = {meta.schema.column(i).path: i for i in range(meta.num_columns)}
        wanted = list(dict.fromkeys([*columns, *(c for c, _, _ in where)]))

        def megabytes(groups, names) -> float:
            return sum(
                meta.row_group(g).column(index[n]).total_compressed_size
                for g in groups for n in names
            ) / 1e6

        def affordable(size: float) -> float:
            if size > float(max_mb):
                raise UsgridError(
                    f"This read needs {size:,.0f} MB from {source['url']}, over the limit of "
                    f"{float(max_mb):,.0f} MB. Narrow it, or pass a larger max_mb."
                )
            return size

        def fetch(g: int, names):
            # A reader keeps one buffer of fetched ranges, so threads must not share it. The
            # footer is shared, which makes a second reader free.
            reader = self._pq.ParquetFile(handle, metadata=meta, pre_buffer=True)
            return reader.read_row_group(g, columns=names, use_threads=False)

        groups = [
            g for g in range(meta.num_row_groups)
            if all(_possible(meta.row_group(g).column(index[c]).statistics, op, v)
                   for c, op, v in where)
        ]
        spent = 0.0
        text = [w for w in where if w[1] in ("==", "in")]
        with ThreadPoolExecutor(THREADS) as pool:
            if text and len(groups) > 1:
                names = [c for c, _, _ in text]
                spent = affordable(megabytes(groups, names))
                match = self._pq.filters_to_expression(text)

                def holds(g: int) -> bool:
                    return fetch(g, names).filter(match).num_rows > 0

                groups = [g for g, hit in zip(groups, pool.map(holds, groups), strict=True) if hit]
            spent = affordable(spent + megabytes(groups, wanted))
            keep = self._pq.filters_to_expression(where)

            def rows(g: int):
                table = fetch(g, wanted).filter(keep)
                return each(table) if each else table.select(list(columns))

            tables = list(pool.map(rows, groups))
        source = {
            **source,
            "licence": LICENCE,
            "row_groups_read": f"{len(groups)} of {meta.num_row_groups}",
            "compressed_mb_read": round(spent, 2),
        }
        if tables:
            joined = pa.concat_tables(tables)
        else:
            joined = pf.schema_arrow.empty_table().select(list(columns))
        return joined, source

    def _span(self, path: str, column: str) -> str:
        """First and last value of a date column, from the footer alone."""
        meta = self._file(path)[0].metadata
        names = [meta.schema.column(i).path for i in range(meta.num_columns)]
        stats = [meta.row_group(g).column(names.index(column)).statistics
                 for g in range(meta.num_row_groups)]
        known = [s for s in stats if s is not None and s.has_min_max]
        if not known:
            return "an unknown period"
        return f"{min(s.min for s in known)} to {max(s.max for s in known)}"

    @staticmethod
    def _pandas(table, names: dict[str, str]):
        """Plain text columns instead of categories, so frames join and compare normally."""
        frame = table.to_pandas()
        for column in frame.columns:
            if frame[column].dtype == "category":
                frame[column] = frame[column].astype(object)
        return frame.rename(columns=names)

    # ------------------------------------------------------------------ EIA-930

    def _hourly(self, table: str, names, date, end, area, tz, release, max_mb, order):
        start, stop = _window(date, end, tz)
        path = f"{release}/{table}.parquet"
        where = [("datetime_utc", ">", start), ("datetime_utc", "<=", stop)]
        if area is not None:
            where.append(("balancing_authority_code_eia", "in", _names(area)))
        rows, source = self._read(path, list(names), where, max_mb)
        if rows.num_rows == 0:
            raise EmptyResult(
                f"No {table} rows for area {area or 'any'}. PUDL {release} covers "
                f"{self._span(path, 'datetime_utc')} UTC."
            )
        frame = self._pandas(rows, names)
        ending = frame["Interval End"].dt.tz_localize("UTC").dt.tz_convert(tz)
        frame["Interval End"] = ending
        frame.insert(0, "Interval Start", ending - timedelta(hours=1))
        frame = frame.sort_values(order).reset_index(drop=True)
        frame.attrs["source"] = {"release": release, **source}
        return frame

    def hourly_operations(
        self, date, end=None, area=None, tz="UTC", release=RELEASE, max_mb=MAX_MB
    ):
        """EIA-930 demand, day-ahead forecast, net generation and net interchange, MWh."""
        return self._hourly("core_eia930__hourly_operations", _OPERATIONS, date, end, area, tz,
                            release, max_mb, ["Location", "Interval Start"])

    def hourly_generation_by_source(
        self, date, end=None, area=None, tz="UTC", release=RELEASE, max_mb=MAX_MB
    ):
        """EIA-930 net generation by energy source, MWh, one row per source and hour."""
        return self._hourly("core_eia930__hourly_net_generation_by_energy_source", _BY_SOURCE,
                            date, end, area, tz, release, max_mb,
                            ["Location", "Interval Start", "Energy Source"])

    # ------------------------------------------------------------------ EIA-860M, EIA-923

    def generators(self, date, state=None, area=None, release=RELEASE, max_mb=MAX_MB):
        """Every generator as EIA-860M described it on `date`, from PUDL's change log."""
        day = _day(date)
        path = f"{release}/core_eia860m__changelog_generators.parquet"
        where = [("report_date", "<=", day), ("valid_until_date", ">", day)]
        if state is not None:
            where.append(("state", "in", _names(state)))
        if area is not None:
            where.append(("balancing_authority_code_eia", "in", _names(area)))
        columns = self._file(path)[0].schema_arrow.names
        rows, source = self._read(path, columns, where, max_mb)
        if rows.num_rows == 0:
            raise EmptyResult(
                f"No generators on {day}. PUDL {release} holds reports for "
                f"{self._span(path, 'report_date')}."
            )
        frame = self._pandas(rows, {})
        frame = frame.sort_values(["plant_id_eia", "generator_id"]).reset_index(drop=True)
        frame.attrs["source"] = {"release": release, **source}
        return frame

    def plant_generation(self, date, end=None, plant=None, release=RELEASE, max_mb=MAX_MB):
        """EIA-923 monthly fuel burn and net generation by plant, fuel and prime mover.

        `date` names a month by any of its days; `end` is an exclusive later month.
        """
        first = _day(date).replace(day=1)
        last = _day(end).replace(day=1) if end is not None else first + timedelta(days=1)
        if last <= first:
            raise UsgridError("end must fall in a later month; it is exclusive.")
        path = f"{release}/core_eia923__monthly_generation_fuel.parquet"
        where = [("report_date", ">=", first), ("report_date", "<", last)]
        if plant is not None:
            where.append(("plant_id_eia", "in", [int(p) for p in _names(str(plant))]))
        columns = self._file(path)[0].schema_arrow.names
        rows, source = self._read(path, columns, where, max_mb)
        if rows.num_rows == 0:
            raise EmptyResult(
                f"No EIA-923 rows from {first}. PUDL {release} covers "
                f"{self._span(path, 'report_date')}."
            )
        order = ["report_date", "plant_id_eia", "energy_source_code", "prime_mover_code"]
        frame = self._pandas(rows, {}).sort_values(order).reset_index(drop=True)
        frame.attrs["source"] = {"release": release, **source}
        return frame

    # ------------------------------------------------------------------ FERC EQR

    @staticmethod
    def _quarters(first: date, last: date) -> list[str]:
        """Quarter files that hold the days [first, last)."""
        found, day = [], first
        while day < last:
            name = f"{day.year}q{(day.month + 2) // 3}"
            if name not in found:
                found.append(name)
            day += timedelta(days=1)
        return found

    def _sales(self, date, end, where, columns, tz, max_mb):
        import pandas as pd
        import pyarrow as pa

        start, stop = _window(date, end, tz)
        # Begin times are local clock times in each row's own zone, UTC-8 to UTC.
        near = [(_BEGIN, ">=", start - timedelta(hours=8)), (_BEGIN, "<", stop)]
        last = _day(end) if end is not None else _day(date) + timedelta(days=1)
        tables, sources, left = [], [], float(max_mb)
        for quarter in self._quarters(_day(date), last):
            path = f"ferceqr/core_ferceqr__transactions/{quarter}.parquet"
            table, source = self._read(path, columns, [*where, *near], left)
            left -= source["compressed_mb_read"]
            tables.append(table)
            sources.append(source)
        frame = self._pandas(pa.concat_tables(tables), _SALES)
        begin = pd.Series(pd.NaT, index=frame.index, dtype="datetime64[us, UTC]")
        for code, clock in frame.groupby("Time Zone")["Begin Reported"]:
            if code in _FIXED:
                stamped = (clock - timedelta(hours=_FIXED[code])).dt.tz_localize("UTC")
            elif code in _PREVAILING:
                # The repeated hour of the fall-back day has no unique UTC time: left empty.
                stamped = clock.dt.tz_localize(
                    _PREVAILING[code], ambiguous="NaT", nonexistent="NaT"
                ).dt.tz_convert("UTC")
            else:
                continue
            begin.loc[clock.index] = stamped.astype(begin.dtype)
        lo, hi = (pd.Timestamp(t, tz="UTC") for t in (start, stop))
        inside = (begin >= lo) & (begin < hi)
        local = [pd.Timestamp(d) for d in (_day(date), last)]
        unplaced = begin.isna() & frame["Begin Reported"].between(*local, inclusive="left")
        frame.insert(0, "Interval Start", begin.dt.tz_convert(tz))
        frame = frame[inside | unplaced].reset_index(drop=True)
        return frame, sources[0] if len(sources) == 1 else {"files": sources}

    def eqr_transactions(
        self, date, end=None, location=None, seller_id=None, ba=None, product=None,
        increment=None, tz="UTC", max_mb=MAX_MB,
    ):
        """Filed sales that begin in [date, end), one row per transaction as reported.

        Needs `location` (exact text) or `seller_id` (FERC company id): a quarter is over
        3 GB and only these two narrow a read enough.
        """
        if location is None and seller_id is None:
            raise UsgridError(
                "EQR transactions need location= or seller_id=. One quarter is over 3 GB; "
                "`usgrid call pjm-eqr-locations --date <day>` lists PJM delivery points."
            )
        chosen = {_POINT: location, _SELLER: seller_id, _BA: ba, "product_name": product,
                  "increment_name": increment}
        # One value, not a list: delivery point names contain commas.
        where = [(c, "==", str(v)) for c, v in chosen.items() if v is not None]
        frame, source = self._sales(date, end, where, list(_SALES), tz, max_mb)
        if frame.empty:
            raise EmptyResult(f"No filed sales on {date} for {[w[2] for w in where]}.")
        order = ["Interval Start", "Location", "Seller", "Begin Reported"]
        frame = frame.sort_values(order).reset_index(drop=True)
        frame.attrs["source"] = source
        return frame

    def eqr_prices(
        self, date, end=None, location="WESTERN HUB", increment="H", ba="PJM", buyer="PJM",
        tz="America/New_York", max_mb=MAX_MB,
    ):
        """Price per interval at one delivery point, from energy sales to the market operator.

        Sellers who sell to the operator at the same point and interval are paid the same
        price, so the median over sellers is that price and `Price Min` to `Price Max` shows
        whether they agree. Bilateral sales are left out by the `buyer` text.
        """
        if increment not in _INCREMENTS:
            raise UsgridError(f"increment is one of {', '.join(_INCREMENTS)}, not {increment!r}.")
        market, minutes = _INCREMENTS[increment]
        where = [(_POINT, "==", location), (_BA, "==", ba), ("product_name", "==", "ENERGY"),
                 ("increment_name", "==", increment), ("rate_units", "==", "$/MWH")]
        columns = [_BEGIN, "timezone", _POINT, _SELLER, "customer_company_name", "price"]
        frame, source = self._sales(date, end, where, columns, tz, max_mb)
        sold = frame["Buyer"].str.contains(re.escape(buyer), case=False, na=False)
        frame = frame[sold]
        placed = frame.dropna(subset=["Interval Start"])
        if placed.empty:
            raise EmptyResult(
                f"No {market} sales to {buyer} at {location!r} on {date}. Names must match "
                "exactly; `usgrid call pjm-eqr-locations --date <day>` lists them."
            )
        out = placed.groupby("Interval Start").agg(
            **{"Price": ("Price", "median"), "Price Min": ("Price", "min"),
               "Price Max": ("Price", "max"), "Sellers": ("Seller Id", "nunique")}
        ).reset_index()
        out.insert(1, "Interval End", out["Interval Start"] + timedelta(minutes=minutes))
        out.insert(2, "Market", market)
        out.insert(3, "Location", location)
        out.attrs["source"] = {**source, "rows_without_utc_time": int(len(frame) - len(placed))}
        return out

    def eqr_locations(self, date, ba="PJM", contains=None, max_mb=MAX_MB):
        """Delivery points with energy sales in the quarter that holds `date`."""
        import pyarrow as pa

        quarter = self._quarters(_day(date), _day(date) + timedelta(days=1))[0]
        keys = [_POINT, _SELLER, "increment_name"]

        def count(table):
            plain = pa.table({k: table[k].cast(pa.string()) for k in keys})
            return plain.group_by(keys).aggregate([([], "count_all")])

        table, source = self._read(
            f"ferceqr/core_ferceqr__transactions/{quarter}.parquet", keys,
            [(_BA, "==", ba), ("product_name", "==", "ENERGY")], max_mb, each=count,
        )
        frame = table.to_pandas()
        if contains is not None and len(frame):
            frame = frame[frame[_POINT].str.contains(re.escape(contains), case=False, na=False)]
        if frame.empty:
            raise EmptyResult(f"No {ba} delivery point matches {contains!r} in {quarter}.")
        rows = frame["count_all"]
        frame = frame.assign(
            hourly=rows.where(frame["increment_name"] == "H", 0),
            five=rows.where(frame["increment_name"] == "5", 0),
        )
        out = frame.groupby(_POINT).agg(
            **{"Rows": ("count_all", "sum"), "Hourly Rows": ("hourly", "sum"),
               "5-Minute Rows": ("five", "sum"), "Sellers": (_SELLER, "nunique")}
        ).reset_index().rename(columns={_POINT: "Location"})
        out.insert(0, "Quarter", quarter)
        out = out.sort_values(["Rows", "Location"], ascending=[False, True])
        out = out.reset_index(drop=True)
        out.attrs["source"] = source
        return out
