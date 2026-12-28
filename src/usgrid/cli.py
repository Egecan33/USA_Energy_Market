"""`usgrid` command line: discover, fetch, check and calculate.

Mirrors eptr2's CLI verbs where they exist (list, search, describe, call) and adds `tour`,
the learning entry point.
"""

from __future__ import annotations

import json
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from usgrid import catalog, settlement
from usgrid.battery_cli import app as battery_app
from usgrid.learn import PATH
from usgrid.snapshot_cli import app as snapshot_app
from usgrid.spreads_cli import app as spreads_app

app = typer.Typer(help="US power market data, one call key per dataset.", no_args_is_help=True)
app.add_typer(snapshot_app, name="snapshot")
app.add_typer(battery_app, name="battery")
app.add_typer(spreads_app, name="spreads")
console = Console()


def _table(rows: list[catalog.Dataset]) -> Table:
    t = Table(show_lines=False)
    t.add_column("key", no_wrap=True)
    for col in ("category", "resolution", "access", "eptr2", "title"):
        t.add_column(col)
    for d in rows:
        t.add_row(d.key, d.category, d.resolution, d.access, d.eptr2 or "-", d.title)
    return t


@app.command("list")
def list_cmd(
    operator: str | None = typer.Option(None, help=", ".join(catalog.OPERATORS)),
    category: str | None = typer.Option(None, help="price-da, price-rt, load, ..."),
) -> None:
    """List datasets in the catalog."""
    console.print(_table(catalog.list_datasets(operator, category)))


@app.command()
def search(
    keyword: str,
    eptr2: bool = typer.Option(False, help="Treat keyword as an eptr2 key."),
) -> None:
    """Find datasets by words, or by the eptr2 key they stand in for (--eptr2 mcp)."""
    rows = catalog.by_eptr2(keyword) if eptr2 else catalog.search(keyword)
    console.print(_table(rows) if rows else f"No dataset matches {keyword!r}.")


@app.command()
def describe(key: str) -> None:
    """Show one dataset: source feed, timing, access, lessons and pitfalls."""
    console.print_json(json.dumps(catalog.get(key).as_dict()))


def _resolve_date(text: str | None) -> str | None:
    if text in (None, "latest", "today"):
        return text
    if text == "yesterday":
        return (date.today() - timedelta(days=1)).isoformat()
    return text


@app.command()
def call(
    key: str,
    date_: str | None = typer.Option(None, "--date", help="YYYY-MM-DD, today, yesterday, latest"),
    end: str | None = typer.Option(None, help="Exclusive end date for a range"),
    param: Annotated[list[str] | None, typer.Option(help="Backend argument, name=value")] = None,
    out: Annotated[Path | None, typer.Option(help="Write .parquet or .csv")] = None,
    check: bool = typer.Option(False, help="Run the invariant checks on the result"),
    ledger: bool = typer.Option(False, help="Record this fetch in the as-of ledger"),
) -> None:
    """Fetch a dataset through its backend (gridstatus or PUDL)."""
    from usgrid.client import USGrid
    from usgrid.ledger import Ledger

    params = dict(p.split("=", 1) for p in param or [])
    client = USGrid(ledger=Ledger() if ledger else None)
    frame = client.call(key, _resolve_date(date_), _resolve_date(end), **params)
    console.print(f"{key}: {len(frame):,} rows, columns: {', '.join(map(str, frame.columns))}")
    console.print(frame.head(10).to_string())
    if frame.attrs.get("source"):
        console.print("source: " + json.dumps(frame.attrs["source"], default=str), markup=False)
    if check:
        _run_checks(key, frame)
    if out:
        if out.suffix == ".csv":
            frame.to_csv(out, index=False)
        else:
            frame.to_parquet(out, index=False)
        console.print(f"Wrote {out}")


def _minutes(resolution: str) -> int | None:
    return {"hourly": 60, "5-minute": 5, "15-minute": 15}.get(resolution)


