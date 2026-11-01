"""`kb registry`: build the registries from their shards."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

import typer

from kb.config import get_paths
from kb.registry_merge import merge_registries

NAME = "registry"
app = typer.Typer(no_args_is_help=True, help="Build the registries from their shards.")


class Part(StrEnum):
    library = "library"
    taxonomy = "taxonomy"


@app.command()
def merge(
    only: Annotated[Part | None, typer.Option("--only", help="Merge one part alone.")] = None,
) -> None:
    """Merge registry/shards into the registries. The same shards give the same bytes."""
    result = merge_registries(get_paths(), only)
    for note in result.notes:
        typer.echo(note)
    for error in result.errors:
        typer.echo(f"error: {error}", err=True)
    for name, count in result.counts.items():
        typer.echo(
            f"{name}: {count.kept} kept of {count.read}, "
            f"{count.read - count.kept} duplicates merged"
        )
    if result.errors:
        raise typer.Exit(1)
