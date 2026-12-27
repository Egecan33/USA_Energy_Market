"""Where usgrid finds API keys: the environment first, then a git-ignored `.env` file.

`.env` is read from the working directory, the same place the ledger's relative path starts
from. Only the names a dataset asks for are taken from it, so other secrets in the file stay
out of the process. gridstatus reads its keys from `os.environ`, which is why they are put
there instead of being passed along.
"""

from __future__ import annotations

import os
from collections.abc import Iterable
from pathlib import Path

ENV_FILE = Path(".env")


def read_env_file(path: Path) -> dict[str, str]:
    """Parse `NAME=value` lines. `export`, matching quotes and `#` comment lines are allowed."""
    raw = path.read_bytes()
    # Windows PowerShell 5.1 writes UTF-16 with `echo ... > .env`; Notepad may add a UTF-8 BOM.
    utf16 = raw[:2] in (b"\xff\xfe", b"\xfe\xff")
    text = raw.decode("utf-16" if utf16 else "utf-8-sig", errors="replace")
    values = {}
    for line in text.splitlines():
        name, sep, value = line.strip().removeprefix("export ").partition("=")
        if not sep or name.startswith("#"):
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        values[name.strip()] = value
    return values


def load_keys(names: Iterable[str], path: Path | None = None) -> list[str]:
    """Fill unset `names` from `.env` and return the ones that are still missing.

    A variable already set in the environment always wins over the file.
    """
    missing = [n for n in names if not os.environ.get(n)]
    path = path or ENV_FILE
    if missing and path.is_file():
        found = read_env_file(path)
        os.environ.update({n: found[n] for n in missing if found.get(n)})
    return [n for n in missing if not os.environ.get(n)]