def _run_checks(key: str, frame) -> None:
    from usgrid import checks

    d = catalog.get(key)
    results = [checks.duplicates(frame, d.keys) if d.keys else checks.duplicates(frame)]
    if d.category in ("price-da", "price-rt"):
        extra = ("GHG",) if d.operator == "caiso" and "GHG" in frame.columns else ()
        results.append(checks.lmp_components(frame, extra=extra))
    minutes = _minutes(d.resolution)
    has_keys = {"Interval Start", "Location"} <= set(frame.columns)
    if minutes and d.operator in checks.MARKET_TZ and has_keys:
        # Long tables repeat each interval once per series, such as an energy source.
        series = [k for k in d.keys if k not in ("Interval Start", "Location")]
        if series:
            label = frame[["Location", *series]].astype(str).agg(" / ".join, axis=1)
            frame = frame.assign(Location=label)
        results.append(checks.interval_counts(frame, d.operator, minutes))
    for r in results:
        console.print_json(json.dumps(r, default=str))


@app.command()
def tour(step: int | None = typer.Argument(None, help="Show one step in full")) -> None:
    """The learning path: one idea, one dataset, one lesson per step."""
    steps = [s for s in PATH if step is None or s.n == step]
    for s in steps:
        console.rule(f"[bold]{s.n}. {s.idea}")
        console.print(s.why)
        if step is None:
            continue
        console.print("[bold]Read:[/] " + ", ".join(s.read))
        if s.labs:
            console.print("[bold]Labs:[/] " + ", ".join(s.labs))
        console.print("[bold]Run:[/]")
        for cmd in s.run:
            console.print(f"  {cmd}")
        console.print(f"[bold]Look for:[/] {s.look_for}")
        console.print(f"[bold]From EPTR:[/] {s.eptr2_bridge}")
    if step is None:
        console.print("\nRun `usgrid tour <n>` for the reading, commands and what to look for.")


@app.command()
def settle(
    q_da: float = typer.Option(..., help="Day-ahead cleared MWh"),
    p_da: float = typer.Option(..., help="Day-ahead $/MWh"),
    q_rt: float = typer.Option(..., help="Metered MWh"),
    p_rt: float = typer.Option(..., help="Real-time $/MWh"),
) -> None:
    """Two-settlement cash: S = q_da p_da + (q_rt - q_da) p_rt."""
    da = q_da * p_da
    dev = (q_rt - q_da) * p_rt
    total = settlement.two_settlement(q_da, p_da, q_rt, p_rt)
    console.print(f"DA leg  {q_da:g} MWh x ${p_da:g} = ${da:,.2f}")
    console.print(f"RT leg  ({q_rt:g} - {q_da:g}) MWh x ${p_rt:g} = ${dev:,.2f}")
    console.print(f"Total   ${total:,.2f}")


@app.command()
def capacity(
    price: float = typer.Option(..., help="Capacity price, $/MW-day"),
    fpr: float = typer.Option(..., help="Forecast Pool Requirement"),
    load_factor: float = typer.Option(..., help="Average over peak load, 0-1"),
) -> None:
    """Capacity cost per MWh for one MW of peak load (PJM Manual 18 section 7.5)."""
    annual = price * 365 * fpr
    per_mwh = settlement.capacity_cost_per_mwh(price, fpr, load_factor)
    console.print(f"Per peak MW per year: ${annual:,.0f}")
    console.print(f"Energy per year at {load_factor:.0%}: {8760 * load_factor:,.0f} MWh")
    console.print(f"Capacity cost: ${per_mwh:,.2f}/MWh")


@app.command("ledger")
def ledger_cmd(key: str | None = typer.Argument(None)) -> None:
    """List recorded fetches in the as-of ledger."""
    from usgrid.ledger import Ledger

    entries = Ledger().entries(key)
    if not entries:
        console.print("Ledger is empty. Fetch with `usgrid call <key> --ledger`.")
        return
    t = Table()
    for col in ("key", "params", "fetched_at", "rows"):
        t.add_column(col)
    for e in entries:
        t.add_row(e["key"], json.dumps(e["params"]), e["fetched_at"], str(e["rows"]))
    console.print(t)
    console.print(f"Now: {datetime.now(UTC).isoformat()}")
