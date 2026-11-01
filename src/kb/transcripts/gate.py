"""Decide whether fetched text really is a transcript of the episode."""

from __future__ import annotations

import re
import string
from itertools import pairwise

from kb.models import Segment
from kb.textutil import normalize_for_match
from kb.transcripts.parsers import is_markup, visible_text

MIN_WORDS_PER_SECOND = 0.5
MIN_WORDS_UNKNOWN_DURATION = 500
# Error text and page furniture sit at the ends of a document. Checking only there lets a long
# transcript say "sign in" in passing, while a preview that stops at a paywall is still caught.
EDGE_WORDS = 150
# A conversation runs at about 2.5 words a second, so this rate is most of an episode. No stub is
# that long, and no preview stops that late, so such text can say what it likes at its edges.
FULL_LENGTH_WORDS_PER_SECOND = 1.5
# Nobody speaks this fast, so a higher rate means a wrong duration, not a complete text.
MAX_WORDS_PER_SECOND = 5
# Show notes can credit two people or carry a stamp, so speech takes more than a mark or two.
MIN_SPEECH_MARKS = 10
# A notice is a short block of its own, and opens with its wording, give or take a "Sorry,".
MAX_NOTICE_WORDS = 25
MAX_WORDS_BEFORE_NOTICE = 1
# Decoded binary is full of whitespace, so it passes on word count alone. Well under half of
# its tokens look like words, while a transcript's are nearly all words.
MIN_READABLE_SHARE = 0.5


def _phrases(*phrases: str) -> re.Pattern[str]:
    """Match any pattern, as written by normalize_for_match, on word boundaries."""
    return re.compile(rf"\b(?:{'|'.join(phrases)})\b")


# Letters and digits, as in "45Q", joined by what joins them in prose. "+" and "/" are left out
# because they would let lines of base64 through.
_WORD = re.compile(r"[^\W_]{1,40}(?:['’.,:&-][^\W_]{1,40})*")
_WORD_EDGES = string.punctuation + "“”‘’…–—"
_SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+")
# Paywall notices stay on the page when these go, as they can sit in an aside or a form.
_SITE_BARS = ("nav", "header", "footer")
_MARKUP = re.compile(r"<!doctype|</?(?:html|head|body|script|div)\b", re.IGNORECASE)
# Schema.org's paywall flag. A soft paywall ships the text and hides it in the browser, so a
# page that says it is not free stays off limits even when the text is in the HTML.
_FREE_FLAG = re.compile(r'"isAccessibleForFree"\s*:\s*"?(true|false)', re.IGNORECASE)
_ERROR_PAGE = _phrases(
    "404 not found",
    "error 404",
    "404 error",
    "page not found",
    "file not found",
    "page could not be found",
    "page cannot be found",
    "page can't be found",
    "page you requested",
    "page you are looking for",
    "page you were looking for",
    "page does not exist",
    "page doesn't exist",
    "403 forbidden",
    "401 unauthorized",
    "access denied",
    "internal server error",
    "bad gateway",
    "service unavailable",
    "gateway timeout",
    "too many requests",
    "enable javascript",
    "verify you are human",
    "checking your browser",
)
# Only wording a page uses, not a host: "become a member" closes many a real transcript.
_PAYWALL = _phrases(
    r"subscribe(?: now)? to (?:continue|keep reading|read|unlock)",
    r"subscribe to [\w ]{1,60}? to (?:listen|continue|keep reading|read|unlock)",
    r"this (?:post|episode|transcript|article|story|content|page) is (?:only )?(?:available )?"
    r"(?:for|to) (?:our )?(?:paid |paying |premium )?(?:subscribers|members)",
    r"(?:paid|paying|premium) (?:subscribers|members) only",
    r"(?:subscribers|members) only (?:content|post|episode|article)",
    "keep reading with a",
    "listen to this episode with a",
    "to listen to this post",
    r"already a (?:paid )?(?:subscriber|member)",
    "upgrade to paid",
)
_LOGIN = _phrases(
    "sign in",
    "log in to",
    "please log in",
    "must be logged in",
    "login required",
)
_SUMMARY = _phrases(
    "in this episode",
    "on this episode",
    "in today's episode",
    "in this week's episode",
    "episode summary",
    "episode highlights",
    "show notes",
    "key takeaways",
    "topics discussed",
    "topics covered",
)


