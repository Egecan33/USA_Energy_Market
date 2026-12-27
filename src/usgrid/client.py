"""One call surface over every backend: `USGrid().call(key, date, end=None, **params)`.

The client looks the key up in the catalog and calls the method behind it: gridstatus for
operator feeds, `usgrid.pudl` for federal filings. It adds three things gridstatus leaves to
the caller:

1. Failures are loud. gridstatus' date-range decorator defaults to `error="ignore"`, which
   drops a failed day from a range without saying so. usgrid passes `error="raise"`.
2. An empty frame is an error. CAISO and ERCOT can answer HTTP 200 with no rows, so an
   empty result looks like a quiet day unless it is rejected.
3. Every fetch can be recorded in the as-of ledger with its fetch time, so later you can
   ask what was known at a given moment.
"""

from __future__ import annotations

import inspect
from importlib import import_module
from typing import Any

from usgrid.catalog import Dataset, get
from usgrid.env import load_keys


class UsgridError(RuntimeError):
    pass


class MissingDependency(UsgridError):
    pass


class EmptyResult(UsgridError):
    """The source answered without rows. Treat as a failure, never as a quiet day."""


class MissingCredentials(UsgridError):
    pass


def _import_library(name: str) -> Any:
    try:
        return import_module(name)
    except ImportError as exc:
        raise MissingDependency(
            f"{name} is not installed. Run: uv sync --extra usgrid"
        ) from exc


class USGrid:
    """Catalog-driven client.

    `factory` builds the backend object for a dataset. Tests pass a fake; the default
    imports the library named in the catalog and instantiates the class with no arguments,
    so a new backend is a class with one method per dataset and nothing to register here.
    gridstatus reads PJM_API_KEY and EIA_API_KEY from the environment itself.
    """

    def __init__(self, factory=None, ledger=None, check_env: bool = True):
        self._factory = factory or self._default_factory
        self._instances: dict[tuple[str, str], Any] = {}
        self.ledger = ledger
        self.check_env = check_env

    @staticmethod
    def _default_factory(dataset: Dataset) -> Any:
        module = _import_library(dataset.backend.library)
        return getattr(module, dataset.backend.cls)()

    def _backend(self, dataset: Dataset) -> Any:
        ident = (dataset.backend.library, dataset.backend.cls)
        if ident not in self._instances:
            self._instances[ident] = self._factory(dataset)
        return self._instances[ident]

    def method(self, key: str):
        dataset = get(key)
        return dataset, getattr(self._backend(dataset), dataset.backend.method)

    def build_kwargs(self, dataset: Dataset, func, date, end, params: dict) -> dict:
        sig = inspect.signature(func)
        names = set(sig.parameters)
        kwargs: dict[str, Any] = dict(dataset.backend.kwargs)
        if "date" in names:
            if date is None:
                raise UsgridError(f"{dataset.key} needs a date (YYYY-MM-DD, or 'latest').")
            kwargs["date"] = date
        elif date is not None:
            raise UsgridError(f"{dataset.key} serves the current snapshot only; omit the date.")
        if end is not None:
            if "end" not in names:
                raise UsgridError(f"{dataset.key} takes one date; it has no end parameter.")
            kwargs["end"] = end
            if hasattr(func, "__wrapped__"):
                kwargs["error"] = "raise"
        for name, value in params.items():
            if name in dataset.backend.kwargs:
                raise UsgridError(
                    f"{dataset.key} fixes {name}={dataset.backend.kwargs[name]!r}. "
                    "Use a key that leaves it open."
                )
            if name not in names:
                raise UsgridError(
                    f"{dataset.key} does not take {name!r}. It takes: "
                    + ", ".join(
                        n for n in sig.parameters
                        if n not in ("self", "verbose") and n not in dataset.backend.kwargs
                    )
                )
            kwargs[name] = value
        if "market" in kwargs and isinstance(kwargs["market"], str):
            markets = getattr(_import_library(dataset.backend.library), "Markets", None)
            if markets is not None:
                kwargs["market"] = markets(kwargs["market"])
        return kwargs

    def call(self, key: str, date=None, end=None, **params):
        if self.check_env:  # before method(): gridstatus' EIA() and PJM() raise without a key
            missing = load_keys(get(key).env)
            if missing:
                raise MissingCredentials(
                    f"{key} needs {', '.join(missing)} in the environment or in .env "
                    "(see docs/usgrid-snapshots.md)."
                )
        dataset, func = self.method(key)
        kwargs = self.build_kwargs(dataset, func, date, end, params)
        frame = func(**kwargs)
        if frame is None or len(frame) == 0:
            raise EmptyResult(f"{key} returned no rows for {kwargs}.")
        if self.ledger is not None:
            self.ledger.record(key, frame, {"date": date, "end": end, **params})
        return frame
