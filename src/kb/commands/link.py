"""`kb link`: autolink taxonomy terms across the vault."""

from __future__ import annotations

from typing import Annotated

import typer

from kb.autolink import build_alias_index, link_note, notes_to_link
from kb.config import get_paths
from kb.registry import load_taxonomy

NAME = "link"
app = typer.Typer(no_args_is_help=True, help="Link taxonomy terms across the vault.")


@app.command()
def run(
    dry_run: Annotated[bool, typer.Option("--dry-run", help="Report without writing.")] = False,
    path: Annotated[
        list[str] | None,
        typer.Option("--path", metavar="GLOB", help="Vault-relative glob. Repeatable."),
    ] = None,
) -> None:
    """Link the first mention of each term per H2 section. Safe to rerun."""
    paths = get_paths()
    index = build_alias_index(load_taxonomy(paths))
    try:
        notes = notes_to_link(paths, path)
    except (NotImplementedError, ValueError) as error:
        raise typer.BadParameter(str(error), param_hint="--path") from error

    changed = links = errors = 0
    for note in notes:
        relative = note.relative_to(paths.vault).as_posix()
        try:
            added = link_note(note, index, dry_run)
        except (OSError, ValueError) as error:
            errors += 1
            typer.echo(f"error: {relative}: {' '.join(str(error).split())}", err=True)
            continue
        if added:
            changed += 1
            links += added
            if dry_run:
                typer.echo(f"{relative}: {added}")

    typer.echo(f"link: {changed} notes changed, {links} links added, {errors} errors")
    if errors:
        raise typer.Exit(1)
