"""`usgrid spreads`: how far real-time prices sat from day-ahead prices, and what is missing."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.markup import escape
from rich.table import Table

from usgrid.ledger import DEFAULT_ROOT, Ledger

app = typer.Typer(
    help="Compare day-ahead with real-time prices at a hub or node, hour by hour.",
    no_args_is_help=True,
)
# Wide enough for every column: rich shortens numbers with "..." instead of wrapping them.
console = Console(width=max(Console().width, 110))

SIGN = "Spread = real time minus day ahead, $/MWh. Above zero, real time was higher."


class By(StrEnum):
    month = "month"
    hour = "hour"
    month_hour = "month-hour"


COLUMNS = {
    By.month: ["month"],
    By.hour: ["hour_ending"],
    By.month_hour: ["month", "hour_ending"],
}


@app.callback()
def main() -> None:
    """Keep `run` a named command when this app is used on its own."""


@app.command("markets")
def markets_cmd() -> None:
    """Show each market's files, clock and hourly averaging rule."""
    from usgrid.spreads import MARKETS

    for m in MARKETS.values():
        console.print(f"[bold]{m.name}[/]  {escape(m.clock)}")
        for side, feed in (("day-ahead", m.day_ahead), ("real-time", m.real_time)):
            console.print(f"  {side}: {feed.key}  {feed.url or ''}", markup=False)
        console.print(f"  average: {m.averaging}", markup=False)
        console.print(f"  hubs: {', '.join(m.hubs)}", markup=False)
        console.print(f"  live: {m.live}", markup=False)


def _money(value: float) -> str:
    return "-" if value != value else f"{value:,.2f}"


def _interval(low: float, high: float, form) -> str:
    return "-" if low != low else f"{form(low)} to {form(high)}"


def _share(value: float) -> str:
    return "-" if value != value else f"{value:.0%}"


def _stats_table(title: str, by: list[str], rows, level: float) -> Table:
    t = Table(title=escape(title), box=None, padding=(0, 1))
    for name in by:
        t.add_column("hour" if name == "hour_ending" else name, no_wrap=True)
    for name in (
        "hours",
        "missing",
        "mean",
        f"{level:.0%} interval",
        "median",
        "5%",
        "25%",
        "75%",
        "95%",
        "RT above",
        f"{level:.0%} interval",
    ):
        t.add_column(name, justify="right", no_wrap=True)
    for r in rows.to_dict("records"):
        t.add_row(
            *(f"HE{r[c]:02d}" if c == "hour_ending" else str(r[c]) for c in by),
            f"{r['used']:,}",
            f"{r['missing']:,}" if r["missing"] else "0",
            _money(r["mean"]),
            _interval(r["mean_low"], r["mean_high"], _money),
            *(_money(r[c]) for c in ("median", "p5", "p25", "p75", "p95")),
            _share(r["above"]),
            _interval(r["above_low"], r["above_high"], _share),
        )
    return t


def _print_gaps(report) -> None:
    from usgrid import spreads

    table = report.table
    missing = int((~table["status"].isin(spreads.USED)).sum())
    console.print(f"[bold]Missing:[/] {missing:,} of {len(table):,} location-hours have no spread.")
    equal = int((table["spread"] == 0).sum())
    if equal:
        console.print(
            f"Hours with equal prices on both sides: {equal:,}. They do not count as above."
        )
    for f in report.failed:
        console.print(f"  {f.day} {f.side} file: {f.error}", markup=False)
    found = spreads.gaps(table)
    if len(found):
        t = Table(box=None, padding=(0, 1))
        for name in ("status", "from", "to"):
            t.add_column(name, no_wrap=True)
        t.add_column("hours", justify="right", no_wrap=True)
        t.add_column("locations", overflow="fold")
        for r in found.itertuples(index=False):
            t.add_row(*(escape(str(v)) for v in r))
        console.print(t)


def _print_day_correlation(part) -> None:
    """Say how much too narrow the interval is, when one day's spread resembles the next one's."""
    from usgrid import spreads

    r = spreads.day_correlation(part["spread"], part["operating_day"])
    if spreads.too_narrow(r) >= 1.1:  # false for NaN too
        console.print(
            f"Daily means correlate {r:.2f} from one day to the next, so the interval of the mean "
            f"is too narrow by a factor of about {spreads.too_narrow(r):.1f}."
        )


