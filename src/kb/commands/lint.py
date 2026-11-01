"""`kb lint`: the vault's quality gate."""

from __future__ import annotations

import json
from dataclasses import asdict
from typing import Annotated

import typer

from kb.lint import run_lint

NAME = "lint"
app = typer.Typer(no_args_is_help=True, help="Check vault health.")


@app.command()
def run(
    as_json: Annotated[bool, typer.Option("--json", help="Print the report as JSON.")] = False,
    stale: Annotated[bool, typer.Option("--stale", help="Warn on an old as_of.")] = False,
    path: Annotated[
        list[str] | None,
        typer.Option(
            "--path",
            help="Limit the report to a note or folder: a path, title, wikilink or glob.",
        ),
    ] = None,
) -> None:
    """Lint the vault. Exits 1 on errors. Warnings do not fail."""
    result = run_lint(stale=stale, globs=path or ())
    if as_json:
        report = {
            "notes": result.notes,
            "errors": [asdict(issue) for issue in result.errors],
            "warnings": [asdict(issue) for issue in result.warnings],
        }
        typer.echo(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for issue in result.issues:
            typer.echo(f"{issue.level} {issue.rule} {issue.path}: {issue.message}")
        typer.echo(
            f"lint: {result.notes} notes, {len(result.errors)} errors, "
            f"{len(result.warnings)} warnings"
        )
    if result.errors:
        raise typer.Exit(1)
