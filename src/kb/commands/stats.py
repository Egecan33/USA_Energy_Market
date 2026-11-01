"""`kb stats`: refresh generated vault pages and keep the log."""

from __future__ import annotations

from typing import Annotated

import typer

from kb.config import get_paths
from kb.stats import append_log, refresh

NAME = "stats"
app = typer.Typer(no_args_is_help=True, help="Refresh generated pages and keep the log.")

_SKIPPED_HOME = ("missing", "no markers", "unreadable")


@app.command()
def run() -> None:
    """Refresh the stats in Home.md and the catalog in 90 System/Index.md."""
    report = refresh()
    for path in report.skipped:
        typer.echo(f"skip {path}")
    skipped = ", skipped" if report.home in _SKIPPED_HOME else ""
    typer.echo(f"home: {report.home}{skipped}")
    typer.echo(f"index: {report.notes} notes")


@app.command()
def log(message: Annotated[str, typer.Argument(help="What happened.")]) -> None:
    """Append a dated line to 90 System/Log.md."""
    append_log(get_paths(), message)
