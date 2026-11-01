"""`kb render`: generate vault notes from the catalog, transcripts and mined JSON."""

from __future__ import annotations

from typing import Annotated

import typer

from kb.config import get_paths
from kb.render import KINDS, PODCAST_KINDS, UnknownShow, render_vault

NAME = "render"
app = typer.Typer(no_args_is_help=True, help="Generate vault notes.")


def _kinds(only: str | None, show: list[str] | None) -> tuple[str, ...]:
    if only is None:
        return PODCAST_KINDS if show else KINDS
    kinds = tuple(part.strip() for part in only.split(",") if part.strip())
    unknown = sorted(set(kinds) - set(KINDS))
    if unknown or not kinds:
        raise typer.BadParameter(
            f"unknown: {', '.join(unknown) or only!r}; choose from {','.join(KINDS)}",
            param_hint="--only",
        )
    return kinds


@app.command()
def run(
    only: Annotated[
        str | None,
        typer.Option("--only", metavar="KINDS", help=f"Comma list from: {','.join(KINDS)}."),
    ] = None,
    show: Annotated[
        list[str] | None,
        typer.Option("--show", metavar="ID", help="Limit podcast notes to a show. Repeatable."),
    ] = None,
) -> None:
    """Render notes, rewriting only those that changed. Safe to rerun."""
    try:
        result = render_vault(get_paths(), _kinds(only, show), show)
    except UnknownShow as error:
        raise typer.BadParameter(f"unknown show: {error}", param_hint="--show") from error
    for error in result.errors:
        typer.echo(f"error: {error}", err=True)
    typer.echo(
        f"render: {result.written} written, {result.unchanged} unchanged, "
        f"{len(result.errors)} errors"
    )
    if result.errors:
        raise typer.Exit(1)