@app.command("run")
def run_cmd(
    market: Annotated[str, typer.Argument(help="miso, isone or spp")],
    first: Annotated[datetime, typer.Option(formats=["%Y-%m-%d"], help="First operating day")],
    last: Annotated[
        datetime, typer.Option(formats=["%Y-%m-%d"], help="Last operating day, included")
    ],
    location: Annotated[
        list[str] | None,
        typer.Option(
            help="Hub or node, spelled as the operator does; repeatable. Default: all hubs"
        ),
    ] = None,
    by: Annotated[
        list[By] | None,
        typer.Option(help="Split the statistics; repeatable. Default: month and hour"),
    ] = None,
    draws: Annotated[int, typer.Option(min=100, help="Bootstrap draws")] = 2000,
    level: Annotated[float, typer.Option(min=0.5, max=0.999, help="Interval level")] = 0.95,
    seed: Annotated[int, typer.Option(help="Same seed, same intervals")] = 0,
    root: Annotated[Path, typer.Option(help="Ledger folder")] = DEFAULT_ROOT,
    refresh: Annotated[bool, typer.Option(help="Fetch again, even stored days")] = False,
    out: Annotated[
        Path | None,
        typer.Option(help="Write every hour, missing ones included, to .csv or .parquet"),
    ] = None,
) -> None:
    """Spread distribution for a period, with a confidence interval and every gap.

    Exit code 1 if a day's file could not be read or no hour has both prices.
    """
    from usgrid import spreads

    if out and out.suffix not in (".csv", ".parquet"):
        raise typer.BadParameter("use .csv or .parquet", param_hint="--out")
    try:
        report = spreads.monitor(
            market,
            location,
            first=first.date(),
            last=last.date(),
            ledger=Ledger(root),
            refresh=refresh,
        )
    except (spreads.UsgridError, ValueError) as exc:
        raise typer.BadParameter(str(exc)) from exc

    m, table = report.market, report.table
    console.print(f"[bold]{m.name} {report.first} to {report.last}[/]  {escape(m.clock)}")
    for day, hours in spreads.clock_change_days(table).items():
        console.print(f"Clock change: {day} has {hours} hours.")
    console.print(SIGN)
    console.print(f"Real time: {m.averaging}.", markup=False)
    for side, feed in (("day-ahead", m.day_ahead), ("real-time", m.real_time)):
        times = [f.fetched_at for f in report.files if f.side == side and f.fetched_at]
        if times:
            span = f"{min(times):%Y-%m-%d %H:%M} to {max(times):%Y-%m-%d %H:%M} UTC"
            console.print(
                f"Source, {side}: {feed.key}, {len(times)} daily files read {span}", markup=False
            )
    _print_gaps(report)

    splits = [COLUMNS[b] for b in (by or [By.month, By.hour])]
    options = {"draws": draws, "level": level, "seed": seed}
    for name, part in table.groupby("location", sort=False):
        console.print()
        for i, columns in enumerate([[], *splits]):
            rows = spreads.distribution(part, columns, **options)
            title = f"{name}, {'whole period' if i == 0 else 'by ' + ' and '.join(columns)}"
            console.print(
                _stats_table(title.replace("hour_ending", "hour ending"), columns, rows, level)
            )
            if i == 0:
                _print_day_correlation(part)
    console.print(
        f"\nIntervals: {draws:,} draws of whole operating days, seed {seed}. A dash "
        f"means fewer than {spreads.MIN_DAYS} days. They leave out dependence from one "
        "day to the next."
    )
    if out:
        saved = table.assign(operating_day=table["operating_day"].astype(str))
        if out.suffix == ".csv":
            saved.to_csv(out, index=False)
        else:
            saved.to_parquet(out, index=False)
        console.print(f"Wrote {len(saved):,} rows to {out}", markup=False)
    if report.failed or not table["status"].isin(spreads.USED).any():
        raise typer.Exit(1)
