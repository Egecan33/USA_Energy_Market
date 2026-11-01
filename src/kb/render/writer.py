"""Write generated notes, touching a file only when its content really changed."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from kb.autolink import AliasIndex, autolink_text
from kb.notes import Note, read_note, write_note

_STAMPS = ("created", "updated")
_ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_CARRIAGE_RETURN = re.compile(r"\r\n?")


@dataclass(frozen=True)
class GeneratedNote:
    path: Path
    meta: dict
    body: str
    autolinked: bool = True  # False for the notes `kb link` skips
    partial: bool = False  # True if a source row may be missing: it may not replace a note


def _is_current(
    existing: Note, note: GeneratedNote, meta: dict, body: str, index: AliasIndex
) -> bool:
    if {key: value for key, value in existing.meta.items() if key not in _STAMPS} != meta:
        return False
    if existing.body == body:
        return True
    # `kb link` edits these notes after render. Its links are no change, and stripping them
    # here would leave render and link undoing each other on every run.
    return note.autolinked and existing.body == autolink_text(body, index, note.path.stem)[0]


def write_generated(note: GeneratedNote, today: str, index: AliasIndex) -> bool:
    """Write `note` unless the file already holds it. Return whether the file changed.

    Raises ValueError if the path holds a note render does not own.
    """
    body = _CARRIAGE_RETURN.sub("\n", note.body).strip()  # reading a file back undoes `\r`
    meta = {**note.meta, "generated": True}
    created = today
    if note.path.exists():
        existing = read_note(note.path)
        if existing.meta.get("generated") is not True:
            raise ValueError(f"{note.path.name} exists and is not a generated note")
        if note.partial or _is_current(existing, note, meta, body, index):
            return False
        # YAML may have parsed this into a date or a datetime.
        stored = str(existing.meta.get("created"))[:10]
        if _ISO_DATE.fullmatch(stored):
            created = stored
    write_note(note.path, {**meta, "created": created, "updated": today}, body)
    return True
