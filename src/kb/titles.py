"""Stable, vault-unique note titles.

Obsidian resolves short links by file name, so two notes must never share a title.
The registry persists each source ID's assigned title, which keeps links valid even if a
feed later edits an episode title.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from kb.io import atomic_write_json
from kb.textutil import safe_title

TRANSCRIPT_SUFFIX = " (Transcript)"
_MAX_EPISODE_TITLE = 120 - len(TRANSCRIPT_SUFFIX)


class TitleRegistry:
    """Maps source IDs to unique note titles. Uniqueness ignores case, as Obsidian does."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._by_id: dict[str, str] = {}
        if path.exists():
            self._by_id = json.loads(path.read_text(encoding="utf-8"))
        self._taken = {title.casefold() for title in self._by_id.values()}

    def get(self, source_id: str) -> str | None:
        return self._by_id.get(source_id)

    def reserve(self, title: str) -> None:
        """Mark a title used by a note outside the registry, such as a concept note."""
        self._taken.add(title.casefold())

    def assign(self, source_id: str, desired: str) -> str:
        """Return the ID's existing title, or assign `desired`, adding a suffix if taken."""
        existing = self._by_id.get(source_id)
        if existing is not None:
            return existing
        title = desired
        counter = 2
        while title.casefold() in self._taken:
            title = f"{desired} {counter}"
            counter += 1
        self._by_id[source_id] = title
        self._taken.add(title.casefold())
        return title

    def save(self) -> None:
        atomic_write_json(self.path, dict(sorted(self._by_id.items())))


def episode_title(show_name: str, episode_date: date, title: str) -> str:
    """Build the note title, leaving room for the transcript suffix and a collision counter."""
    return safe_title(f"{show_name} {episode_date.isoformat()} {title}", _MAX_EPISODE_TITLE - 3)


def transcript_title(episode_note_title: str) -> str:
    return f"{episode_note_title}{TRANSCRIPT_SUFFIX}"
