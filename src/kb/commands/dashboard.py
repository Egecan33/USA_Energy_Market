"""`kb dashboard`: build the teaching dashboard."""

from __future__ import annotations

import subprocess
from typing import Annotated

import typer

from kb.config import get_paths
from kb.dashboard import MAX_PAGE_BYTES, build_dashboard

NAME = "dashboard"
app = typer.Typer(no_args_is_help=True, help="Build the teaching dashboard.")

_KIB = 1024


def _size(size: int) -> str:
    if size < _KIB * _KIB:
        return f"{size / _KIB:.1f} KB"
    return f"{size / (_KIB * _KIB):.2f} MB"


@app.command()
def build(
    open_page: Annotated[bool, typer.Option("--open", help="Open the page when built.")] = False,
) -> None:
    """Regenerate dashboard/dist/index.html from the repo."""
    report = build_dashboard(get_paths(), max_bytes=MAX_PAGE_BYTES)
    for warning in report.warnings:
        typer.echo(f"warning: {warning}", err=True)
    typer.echo(f"{report.output} {_size(report.total)}")
    for section, size in report.sections.items():
        typer.echo(f"  {section:<10} {_size(size)}")
    if report.over_budget:
        raise typer.Exit(code=1)
    if open_page:
        subprocess.run(["open", str(report.output)], check=False)
