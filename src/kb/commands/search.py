"""`kb search`: build and query the full-text index."""

from __future__ import annotations

import json
from dataclasses import asdict
from typing import Annotated

import typer

from kb.search import Hit, IndexMissing, build_index, count_unfiled, search

NAME = "search"
app = typer.Typer(no_args_is_help=True, help="Search the vault.")


@app.command()
def index() -> None:
    """Rebuild data/cache/search.db from the vault."""
    report = build_index()
    for path in report.skipped:
        typer.echo(f"skip {path}")
    typer.echo(f"index: {report.notes} notes, {report.rows} rows, {len(report.skipped)} skipped")


def _line(hit: Hit) -> str:
    columns = [f"{hit.score:.2f}", hit.type, hit.title]
    if hit.block:
        columns.append(f"^{hit.block}")
    return "  ".join([*columns, hit.snippet])


@app.command()
def query(
    text: Annotated[str, typer.Argument(help="Words to find. Every term must match.")],
    type_: Annotated[str | None, typer.Option("--type", help="Only this note type.")] = None,
    pillar: Annotated[str | None, typer.Option("--pillar", help="Only this pillar ID.")] = None,
    limit: Annotated[int, typer.Option("--limit", min=1, help="Most results to show.")] = 10,
    as_json: Annotated[bool, typer.Option("--json", help="Print results as JSON.")] = False,
) -> None:
    """Search the index, best match first."""
    try:
        hits = search(text, type_=type_, pillar=pillar, limit=limit)
        unfiled = count_unfiled(text, type_=type_) if pillar else 0
    except IndexMissing:
        typer.echo("no search index: run kb search index first", err=True)
        raise typer.Exit(1) from None
    if as_json:
        rows = [asdict(hit) | {"link": hit.link} for hit in hits]
        typer.echo(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        for hit in hits:
            typer.echo(_line(hit))
        if not hits:
            typer.echo("no results")
    if unfiled:
        typer.echo(f"note: {unfiled} matches have no pillars, so --pillar left them out", err=True)
