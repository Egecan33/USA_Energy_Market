"""`usgrid battery`: get hourly prices for one location, then back test a battery on them."""

from __future__ import annotations

import time
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.markup import escape
from rich.table import Table

app = typer.Typer(
    help="Battery energy arbitrage back test, with and without foresight.", no_args_is_help=True
)
console = Console()

Day = Annotated[datetime, typer.Option(formats=["%Y-%m-%d"])]
Out = Annotated[Path, typer.Option(help="Price file to write, .parquet")]

# Case names for the table, and which prices each one had to know before they were published.
CASES = {
    "perfect_da": ("perfect DA", "PERFECT FORESIGHT of the day-ahead prices"),
    "perfect_rt": ("perfect DA + RT", "PERFECT FORESIGHT of day-ahead and real-time prices"),
    "policy_da": ("policy DA", "no foresight: day-ahead prices of earlier days"),
    "policy_rt": ("policy DA + RT", "no foresight: the same, and real-time prices once known"),
}


@contextmanager
def _plain_errors() -> Iterator[None]:
    """Show a refused input as one line and exit code 1, not as a traceback."""
    from usgrid.client import UsgridError

    try:
        yield
    except (UsgridError, ValueError, FileNotFoundError) as exc:
        console.print(f"[red]Error:[/] {escape(str(exc))}")
        raise typer.Exit(1) from exc


def _save(prices, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    prices.to_parquet(out, index=False)
    clock = prices["Interval Start"]
    console.print(f"Wrote {out}: {len(prices):,} hours, {clock.iloc[0]} to {clock.iloc[-1]}")


@app.command("isone-year")
def isone_year_cmd(
    year: Annotated[int, typer.Option(help="Calendar year")],
    out: Out,
    sheet: Annotated[
        str, typer.Option(help="ISO NE CA is the Hub; or a zone, such as CT")
    ] = "ISO NE CA",
    url: Annotated[str | None, typer.Option(help="Workbook address, if not a known year")] = None,
) -> None:
    """A full year of ISO-NE prices from its public hourly workbook (one file, about 8 MB)."""
    from usgrid import battery

    with _plain_errors():
        _save(battery.isone_year(year, sheet, url), out)


@app.command("fetch")
def fetch_cmd(
    da_key: Annotated[str, typer.Option(help="Day-ahead catalog key, such as miso-da-lmp")],
    rt_key: Annotated[str, typer.Option(help="Real-time key, hourly or 5-minute")],
    location: Annotated[str, typer.Option(help="Node or hub, exact name in the data")],
    start: Day,
    end: Annotated[datetime, typer.Option(formats=["%Y-%m-%d"], help="Exclusive")],
    out: Out,
) -> None:
    """Prices at any location through usgrid: one download per key and day, resumable."""
    from usgrid import battery

    with _plain_errors():
        _save(battery.catalog_prices(da_key, rt_key, location, start.date(), end.date()), out)


@app.command("run")
def run_cmd(
    prices: Annotated[Path, typer.Argument(help="Hourly Interval Start, DA, RT (.parquet, .csv)")],
    power: Annotated[float, typer.Option(help="MW, charging and discharging")],
    duration: Annotated[float, typer.Option(help="Hours of discharge at full power")],
    efficiency: Annotated[float, typer.Option(help="Round trip, 0 to 1")],
    cycles: Annotated[float, typer.Option(help="Full cycles allowed per market day")],
    cost: Annotated[float, typer.Option(help="Variable cost, $ per MWh delivered")],
    start_charge: Annotated[float, typer.Option(help="Share stored when the run begins")] = 0.0,
    end_charge: Annotated[float, typer.Option(help="Share stored at the end of each day")] = 0.0,
    lookback: Annotated[int, typer.Option(help="Policy: days averaged for the forecast")] = 7,
    lag: Annotated[int, typer.Option(help="Policy: age in hours of the newest RT price")] = 2,
    tz: Annotated[str | None, typer.Option(help="Market time zone, for a CSV or UTC times")] = None,
    out: Annotated[Path | None, typer.Option(help="Write every hour, .parquet or .csv")] = None,
) -> None:
    """Back test one battery four ways: with perfect foresight, and with known prices only."""
    from usgrid import battery

    with _plain_errors():
        unit = battery.Battery(power, duration, efficiency, cycles, cost, start_charge, end_charge)
        table = battery.read_prices(prices, tz)
        began = time.perf_counter()
        result = battery.backtest(table, unit, lookback_days=lookback, lag_hours=lag)
        took = time.perf_counter() - began

    clock = table["Interval Start"]
    t = Table(
        title=f"{power:g} MW, {duration:g} h, {efficiency:.0%} round trip, "
        f"{clock.iloc[0]:%Y-%m-%d} to {clock.iloc[-1]:%Y-%m-%d}"
    )
    t.add_column("case", no_wrap=True)
    for name in ("DA $", "RT $", "cost $", "net $", "$/kW", "cycles"):
        t.add_column(name, justify="right", no_wrap=True)
    for name, row in result.summary.iterrows():
        columns = ("day_ahead", "real_time", "variable_cost", "margin")
        money = (f"{round(row[c]) + 0:,}" for c in columns)
        t.add_row(
            CASES[name][0], *money, f"{row['margin_per_kw']:.2f}", f"{row['cycles_per_day']:.2f}"
        )
    console.print(t)
    for case, needs in CASES.values():
        console.print(f"{case:<17}{needs}", highlight=False)
    if lag < battery.LAG_HOURS:
        console.print(
            "With --lag 1 the policy uses a price that is not complete when ISO-NE's "
            "changes are due, 30 minutes before the hour. Read that row as a what-if."
        )
    known, best = (result.summary["margin"][c] for c in ("policy_da", "perfect_da"))
    if best > 0:
        console.print(
            f"Day-ahead only, the policy keeps {known / best:.0%} of the best possible schedule."
        )
    console.print(
        "The perfect rows are for study: nobody can know those prices in time. Energy "
        "only, without ancillary services, capacity payments, fees or taxes."
    )
    console.print(f"Solved in {took:.1f} s.")
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.suffix == ".csv":
            result.hours.to_csv(out, index=False)
        else:
            result.hours.to_parquet(out, index=False)
        console.print(f"Wrote {escape(str(out))}")
