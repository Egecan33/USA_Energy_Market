"""Canonical citation links into transcript notes."""

from __future__ import annotations

from kb.textutil import format_ts


def short_timestamp(block: str) -> str:
    """Render a block ID as a reader-facing label: t001234 to 12:34, t010203 to 1:02:03."""
    if not block.startswith("t"):
        return f"¶{int(block[1:])}"
    hours, minutes, seconds = int(block[1:3]), int(block[3:5]), int(block[5:7])
    if hours:
        return f"{hours}:{minutes:02d}:{seconds:02d}"
    return f"{minutes}:{seconds:02d}"


def cite(note_title: str, block: str, label_prefix: str = "") -> str:
    """Build a wikilink to one block, for example [[Note#^t001234|Volts 12:34]]."""
    timestamp = short_timestamp(block)
    label = f"{label_prefix} {timestamp}".strip()
    return f"[[{note_title}#^{block}|{label}]]"


def seconds_label(seconds: float) -> str:
    return format_ts(seconds)
