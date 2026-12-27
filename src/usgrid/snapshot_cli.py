"""`usgrid snapshot`: store dated vintages, list the plan, compare prelim with final."""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.markup import escape
from rich.table import Table

from usgrid import snapshot
from usgrid.ledger import DEFAULT_ROOT, Ledger

app = typer.Typer(help="Keep dated copies of data that publishers overwrite or delete.",
                  no_args_is_help=True)
console = Console()

Root = Annotated[Path, typer.Option(help="Ledger folder")]


def _cell(text: str) -> str:
    """Drop characters the output cannot show, so a log file on Windows never ends the run."""
    encoding = console.encoding or "utf-8"
    return escape(text.encode(encoding, "replace").decode(encoding))


@app.command("run")
def run_cmd(
    only: Annotated[list[str] | None, typer.Option(help="Just this key; repeatable")] = None,
    root: Root = DEFAULT_ROOT,
    timeout: Annotated[float, typer.Option(help="Seconds per fetch")] = snapshot.TIMEOUT_SECONDS,
) -> None:
    """Fetch every planned feed and store what changed. Exit code 1 if any feed failed."""
    ledger = Ledger(root)
    try:
        rows = snapshot.run(ledger, only=only, timeout=timeout)
    except KeyError as exc:
        raise typer.BadParameter(str(exc.args[0]), param_hint="--only") from exc
    t = Table(title=f"usgrid snapshot {ledger.clock():%Y-%m-%d %H:%M} UTC")
    t.add_column("key", no_wrap=True)
    t.add_column("market day", no_wrap=True)
    t.add_column("status", no_wrap=True)
    t.add_column("rows", justify="right", no_wrap=True)
    t.add_column("detail", overflow="fold")
    for r in rows:
        count = "" if r.rows is None else f"{r.rows:,}"
        t.add_row(r.key, str(r.day or "-"), r.status, count, _cell(r.detail))
    console.print(t)
    tally = Counter(r.status for r in rows)
    console.print(", ".join(f"{tally[s]} {s}" for s in ("ok", "failed", "skipped")))
    if tally["failed"]:
        raise typer.Exit(1)


@app.command("list")
def list_cmd() -> None:
    """Show which datasets are stored and why each one needs it."""
    for feed in snapshot.PLAN:
        console.print(f"[bold]{feed.key}[/]")
        console.print(f"  {_cell(feed.why)}")


@app.command("compare")
def compare_cmd(
    day: Annotated[datetime | None, typer.Option("--date", formats=["%Y-%m-%d"],
                                                 help="One market day; default all pairs")] = None,
    root: Root = DEFAULT_ROOT,
) -> None:
    """MISO preliminary against final real-time prices, for each day with both stored."""
    ledger = Ledger(root)
    paired = snapshot.paired_days(ledger)
    days = paired if day is None else [d for d in paired if d == day.date()]
    if not days:
        console.print("No stored day has both versions yet. The final follows the preliminary "
                      "by up to five business days.")
        raise typer.Exit(1)
    t = Table(title="MISO real-time hourly LMP, final minus preliminary")
    cols = ("market day", "prices", "changed", "share", "mean $", "max $", "largest at", "unpaired")
    for col in cols:
        t.add_column(col, justify="left" if col in ("market day", "largest at") else "right")
    for d in days:
        r = snapshot.compare_day(ledger, d)
        top = r["largest"]
        where = f"{top['location']} {top['interval_start'][11:16]}" if top else "-"
        t.add_row(r["day"], f"{r['matched']:,}", f"{r['changed']:,}", f"{r['changed_share']:.1%}",
                  f"{r['mean_abs_change']:.2f}", f"{r['max_abs_change']:.2f}", _cell(where),
                  f"{r['only_prelim'] + r['only_final']:,}")
    console.print(t)
    console.print("Mean and max are absolute $/MWh over the changed prices. Unpaired prices are "
                  "in one version only, for example an hour the preliminary file lacks.")
