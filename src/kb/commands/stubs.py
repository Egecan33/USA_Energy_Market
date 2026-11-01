"""`kb stubs`: create seed notes for names with no note yet."""

from __future__ import annotations

from typing import Annotated

import typer

from kb.config import get_paths
from kb.stubs import create_stubs

NAME = "stubs"
app = typer.Typer(no_args_is_help=True, help="Create seed notes for names with no note yet.")


@app.command()
def run(
    from_mined: Annotated[
        bool, typer.Option("--from-mined", help="Also seed mined guests.")
    ] = False,
) -> None:
    """Seed taxonomy concepts, entities and show hosts. Never overwrites a note. Safe to rerun."""
    result = create_stubs(get_paths(), from_mined)
    for error in result.errors:
        typer.echo(f"error: {error}", err=True)
    typer.echo(
        f"stubs: {result.created} created, {result.existing} existing, "
        f"{len(result.errors)} errors"
    )
    if result.errors:
        raise typer.Exit(1)
