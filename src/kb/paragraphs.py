"""Group transcript segments into citable paragraphs with stable block IDs.

Mining, rendering and quote checks all share this segmentation, so a citation written
by an agent always lands on a block that exists in the rendered transcript note.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from kb.models import Segment, Transcript
from kb.textutil import block_id, parse_ts

TARGET_PARAGRAPH_SEC = 60.0
TARGET_PARAGRAPH_WORDS = 220
_SENTENCE_END = re.compile(r"[.!?][\"')\]]*$")
_PARAGRAPH_ID = re.compile(r"^p(\d{4})$")


@dataclass(frozen=True)
class Paragraph:
    block: str
    start: float | None
    speaker: str | None
    text: str


def _is_timed(segments: list[Segment]) -> bool:
    return bool(segments) and all(segment.start is not None for segment in segments)


def _should_break(run: list[Segment], next_segment: Segment, timed: bool) -> bool:
    if next_segment.speaker != run[0].speaker:
        return True
    if not _SENTENCE_END.search(run[-1].text.strip()):
        return False
    if timed:
        return next_segment.start - run[0].start >= TARGET_PARAGRAPH_SEC
    return sum(len(segment.text.split()) for segment in run) >= TARGET_PARAGRAPH_WORDS


def _unique_timed_block(start: float, used: set[str]) -> str:
    """Two paragraphs can start in the same second, so step forward to stay unique."""
    candidate_second = int(start)
    block = block_id(candidate_second)
    while block in used:
        candidate_second += 1
        block = block_id(candidate_second)
    return block


def to_paragraphs(transcript: Transcript) -> list[Paragraph]:
    """Split a transcript at speaker changes and at sentence ends near the target length."""
    segments = [segment for segment in transcript.segments if segment.text.strip()]
    timed = _is_timed(segments)

    runs: list[list[Segment]] = []
    for segment in segments:
        if runs and not _should_break(runs[-1], segment, timed):
            runs[-1].append(segment)
        else:
            runs.append([segment])

    paragraphs: list[Paragraph] = []
    used: set[str] = set()
    for index, run in enumerate(runs, start=1):
        text = " ".join(segment.text.strip() for segment in run)
        block = _unique_timed_block(run[0].start, used) if timed else f"p{index:04d}"
        used.add(block)
        start = run[0].start if timed else None
        paragraphs.append(Paragraph(block=block, start=start, speaker=run[0].speaker, text=text))
    return paragraphs


def find_block(paragraphs: list[Paragraph], at: str) -> str | None:
    """Return the block containing `at`, a timestamp or a paragraph ID, or None if unusable."""
    if not paragraphs:
        return None
    if _PARAGRAPH_ID.match(at):
        return at if any(paragraph.block == at for paragraph in paragraphs) else None
    if paragraphs[0].start is None:
        return None
    seconds = parse_ts(at)
    current = paragraphs[0].block
    for paragraph in paragraphs:
        if paragraph.start > seconds:
            break
        current = paragraph.block
    return current
