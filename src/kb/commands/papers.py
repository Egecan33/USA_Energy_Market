"""`kb papers`: resolve, fetch and extract papers and reports."""

from __future__ import annotations

import typer

from kb import papers
from kb.http import make_client

NAME = "papers"

app = typer.Typer(no_args_is_help=True, help="Resolve, fetch and extract papers and reports.")


def _paused_note(hosts: dict[str, float]) -> str:
    return "".join(f", paused {host} for {wait:.0f}s" for host, wait in sorted(hosts.items()))


@app.command()
def resolve(
    force: bool = typer.Option(False, "--force", help="Look up resolved papers again."),
    source_id: str | None = typer.Option(None, "--id", help="Resolve only this exact document ID."),
) -> None:
    """Enrich registry entries through OpenAlex and write the catalog."""
    with make_client() as client:
        try:
            done = papers.resolve_all(client, force=force, log=typer.echo, source_id=source_id)
        except ValueError as error:
            typer.echo(f"resolve: {error}", err=True)
            raise typer.Exit(1) from error
    typer.echo(
        f"resolve: {done.resolved} resolved, {done.unresolved} unresolved, "
        f"{done.skipped} skipped, {done.failed} failed, {done.deferred} deferred, "
        f"{done.reports} reports{_paused_note(done.paused)}"
    )


@app.command()
def fetch(
    limit: int | None = typer.Option(None, "--limit", min=0, help="Download at most N PDFs."),
    workers: int = typer.Option(4, "--workers", min=1, help="Parallel downloads."),
) -> None:
    """Download open-access PDFs into the cache."""
    with make_client() as client:
        try:
            done = papers.fetch_all(client, limit=limit, workers=workers, log=typer.echo)
        except papers.FetchBusy as error:
            typer.echo(f"fetch: {error}", err=True)
            raise typer.Exit(1) from error
    typer.echo(
        f"fetch: {done.fetched} fetched, {done.failed} failed, {done.deferred} deferred, "
        f"{done.skipped} skipped{_paused_note(done.paused)}"
    )


@app.command()
def extract(
    limit: int | None = typer.Option(None, "--limit", min=0, help="Convert at most N PDFs."),
    ocr: bool = typer.Option(
        False, "--ocr", help="Also read PDFs flagged for OCR with pdftoppm and tesseract."
    ),
) -> None:
    """Convert downloaded PDFs to text with page markers."""
    done = papers.extract_all(limit=limit, log=typer.echo, ocr=ocr)
    typer.echo(
        f"extract: {done.extracted} extracted, {done.needs_ocr} needs ocr, "
        f"{done.failed} failed, {done.skipped} skipped"
    )


@app.command()
def status() -> None:
    """Count docs by state. The states overlap, because a doc passes through several."""
    counts = papers.status_counts()
    typer.echo("status: " + ", ".join(f"{count} {state}" for state, count in counts.items()))
