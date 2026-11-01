"""Bring stored transcripts up to the current spelling rules.

Transcripts are corrected as they are saved, so this is how a new rule reaches older ones. A
transcript with an extraction is left alone, because the quotes in it were checked against that
text. Stop any mining first: this command cannot see an extraction nobody has written yet.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from kb.config import Paths
from kb.corrections import correct_transcript, fingerprint, load_corrections
from kb.io import read_model, write_model
from kb.models import Transcript


@dataclass
class RecorrectSummary:
    """What one pass did. `skipped` counts transcripts that have an extraction."""

    changed: int = 0
    unchanged: int = 0
    skipped: int = 0
    unreadable: int = 0


def recorrect_stored(
    paths: Paths, report: Callable[[str], object] = lambda _: None
) -> RecorrectSummary:
    """Reapply the current rules to every stored transcript, in place."""
    corrections = load_corrections(paths)
    current = fingerprint(corrections)
    summary = RecorrectSummary()
    for path in sorted(paths.transcripts.glob("*/*.json")):
        if (paths.mined_episodes / path.name).exists():
            summary.skipped += 1
            continue
        try:
            stored = read_model(path, Transcript)
        except (OSError, ValueError):
            summary.unreadable += 1
            report(f"unreadable {path}")
            continue
        corrected = stored
        if stored.corrections != current:
            corrected = correct_transcript(stored, corrections)
        if corrected != stored:
            write_model(path, corrected)
        if corrected.segments == stored.segments:
            summary.unchanged += 1
        else:
            summary.changed += 1
            report(f"changed {stored.episode_id}")
    return summary
