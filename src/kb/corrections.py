"""Domain spelling rules, from registry/asr_corrections.yaml.

Every tier runs these before its transcript is stored, so the stored text, the search index and
the quote gate all read one spelling. They change the words of a segment and nothing else.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterable
from functools import cached_property

import yaml
from pydantic import BaseModel, ConfigDict, Field

from kb.config import Paths
from kb.models import Segment, Transcript

CORRECTIONS_FILE = "asr_corrections.yaml"
FINGERPRINT_CHARS = 12
# Copied through whole. Its words were never spoken, and a changed path is a broken link.
_LINK = r"(?:https?://|www\.)\S+"


class Correction(BaseModel):
    """One rule from registry/asr_corrections.yaml."""

    model_config = ConfigDict(populate_by_name=True)

    from_: str = Field(alias="from", min_length=1)
    to: str
    ignore_case: bool = False

    @cached_property
    def lowered(self) -> str:
        return self.from_.lower()

    @cached_property
    def pattern(self) -> re.Pattern[str]:
        # Lookarounds, because \b fails next to a source that ends in punctuation. The dot keeps
        # a rule out of a bare domain, where the next word is part of the same name.
        source = rf"(?<!\w)({re.escape(self.from_)})(?!\.?\w)"
        return re.compile(f"{_LINK}|{source}", re.IGNORECASE if self.ignore_case else 0)

    def apply(self, text: str) -> str:
        return self.pattern.sub(lambda match: self.to if match[1] else match[0], text)


def load_corrections(paths: Paths) -> list[Correction]:
    path = paths.registry / CORRECTIONS_FILE
    if not path.exists():
        return []
    rules = yaml.safe_load(path.read_text(encoding="utf-8")) or []
    return [Correction.model_validate(rule) for rule in rules]


def apply_corrections(text: str, corrections: Iterable[Correction]) -> str:
    """Apply each rule in order, on word boundaries only, so a rule sees the work of those before.

    Nearly every rule misses nearly every segment, so the substring test comes first. It took a
    real transcript from 300 ms to 10 ms, which counts over thousands of transcripts.
    """
    lowered = text.lower()
    for correction in corrections:
        if correction.lowered in lowered:
            text = correction.apply(text)
            lowered = text.lower()
    return text


def correct_segments(segments: list[Segment], corrections: list[Correction]) -> list[Segment]:
    """Apply the rules to each segment's text. Speakers, timing and the segments themselves stay."""
    return [
        segment.model_copy(update={"text": apply_corrections(segment.text, corrections)})
        for segment in segments
    ]


def fingerprint(corrections: list[Correction]) -> str | None:
    """Name a rule set, in file order because a rule sees the output of those before it."""
    if not corrections:
        return None
    rules = [[rule.from_, rule.to, rule.ignore_case] for rule in corrections]
    digest = hashlib.sha256(json.dumps(rules, ensure_ascii=False).encode("utf-8"))
    return digest.hexdigest()[:FINGERPRINT_CHARS]


def correct_transcript(transcript: Transcript, corrections: list[Correction]) -> Transcript:
    """Return `transcript` with the rules applied and recorded. With no rules, nothing changes."""
    if not corrections:
        return transcript
    return transcript.model_copy(
        update={
            "segments": correct_segments(transcript.segments, corrections),
            "corrections": fingerprint(corrections),
        }
    )
