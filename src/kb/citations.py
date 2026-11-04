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


UNTIMED = "untimed"
# A publisher timeline this far short of the episode is a placeholder, not audio positions.
PLACEHOLDER_SHARE = 0.25
PLACEHOLDER_MIN_EPISODE_SEC = 600


def is_placeholder_timeline(source: str, span_sec: float, duration_sec: int | None) -> bool:
    """Whether a timed publisher transcript's times cannot be audio positions.

    Columbia Energy Exchange files give each paragraph a one-second cue, so an hour of talk
    ends a minute or two in. ASR measures the audio it hears, and untimed text has no span.
    """
    if not source.startswith("publisher") or span_sec <= 0:
        return False
    if not duration_sec or duration_sec < PLACEHOLDER_MIN_EPISODE_SEC:
        return False
    return span_sec < PLACEHOLDER_SHARE * duration_sec


def cite(note_title: str, block: str, label_prefix: str = "", timed: bool = True) -> str:
    """Build a wikilink to one block, for example [[Note#^t001234|Volts 12:34]].

    With `timed` false the link still reaches the block, but the label says `untimed` instead
    of a time the audio does not have.
    """
    timestamp = short_timestamp(block) if timed or not block.startswith("t") else UNTIMED
    label = f"{label_prefix} {timestamp}".strip()
    return f"[[{note_title}#^{block}|{label}]]"


def seconds_label(seconds: float) -> str:
    return format_ts(seconds)
