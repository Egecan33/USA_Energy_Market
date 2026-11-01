"""`kb evidence`: gather mined evidence for synthesis agents."""

from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime
from enum import StrEnum
from typing import Annotated

import typer

from kb.evidence import DEFAULT_LIMIT, EvidenceItem, query_evidence

NAME = "evidence"
app = typer.Typer(no_args_is_help=True, help="Search mined evidence across all sources.")


class ItemKind(StrEnum):
    claim = "claim"
    number = "number"
    prediction = "prediction"
    model = "model"
    finding = "finding"


@app.callback()
def main() -> None:
    """Search mined evidence across all sources."""


def _line(item: EvidenceItem) -> str:
    speaker = f"{item.speaker}: " if item.speaker else ""
    quote = f' "{item.quote}"' if item.quote else ""
    line = (
        f"{item.date or 'undated'} {item.kind} {item.citation or '(no citation)'} "
        f"{item.source_title} | {speaker}{item.text}{quote}"
    )
    return " ".join(line.split())


@app.command()
def query(
    term: Annotated[str, typer.Argument(help="Word, phrase, concept or alias to look for.")],
    kind: Annotated[ItemKind | None, typer.Option(help="Only this kind of item.")] = None,
    pillar: Annotated[str | None, typer.Option(help="Only sources in this pillar.")] = None,
    since: Annotated[
        datetime | None, typer.Option(formats=["%Y-%m-%d"], help="Only sources from this date on.")
    ] = None,
    limit: Annotated[int, typer.Option(min=1, help="Show at most this many.")] = DEFAULT_LIMIT,
    as_json: Annotated[bool, typer.Option("--json", help="Print JSON.")] = False,
) -> None:
    """Find mined items about a term, newest first, with citations ready to paste."""
    try:
        items, total = query_evidence(
            term,
            kind=kind.value if kind else None,
            pillar=pillar,
            since=since.date() if since else None,
            limit=limit,
        )
    except ValueError as error:
        raise typer.BadParameter(str(error)) from error

    if as_json:
        records = [asdict(item) for item in items]
        typer.echo(json.dumps({"total": total, "items": records}, ensure_ascii=False))
        return
    for item in items:
        typer.echo(_line(item))
    typer.echo(f"{len(items)} of {total} items")
