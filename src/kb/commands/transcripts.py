"""`kb transcripts`: fetch publisher and caption transcripts for catalogued episodes."""

from __future__ import annotations

from typing import Annotated

import typer

from kb.config import get_paths
from kb.http import make_client
from kb.models import Show
from kb.registry import load_shows
from kb.transcripts import pipeline
from kb.transcripts.recorrect import recorrect_stored

NAME = "transcripts"
EXIT_INTERRUPTED = 130
app = typer.Typer(no_args_is_help=True, help="Fetch transcripts from publishers and YouTube.")


def _select_shows(shows: list[Show], ids: list[str] | None) -> list[Show]:
    unknown = sorted(set(ids or ()) - {show.id for show in shows})
    if unknown:
        raise typer.BadParameter(f"unknown show: {', '.join(unknown)}", param_hint="--show")
    return [show for show in shows if not ids or show.id in ids]


def _parse_tiers(value: str) -> list[str]:
    names = [name.strip() for name in value.split(",") if name.strip()]
    if not names or set(names) - set(pipeline.TIERS):
        known = ",".join(pipeline.TIERS)
        raise typer.BadParameter(f"choose from {known}, not {value!r}", param_hint="--tiers")
    return list(dict.fromkeys(names))


def _result_line(result: pipeline.Result) -> str:
    if result.source:
        return f"saved {result.episode.id} {result.source} {result.words} words"
    if result.kept:
        return f"kept {result.episode.id}: a transcript arrived first"
    # Reasons can quote what a server sent, which must not break the one-line format.
    return " ".join(f"failed {result.episode.id} {'; '.join(result.failures)}".split())


@app.command()
def fetch(
    show: Annotated[
        list[str] | None, typer.Option(metavar="ID", help="Only this show. Repeatable.")
    ] = None,
    selection: Annotated[
        bool, typer.Option("--selection/--all", help="The selection, or the whole catalog.")
    ] = True,
    tiers: Annotated[str, typer.Option(help="Tiers to try, in order.")] = "rss,web,youtube",
    limit: Annotated[
        int | None, typer.Option(min=1, help="Stop after this many unfinished episodes.")
    ] = None,
    workers: Annotated[int, typer.Option(min=1, help="Episodes to work on at once.")] = 6,
    retry: Annotated[
        bool, typer.Option("--retry", help="Try known failures again, ignoring caches.")
    ] = False,
) -> None:
    """Fetch transcripts, stopping at the first tier that passes. Safe to kill and rerun."""
    paths = get_paths()
    tier_names = _parse_tiers(tiers)
    shows = _select_shows(load_shows(paths), show)
    if selection and not paths.selection.exists():
        typer.echo("no selection; run kb select run first, or pass --all", err=True)
        raise typer.Exit(1)

    episodes, unreadable = pipeline.load_episodes(paths, shows, selection)
    if unreadable:
        typer.echo(f"skipped {unreadable} unreadable catalog lines")
    by_id = {entry.id: entry for entry in shows}
    plan = pipeline.plan_fetch(paths, episodes, by_id, tier_names, retry, limit)

    results: list[pipeline.Result] = []

    def report(result: pipeline.Result) -> None:
        results.append(result)
        typer.echo(_result_line(result))

    interrupted = False
    with make_client() as client:
        try:
            pipeline.run_jobs(client, paths, plan.jobs, workers, report, retry)
        except KeyboardInterrupt:
            interrupted = True

    saved = sum(bool(result.source) for result in results)
    line = (
        f"saved={saved} failed={len(results) - saved} have={plan.have} "
        f"known_failures={plan.known_failures} no_tier={plan.no_tier}"
    )
    if interrupted:
        typer.echo(f"{line} interrupted")
        raise typer.Exit(EXIT_INTERRUPTED)
    typer.echo(line)


@app.command()
def recorrect() -> None:
    """Reapply the spelling rules to stored transcripts. Those with an extraction are skipped."""
    summary = recorrect_stored(get_paths(), report=typer.echo)
    typer.echo(
        f"changed={summary.changed} unchanged={summary.unchanged} "
        f"skipped={summary.skipped} unreadable={summary.unreadable}"
    )
    if summary.changed:
        typer.echo("run kb render run and kb search index to carry the new text into the vault")


@app.command()
def status() -> None:
    """Count transcripts by source and by show, and what remains of the selection."""
    paths = get_paths()
    use_selection = paths.selection.exists()
    episodes, _ = pipeline.load_episodes(paths, load_shows(paths), use_selection)
    state = pipeline.transcript_status(paths, episodes)

    for source, count in sorted(state.by_source.items()):
        typer.echo(f"source {source} {count}")
    for show_id in sorted(state.have_by_show.keys() | state.remaining_by_show.keys()):
        have, remaining = state.have_by_show[show_id], state.remaining_by_show[show_id]
        typer.echo(f"show {show_id} have={have} remaining={remaining}")
    total = sum(state.by_source.values())
    remaining = sum(state.remaining_by_show.values())
    scope = "selection" if use_selection else "catalog"
    typer.echo(f"total={total} remaining={remaining} of={scope}")
