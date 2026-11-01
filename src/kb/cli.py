"""The `kb` command line. Each module in kb.commands contributes one sub-command group."""

from __future__ import annotations

import importlib
import pkgutil

import typer

import kb.commands

app = typer.Typer(no_args_is_help=True, help="US energy market knowledge base tools.")


@app.callback()
def main() -> None:
    """US energy market knowledge base tools."""


def _register_commands() -> None:
    """Mount every kb.commands module that exposes `app` and `NAME`."""
    for module_info in pkgutil.iter_modules(kb.commands.__path__):
        module = importlib.import_module(f"kb.commands.{module_info.name}")
        sub_app = getattr(module, "app", None)
        name = getattr(module, "NAME", None)
        if sub_app is not None and name is not None:
            app.add_typer(sub_app, name=name)


_register_commands()


if __name__ == "__main__":
    app()
