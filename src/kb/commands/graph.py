"""`kb graph`: report the vault's link structure."""

from __future__ import annotations

import json
from typing import Annotated

import typer

from kb.graph import TOP_RANKED, write_report

NAME = "graph"
app = typer.Typer(no_args_is_help=True, help="Analyse the vault's link graph.")


def _capped(items: list) -> str:
    shown = ", ".join(str(item) for item in items[:TOP_RANKED])
    return shown + (", ..." if len(items) > TOP_RANKED else "")


def _counted(items: list) -> str:
    return f"{len(items)} ({_capped(items)})" if items else "0"


@app.command()
def run(
    as_json: Annotated[bool, typer.Option("--json", help="Print the summary as JSON.")] = False,
) -> None:
    """Write data/manifests/graph.json and print nodes, edges, orphans, components and hubs."""
    summary = write_report()
    if as_json:
        typer.echo(json.dumps(summary, indent=2, ensure_ascii=False))
        return
    for path in summary["unreadable"]:
        typer.echo(f"skip {path}")
    typer.echo(f"nodes: {summary['nodes']}")
    typer.echo(f"edges: {summary['edges']}")
    typer.echo(f"orphans: {_counted(summary['orphans'])}")
    typer.echo(f"components: {_counted(summary['components'])}")
    hubs = [f"{hub['title']} ({hub['links']})" for hub in summary["hubs"]]
    typer.echo(f"hubs: {_capped(hubs) or 'none'}")
    bridges = [f"{bridge['title']} ({bridge['cuts_off']})" for bridge in summary["bridges"]]
    typer.echo(f"bridges: {_capped(bridges) or 'none'}")
