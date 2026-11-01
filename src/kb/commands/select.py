"""`kb select`: rank the catalog and write data/catalog/selection.jsonl."""

from __future__ import annotations

from datetime import date, datetime
from typing import Annotated

import typer

from kb.config import get_paths
from kb.io import read_jsonl, write_jsonl
from kb.registry import load_shows
from kb.selection import (
    SelectionRow,
    build_selection,
    estimated_seconds,
    load_catalog,
    load_terms,
    selection_rows,
)
from kb.textutil import MAX_TITLE_LENGTH, printable_line

NAME = "select"
app = typer.Typer(no_args_is_help=True, help="Choose the episodes worth transcribing and mining.")


def _fail(message: str) -> typer.Exit:
    typer.echo(message, err=True)
    return typer.Exit(1)


def _hours(rows: list[SelectionRow]) -> float:
    return sum(estimated_seconds(row.duration_sec) for row in rows) / 3600


def _short_line(title: str) -> str:
    line = printable_line(title)
    if len(line) <= MAX_TITLE_LENGTH:
        return line
    return f"{line[: MAX_TITLE_LENGTH - 3].rstrip()}..."


@app.command("run")
def run_selection(
    budget_hours: Annotated[float, typer.Option(min=0, help="Hours of audio to select.")] = 600.0,
    max_per_show: Annotated[
        int | None, typer.Option(min=1, help="Most episodes to take from one show.")
    ] = None,
    since: Annotated[
        datetime | None, typer.Option(formats=["%Y-%m-%d"], help="Earliest episode date.")
    ] = None,
    show: Annotated[
        list[str] | None, typer.Option(metavar="ID", help="Only this show. Repeatable.")
    ] = None,
) -> None:
    """Rank the catalog and write the selection, replacing the previous one."""
    paths = get_paths()
    shows = load_shows(paths)
    if show:
        unknown = sorted(set(show) - {entry.id for entry in shows})
        if unknown:
            raise _fail(f"unknown show: {', '.join(unknown)}")
        shows = [entry for entry in shows if entry.id in show]

    terms = load_terms(paths)
    if not terms.terms:
        raise _fail("no terms in registry/relevance.yaml")
    episodes, unreadable = load_catalog(shows, paths)
    if not episodes:
        raise _fail("no catalogued episodes; run kb feeds sync first")

    rows = selection_rows(
        build_selection(
            episodes,
            shows,
            terms,
            budget_hours,
            max_per_show,
            since.date() if since else None,
            date.today(),
        )
    )
    write_jsonl(paths.selection, rows)

    if unreadable:
        typer.echo(f"skipped {unreadable} unreadable catalog lines")
    show_count = len({row.show_id for row in rows})
    typer.echo(
        f"selected {len(rows)} of {len(episodes)} episodes: "
        f"{_hours(rows):.1f} of {budget_hours:g} hours, {show_count} shows"
    )


@app.command("show")
def show_selection(
    limit: Annotated[int, typer.Option(min=1, help="Rows to print.")] = 30,
) -> None:
    """Print the current selection, top first."""
    rows = read_jsonl(get_paths().selection, SelectionRow)
    if not rows:
        raise _fail("no selection; run kb select run first")
    for row in rows[:limit]:
        title = _short_line(row.title)
        typer.echo(f"{row.rank:4d} {row.score:6.2f} {row.date} {row.show_id}  {title}")
    typer.echo(f"{min(limit, len(rows))} of {len(rows)} selected, {_hours(rows):.1f} hours")
