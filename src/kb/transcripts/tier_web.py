"""Tier 2: transcripts printed on a publisher's episode page.

A paywall is the end of the road here. A page behind one fails, and nothing in this module
tries to reach the text it hides.
"""

from __future__ import annotations

import re

import trafilatura

from kb.http import get_text
from kb.io import atomic_write_text
from kb.models import Episode, Segment, Show
from kb.transcripts.common import Found, TierContext, TierFailed, is_web_url
from kb.transcripts.gate import page_paywall, passes_gate, speaker_turns
from kb.transcripts.parsers import parse_plain_text

SOURCE = "publisher-web"
MAX_PAGE_BYTES = 20_000_000
MARKER_MAX_WORDS = 8
MIN_TURNS = 10
MAX_WORDS_PER_TURN = 300
_SENTENCE_END = re.compile(r"[.!?][\"'”’)\]]*$")


def applies(episode: Episode, show: Show) -> bool:
    return show.web_transcripts and is_web_url(episode.link)


def _load_page(context: TierContext, episode: Episode) -> str:
    path = context.paths.cache_html / f"{episode.id}.html"
    if path.exists() and not context.refresh:
        return path.read_text(encoding="utf-8")
    page = get_text(context.client, episode.link, MAX_PAGE_BYTES)
    atomic_write_text(path, page)
    return page


def extract_main_text(page: str) -> str | None:
    return trafilatura.extract(page, include_comments=False, favor_recall=True)


def _has_dense_turns(segments: list[Segment]) -> bool:
    """Tell a conversation from an article that merely quotes a few people."""
    speakers = {segment.speaker for segment in segments if segment.speaker}
    turns = speaker_turns(segments)
    if len(speakers) < 2 or turns < MIN_TURNS:
        return False
    return sum(len(segment.text.split()) for segment in segments) / turns <= MAX_WORDS_PER_TURN


def _is_marker(line: str) -> bool:
    """Say whether a line heads the transcript. A speaker can name one too, in a sentence."""
    return (
        "transcript" in line.casefold()
        and len(line.split()) <= MARKER_MAX_WORDS
        and not _SENTENCE_END.search(line.rstrip())
    )


def _text_after_marker(text: str) -> str | None:
    """Return what follows the first line heading the transcript, if there is one.

    Taking the text after a marker drops everything before it, so a marker that comes after
    the conversation has begun is no marker: what it would drop is the transcript.
    """
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if _is_marker(line):
            if _has_dense_turns(parse_plain_text("\n".join(lines[:index]))):
                return None
            return "\n".join(lines[index + 1 :])
    return None


def fetch(context: TierContext, episode: Episode, show: Show) -> Found:
    page = _load_page(context, episode)
    paywall = page_paywall(page)
    if paywall:
        raise TierFailed(paywall)
    text = extract_main_text(page)
    if not text:
        raise TierFailed("no text extracted")

    reason = "no transcript on page"
    after_marker = _text_after_marker(text)
    if after_marker is not None:
        segments = parse_plain_text(after_marker)
        passed, reason = passes_gate(segments, episode.duration_sec)
        if passed:
            return Found(segments=segments, source_url=episode.link)

    segments = parse_plain_text(text)
    if _has_dense_turns(segments):
        passed, reason = passes_gate(segments, episode.duration_sec)
        if passed:
            return Found(segments=segments, source_url=episode.link)
    raise TierFailed(reason)
