"""`kb readme`: rebuild the live parts of README.md."""

from __future__ import annotations

import typer

from kb.readme import build_readme

NAME = "readme"
app = typer.Typer(no_args_is_help=True, help="Rebuild the live parts of the README.")


@app.command()
def build() -> None:
    """Redraw the hero and status board, and refresh the numbers in README.md."""
    report = build_readme()
    typer.echo(f"readme: {report.readme}, {report.assets} images")
    if report.readme in ("missing", "no markers"):
        raise typer.Exit(1)
