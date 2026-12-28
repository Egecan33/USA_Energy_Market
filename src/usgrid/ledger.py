"""As-of ledger: keep every fetch with the time it was fetched.

US prices and forecasts change after first publication (prelim to final, price corrections,
new forecast vintages), and several sources delete the earlier version. A vintage that was
not saved on the day cannot be recovered later, so the ledger starts with the first fetch.

Layout under `root` (default `data/cache/usgrid/`, git-ignored):

    manifest.jsonl                       one line per fetch
    <key>/<fetched_at>.parquet           the frame as fetched

The manifest line holds key, request parameters, fetch time (UTC), row count, SHA-256 of the
file and the library versions. `as_of(key, at, **params)` returns the latest frame fetched at
or before `at` for the same parameters. Fetch time is an upper bound on publication time (the
data existed by then), not the publication time itself; keep the source's own publish-time
column when it has one.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
from datetime import UTC, datetime
from importlib import metadata
from pathlib import Path
from typing import Any

DEFAULT_ROOT = Path("data/cache/usgrid")


def _versions() -> dict[str, str]:
    out = {}
    for name in ("gridstatus", "pandas", "pyarrow"):
        with contextlib.suppress(metadata.PackageNotFoundError):
            out[name] = metadata.version(name)
    return out


def _norm(params: dict[str, Any]) -> dict[str, str]:
    return {k: str(v) for k, v in sorted(params.items()) if v is not None}


class Ledger:
    def __init__(self, root: Path | str = DEFAULT_ROOT, clock=None):
        self.root = Path(root)
        self.clock = clock or (lambda: datetime.now(UTC))

    @property
    def manifest(self) -> Path:
        return self.root / "manifest.jsonl"

    def record(self, key: str, frame, params: dict[str, Any]) -> dict[str, Any]:
        fetched_at = self.clock()
        stamp = fetched_at.strftime("%Y%m%dT%H%M%S%fZ")
        path = self.root / key / f"{stamp}.parquet"
        n = 1
        while path.exists():  # two records in one clock tick must not share a file
            path = self.root / key / f"{stamp}-{n}.parquet"
            n += 1
        path.parent.mkdir(parents=True, exist_ok=True)
        frame.to_parquet(path, index=False)
        entry = {
            "key": key,
            "params": _norm(params),
            "fetched_at": fetched_at.isoformat(),
            "rows": int(len(frame)),
            "path": path.relative_to(self.root).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "versions": _versions(),
        }
        with self.manifest.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, sort_keys=True) + "\n")
        return entry

    def entries(self, key: str | None = None) -> list[dict[str, Any]]:
        if not self.manifest.exists():
            return []
        rows = [json.loads(line) for line in self.manifest.read_text().splitlines() if line]
        return [r for r in rows if key is None or r["key"] == key]

    def as_of(self, key: str, at: datetime, **params):
        import pandas as pd

        want = _norm(params)
        candidates = [
            e
            for e in self.entries(key)
            if e["params"] == want and datetime.fromisoformat(e["fetched_at"]) <= at
        ]
        if not candidates:
            raise LookupError(f"No {key} fetch with {want} at or before {at.isoformat()}.")
        latest = max(candidates, key=lambda e: e["fetched_at"])
        return pd.read_parquet(self.root / latest["path"])
