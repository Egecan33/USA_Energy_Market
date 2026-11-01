"""Tier 1: transcripts a feed links with <podcast:transcript>."""

from __future__ import annotations

from pathlib import PurePosixPath
from urllib.parse import urlparse

from kb.http import get_text, is_transient
from kb.models import Episode, Show, TranscriptRef
from kb.transcripts.common import Found, TierContext, TierFailed, describe, is_web_url
from kb.transcripts.gate import page_paywall, passes_gate
from kb.transcripts.parsers import parse_any

SOURCE = "publisher-rss"
MAX_BODY_BYTES = 50_000_000
FORMAT_LABELS = (
    ("json",),
    ("vtt",),
    ("srt", "subrip"),
    ("text/plain", "txt"),
    ("html", "htm"),
)


def _format_rank(ref: TranscriptRef) -> int:
    """Rank by declared type, or else by file extension. Anything else is tried last."""
    label = (ref.mime or PurePosixPath(urlparse(ref.url).path).suffix).lower()
    for rank, names in enumerate(FORMAT_LABELS):
        if any(name in label for name in names):
            return rank
    return len(FORMAT_LABELS)


def _is_english(ref: TranscriptRef) -> bool:
    return (ref.language or "").lower().startswith("en")


def _is_usable(ref: TranscriptRef) -> bool:
    """An untagged ref usually inherits the feed's language, so only a foreign tag rules it out."""
    allowed_language = not ref.language or _is_english(ref)
    return allowed_language and is_web_url(ref.url)


def ordered_refs(refs: list[TranscriptRef]) -> list[TranscriptRef]:
    """Return the refs worth trying, tagged English first, then by format preference."""
    usable = [ref for ref in refs if _is_usable(ref)]
    return sorted(usable, key=lambda ref: (not _is_english(ref), _format_rank(ref)))


def applies(episode: Episode, show: Show) -> bool:
    return bool(ordered_refs(episode.transcript_refs))


def fetch(context: TierContext, episode: Episode, show: Show) -> Found:
    """Return the first ref that passes the gate. One bad ref must not hide the next."""
    reasons: list[str] = []
    transient = False
    for ref in ordered_refs(episode.transcript_refs):
        try:
            body = get_text(context.client, ref.url, MAX_BODY_BYTES)
            segments = parse_any(body)
        except Exception as error:
            reasons.append(describe(error))
            transient = transient or is_transient(error)
            continue
        passed, reason = passes_gate(segments, episode.duration_sec)
        paywall = page_paywall(body)
        if passed and not paywall:
            return Found(segments=segments, source_url=ref.url)
        reasons.append(paywall or reason)
    raise TierFailed("; ".join(reasons), transient=transient)