def _find(pattern: re.Pattern[str], text: str) -> str | None:
    """Find a phrase within one sentence. "A warning sign. In 2021" says nothing of signing in."""
    for sentence in _SENTENCE_BREAK.split(text):
        if match := pattern.search(normalize_for_match(sentence)):
            return match[0]
    return None


def _notice_in(block: str) -> str | None:
    """Name the paywall notice a block opens a sentence with, or None.

    Speech comes to the same words in mid-sentence: "and if you are already a subscriber".
    """
    if len(block.split()) > MAX_NOTICE_WORDS:
        return None
    for sentence in _SENTENCE_BREAK.split(block):
        text = normalize_for_match(sentence)
        match = _PAYWALL.search(text)
        if match and len(text[: match.start()].split()) <= MAX_WORDS_BEFORE_NOTICE:
            return match[0]
    return None


def page_paywall(body: str) -> str | None:
    """Name the paywall on a raw HTML page, or return None for any other body.

    A page's own declaration settles it, since free posts can carry an "Upgrade to paid"
    button, and a partial paywall marks only its paid part, so one "false" outweighs any "true".
    Otherwise a notice decides, wherever it is and however much text surrounds it: extraction
    removes paywall blocks as boilerplate, a page can run on long past one, and a soft paywall
    hides the full text behind one, which is not ours to take. The site's own bars do not count,
    since a link saying "Already a subscriber? Sign in" can head every page of a free site.
    """
    if not is_markup(body):
        return None
    declared = {flag.lower() for flag in _FREE_FLAG.findall(body)}
    if "false" in declared:
        return "paywall: page is marked as not free"
    if declared:
        return None
    notices = map(_notice_in, visible_text(body, *_SITE_BARS).splitlines())
    notice = next(filter(None, notices), None)
    return f"paywall: {notice}" if notice else None


def _readable_share(words: list[str]) -> float:
    return sum(1 for word in words if _WORD.fullmatch(word.strip(_WORD_EDGES))) / len(words)


def speaker_turns(segments: list[Segment]) -> int:
    """Count the times the talk passes to a named speaker."""
    return sum(
        1 for one, other in pairwise(segments) if other.speaker and one.speaker != other.speaker
    )


def _shows_speech(segments: list[Segment]) -> bool:
    """Timing or turns all through a text show that it was spoken, not written up."""
    stamps = {segment.start for segment in segments if segment.start is not None}
    return max(len(stamps), speaker_turns(segments)) >= MIN_SPEECH_MARKS


def _is_full_length(segments: list[Segment], count: int, duration_sec: int | None) -> bool:
    """Say whether text keeps pace with the audio. With no duration, its own timing stands in."""
    seconds = duration_sec or max((s.end or s.start or 0 for s in segments), default=0)
    return (
        count >= MIN_WORDS_UNKNOWN_DURATION
        and seconds > 0
        and FULL_LENGTH_WORDS_PER_SECOND <= count / seconds <= MAX_WORDS_PER_SECOND
    )


def _content_problem(
    segments: list[Segment], head: str, tail: str, full_length: bool
) -> str | None:
    """Name what makes this text something other than a transcript, if anything."""
    if _MARKUP.search(head):
        return "markup in text"
    if full_length:
        return None
    if found := _find(_ERROR_PAGE, head):
        return f"error page: {found}"
    if found := _find(_PAYWALL, head) or _find(_PAYWALL, tail):
        return f"paywall: {found}"
    if found := _find(_LOGIN, head) or _find(_LOGIN, tail):
        return f"login page: {found}"
    if not _shows_speech(segments) and (found := _find(_SUMMARY, head)):
        return f"summary: {found}"
    return None


def passes_gate(segments: list[Segment], duration_sec: int | None) -> tuple[bool, str]:
    """Return whether `segments` pass, and why. A zero duration counts as unknown."""
    words = " ".join(segment.text for segment in segments).split()
    if not words:
        return False, "empty"
    readable = _readable_share(words)
    if readable < MIN_READABLE_SHARE:
        return False, f"unreadable: {readable:.0%} of tokens are words"
    count = len(words)
    problem = _content_problem(
        segments,
        " ".join(words[:EDGE_WORDS]),
        " ".join(words[-EDGE_WORDS:]),
        _is_full_length(segments, count, duration_sec),
    )
    if problem:
        return False, problem
    if duration_sec:
        if count / duration_sec < MIN_WORDS_PER_SECOND:
            return False, f"too short: {count} words for {duration_sec}s"
    elif count < MIN_WORDS_UNKNOWN_DURATION:
        return False, f"too short: {count} words"
    return True, f"{count} words"
