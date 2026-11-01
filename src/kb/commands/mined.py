"""`kb mined`: check extractions and serve what mining agents read."""

from __future__ import annotations

import json
from collections import Counter
from enum import StrEnum
from typing import Annotated

import typer

from kb import mined
from kb.config import get_paths
from kb.textutil import parse_ts, printable_line

NAME = "mined"
app = typer.Typer(no_args_is_help=True, help="Validate mined extractions and serve mining agents.")


class SourceKind(StrEnum):
    episode = mined.EPISODE
    doc = mined.DOCUMENT


def _seconds(value: str | None, option: str) -> float | None:
    if value is None:
        return None
    try:
        return parse_ts(value)
    except ValueError as error:
        raise typer.BadParameter(f"{option} expects HH:MM:SS") from error


def _fail(message: str) -> typer.Exit:
    typer.echo(message, err=True)
    return typer.Exit(code=1)


@app.command()
def validate(
    ids: Annotated[list[str] | None, typer.Argument(help="Extraction IDs to check.")] = None,
    check_all: Annotated[bool, typer.Option("--all", help="Check every extraction.")] = False,
    as_json: Annotated[bool, typer.Option("--json", help="Print a JSON report.")] = False,
) -> None:
    """Check extractions against their schema and sources. Exits 1 if anything fails."""
    if not ids and not check_all:
        raise typer.BadParameter("give at least one ID, or --all")
    paths = get_paths()
    results = mined.validate_all(paths) if check_all else mined.validate_ids(ids, paths)
    failed = {source_id: errors for source_id, errors in results.items() if errors}

    if as_json:
        report = {"checked": len(results), "failed": len(failed), "errors": failed}
        typer.echo(json.dumps(report, ensure_ascii=False))
    else:
        for source_id, errors in failed.items():
            for error in errors:
                typer.echo(f"{source_id}: {error}")
        total = sum(len(errors) for errors in failed.values())
        typer.echo(f"checked {len(results)}, failed {len(failed)}, errors {total}")
    if failed:
        raise typer.Exit(code=1)


@app.command()
def todo(
    kind: Annotated[SourceKind | None, typer.Option(help="Only this kind of source.")] = None,
    limit: Annotated[int | None, typer.Option(min=1, help="Show at most this many.")] = None,
    as_json: Annotated[bool, typer.Option("--json", help="Print JSON.")] = False,
) -> None:
    """List sources with a transcript or text and no extraction, best first."""
    pending = mined.pending_sources(get_paths(), kind.value if kind else None)
    shown = pending[:limit]
    if as_json:
        records = [{"kind": kind_name, "id": source_id} for kind_name, source_id in shown]
        typer.echo(json.dumps({"total": len(pending), "items": records}, ensure_ascii=False))
        return
    for kind_name, source_id in shown:
        typer.echo(f"{kind_name} {source_id}")
    typer.echo(f"{len(shown)} of {len(pending)} to mine")


@app.command()
def packet(source_id: Annotated[str, typer.Argument(metavar="ID")]) -> None:
    """Print the paths and metadata an agent needs to mine one source."""
    try:
        fields = mined.packet(source_id, get_paths())
    except LookupError as error:
        raise _fail(str(error.args[0])) from error
    for key, value in fields.items():
        typer.echo(f"{key}: {value}")


@app.command()
def transcript(
    source_id: Annotated[str, typer.Argument(metavar="ID")],
    start: Annotated[str | None, typer.Option(help="Start at this HH:MM:SS.")] = None,
    end: Annotated[str | None, typer.Option(help="Stop at this HH:MM:SS.")] = None,
) -> None:
    """Print a transcript, one paragraph per line. Block t001234 is `at` 00:12:34."""
    start_sec, end_sec = _seconds(start, "--start"), _seconds(end, "--end")
    try:
        view = mined.load_episode_view(source_id, mined.Library(get_paths()))
    except LookupError as error:
        raise _fail(str(error.args[0])) from error
    if not view.timed and (start or end):
        raise _fail(f"{source_id} has no timing: --start and --end need a timed transcript")

    shown = view.paragraphs_between(start_sec, end_sec) if view.timed else view.paragraphs
    for paragraph in shown:
        speaker = f"{paragraph.speaker}: " if paragraph.speaker else ""
        typer.echo(printable_line(f"[{paragraph.block}] {speaker}{paragraph.text}"))
    typer.echo(f"{len(shown)} of {len(view.paragraphs)} paragraphs")


@app.command()
def proposals() -> None:
    """List concepts agents proposed for the taxonomy, most often proposed first."""
    found = mined.aggregate_proposals(get_paths())
    for proposal in found:
        aliases = f" [{', '.join(proposal.aliases)}]" if proposal.aliases else ""
        line = f"{proposal.count} {proposal.name}{aliases}: {proposal.definition}"
        typer.echo(printable_line(line))
    typer.echo(f"{len(found)} proposals")


def _by_kind(counts: Counter[str]) -> str:
    detail = ", ".join(f"{kind} {count}" for kind, count in sorted(counts.items()))
    return f"{counts.total()} ({detail})" if detail else "0"


@app.command()
def stats() -> None:
    """Print counts of extractions, claims and predictions, and the quote pass rate."""
    result = mined.mining_stats(get_paths())
    extractions = f"{result.episodes} episodes, {result.documents} documents"
    if result.invalid:
        extractions += f", {result.invalid} invalid"
    rate = f"{100 * result.quotes_passed / result.quotes:.1f}%" if result.quotes else "n/a"
    typer.echo(f"extractions: {extractions}")
    typer.echo(f"claims: {_by_kind(result.claims)}")
    typer.echo(f"findings: {_by_kind(result.findings)}")
    typer.echo(f"predictions: {result.predictions}")
    typer.echo(f"quotes: {result.quotes_passed} of {result.quotes} pass ({rate})")
