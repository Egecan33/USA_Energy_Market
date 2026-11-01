"""Read, write and inspect vault notes."""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import frontmatter
import yaml

from kb.io import atomic_write_text, write_new_text

# Matches [[target]], [[target#heading]], [[target#^block|alias]] and embeds.
WIKILINK = re.compile(r"!?\[\[([^\]\[|#]+)(?:#([^\]\[|]*))?(?:\|([^\]\[]*))?\]\]")


@dataclass
class Note:
    path: Path
    meta: dict
    body: str

    @property
    def title(self) -> str:
        return self.path.stem


@dataclass(frozen=True)
class WikiLink:
    target: str
    anchor: str | None
    alias: str | None


def read_note(path: Path) -> Note:
    post = frontmatter.loads(path.read_text(encoding="utf-8"))
    return Note(path=path, meta=dict(post.metadata), body=post.content)


def render_note(meta: dict, body: str) -> str:
    header = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000).strip()
    return f"---\n{header}\n---\n\n{body.strip()}\n"


def write_note(path: Path, meta: dict, body: str) -> None:
    atomic_write_text(path, render_note(meta, body))


def write_new_note(path: Path, meta: dict, body: str) -> bool:
    """Write a note unless the file system already holds one at `path`. Return whether it did."""
    return write_new_text(path, render_note(meta, body))


def find_wikilinks(text: str) -> list[WikiLink]:
    return [
        WikiLink(target=match[1].strip(), anchor=match[2], alias=match[3])
        for match in WIKILINK.finditer(text)
    ]


def iter_notes(vault: Path) -> Iterator[Path]:
    """Yield every Markdown note, skipping Obsidian's own folders."""
    for path in sorted(vault.rglob("*.md")):
        if not any(part.startswith(".") for part in path.relative_to(vault).parts):
            yield path
