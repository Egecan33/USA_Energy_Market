"""`kb feeds`: find podcast feeds and sync them into the episode catalog."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Annotated

import typer

from kb.config import get_paths
from kb.feeds import (
    FETCH_ERRORS,
    SyncResult,
    describe_error,
    is_rate_limited,
    search_directory,
    sync_show,
)
from kb.http import make_client
from kb.models import Show, ShowTier
from kb.registry import load_shows

NAME = "feeds"
app = typer.Typer(no_args_is_help=True, help="Find podcast feeds and sync them into the catalog.")

RATE_LIMITED = "Apple answered 403, which is usually its rate limit. Retry in a few minutes."


def _cell(value: object) -> str:
    """Render one search field. Directory text is untrusted, so it must not break the line."""
    return " ".join(str(value).split()) if value not in (None, "") else "-"


@app.command()
def search(term: str) -> None:
    """Search the Apple Podcasts directory for shows and their feed URLs."""
    with make_client() as client:
        try:
            shows = search_directory(client, term)
        except FETCH_ERRORS as error:
            reason = RATE_LIMITED if is_rate_limited(error) else describe_error(error)
            typer.echo(f"search failed: {reason}", err=True)
            raise typer.Exit(1) from error

    typer.echo("name\tpublisher\tapple_id\tfeed_url\tepisodes")
    for show in shows:
        fields = (show.name, show.publisher, show.apple_id, show.feed_url, show.episode_count)
        typer.echo("\t".join(_cell(field) for field in fields))
    typer.echo(f"{len(shows)} results")


def _select(shows: list[Show], ids: list[str] | None, tier: ShowTier | None) -> list[Show]:
    unknown = sorted(set(ids or ()) - {show.id for show in shows})
    if unknown:
        raise typer.BadParameter(f"unknown show: {', '.join(unknown)}", param_hint="--show")
    return [
        show
        for show in shows
        if (not ids or show.id in ids) and (tier is None or show.tier == tier)
    ]


def _row(width: int, show: str, status: str, new: object, total: object, errors: object) -> str:
    return f"{show:<{width}}  {status:<9}  {new:>5}  {total:>7}  {errors}".rstrip()


def _message(result: SyncResult) -> str:
    if result.status == "skipped":
        return "no rss feed"
    if result.error:
        return result.error
    return f"skipped items: {result.skipped}" if result.skipped else ""


@app.command()
def sync(
    show_ids: Annotated[
        list[str] | None, typer.Option("--show", metavar="ID", help="Only this show. Repeatable.")
    ] = None,
    tier: Annotated[ShowTier | None, typer.Option(help="Only shows in this tier.")] = None,
    workers: Annotated[int, typer.Option(min=1, help="Feeds to fetch at once.")] = 8,
    force: Annotated[bool, typer.Option("--force", help="Fetch unchanged feeds too.")] = False,
) -> None:
    """Merge show feeds into the catalog. Unchanged feeds are skipped, so a rerun resumes."""
    paths = get_paths()
    shows = _select(load_shows(paths), show_ids, tier)
    if not shows:
        typer.echo("no shows selected")
        return

    width = max(len("show"), *(len(show.id) for show in shows))
    typer.echo(_row(width, "show", "status", "new", "total", "errors"))
    results: list[SyncResult] = []
    with make_client() as client, ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(sync_show, client, show, paths, force) for show in shows]
        try:
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                cells = result.show_id, result.status, result.new, result.total, _message(result)
                typer.echo(_row(width, *cells))
        finally:
            # Otherwise an interrupted run works through the rest of the queue before exiting.
            pool.shutdown(cancel_futures=True)

    new = sum(result.new for result in results)
    total = sum(result.total for result in results)
    failed = sum(result.status == "failed" for result in results)
    typer.echo(_row(width, "all", f"{len(results)} shows", new, total, failed))

    # Skipped shows do not count: a registry always holds some, and they would hide an outage.
    attempted = sum(result.status != "skipped" for result in results)
    if attempted and failed == attempted:
        raise typer.Exit(1)
