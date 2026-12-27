"""Atomic file writes and JSONL helpers. An interrupted run never leaves a partial file."""

from __future__ import annotations

import json
import os
import tempfile
from collections.abc import Iterable
from pathlib import Path

from pydantic import BaseModel

from kb.locks import lock


def atomic_write_text(path: Path, text: str) -> None:
    """Write `text` to `path` through a temp file in the same directory, then rename."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
        os.replace(temp_name, path)
    except BaseException:
        Path(temp_name).unlink(missing_ok=True)
        raise


def atomic_write_json(path: Path, value: object) -> None:
    atomic_write_text(path, json.dumps(value, indent=2, ensure_ascii=False, default=str) + "\n")


def write_model(path: Path, model: BaseModel) -> None:
    atomic_write_text(path, model.model_dump_json(indent=2) + "\n")


def write_new_text(path: Path, text: str) -> bool:
    """Write `text` atomically, unless `path` exists. Return whether it was written."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
        os.link(temp_name, path)  # Unlike a rename, this refuses to replace the target.
    except FileExistsError:
        return False
    finally:
        Path(temp_name).unlink(missing_ok=True)
    return True


def write_new_model(path: Path, model: BaseModel) -> bool:
    """Write `model` as `write_model` does, unless `path` exists. Return whether it was written."""
    return write_new_text(path, model.model_dump_json(indent=2) + "\n")


def read_model[ModelT: BaseModel](path: Path, model_type: type[ModelT]) -> ModelT:
    return model_type.model_validate_json(path.read_text(encoding="utf-8"))


def write_jsonl(path: Path, records: Iterable[BaseModel | dict]) -> None:
    lines = []
    for record in records:
        if isinstance(record, BaseModel):
            lines.append(record.model_dump_json())
        else:
            lines.append(json.dumps(record, ensure_ascii=False, default=str))
    atomic_write_text(path, "\n".join(lines) + ("\n" if lines else ""))


def read_jsonl[ModelT: BaseModel](path: Path, model_type: type[ModelT]) -> list[ModelT]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as stream:
        return [model_type.model_validate_json(line) for line in stream if line.strip()]


def read_jsonl_dicts(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def append_jsonl(path: Path, record: BaseModel | dict) -> None:
    """Append one record. Suits run logs, where a lost final line is harmless.

    A torn final line from an earlier crash stays as it was, and this record starts a new line.

    The lock lasts until the file closes, which flushes the line first, so threads and processes
    sharing a log cannot interleave however long a line runs.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(record, BaseModel):
        line = record.model_dump_json()
    else:
        line = json.dumps(record, ensure_ascii=False, default=str)
    with path.open("a+b") as stream:
        lock(stream)
        # A killed writer can leave a last line with no newline. Starting a fresh line keeps
        # this record from being glued to it and lost with it.
        size = stream.seek(0, os.SEEK_END)
        torn = size > 0 and stream.seek(size - 1) >= 0 and stream.read(1) != b"\n"
        stream.write(("\n" if torn else "").encode() + (line + "\n").encode("utf-8"))
