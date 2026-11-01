"""Tier 3: captions from a show's YouTube channel."""

from __future__ import annotations

import json
import math
import re
import tempfile
import threading
from collections.abc import Iterable
from datetime import date
from pathlib import Path

import yt_dlp
from rapidfuzz import fuzz, utils

from kb.io import atomic_write_json
from kb.models import Episode, Show
from kb.selection import load_catalog
from kb.transcripts.common import MAX_REASON_CHARS, Found, TierContext, TierFailed, describe
from kb.transcripts.gate import passes_gate
from kb.transcripts.parsers import parse_vtt

SOURCE = "youtube-captions"
WATCH_URL = "https://www.youtube.com/watch?v="
MIN_TITLE_SCORE = 85
# Fewer shared words than this is no evidence, as "Podcast" is a subset of any title holding it.
MIN_SHARED_WORDS = 4
DURATION_TOLERANCE = 0.05

_NAMED_LISTING = re.compile(r"/(?:videos|streams|shorts|playlist)(?:[/?#]|$)")
_DIGITS = re.compile(r"\d+")
# How YouTube says a video will not come back. Any other error is taken to be passing, since a
# wrong guess that way repeats until the pipeline gives up, while one the other way loses a video.
_GONE = re.compile(
    "private video|video (?:is )?unavailable|been removed|no longer available|members-only"
    "|join this channel|confirm your age|age-restricted|not available in your country",
    re.IGNORECASE,
)
# How it says it is only refusing for now, which otherwise looks like a video with no subtitles.
_PASSING = re.compile(
    "try again later|rate.limit|not a bot|captcha|too many requests|error 429", re.IGNORECASE
)
# YouTube throttles caption requests hard, so every worker shares one slow lane.
_lane = threading.Lock()


class _Quiet:
    """Keeps yt-dlp off the terminal. Failures arrive as exceptions, but for one kind.

    With ignore_no_formats_error set, why a video will not play arrives as a warning, for a
    rate limit as much as for a deleted video, so warnings are kept.
    """

    def __init__(self) -> None:
        self.warnings: list[str] = []

    def debug(self, message: str) -> None:
        pass

    def warning(self, message: str) -> None:
        self.warnings.append(message)

    def error(self, message: str) -> None:
        pass


_BASE_OPTIONS = {
    "quiet": True,
    "no_warnings": True,
    "noprogress": True,
    "sleep_interval_requests": 1,
    "sleep_interval_subtitles": 2,
}


def applies(episode: Episode, show: Show) -> bool:
    return bool(show.youtube)


def _uploads_url(url: str) -> str:
    """Point a channel URL at its uploads, since the bare URL lists tabs, not videos."""
    return url if _NAMED_LISTING.search(url) else f"{url.rstrip('/')}/videos"


def list_channel(url: str) -> list[dict]:
    """List a channel's videos as id, title and duration, without touching each video."""
    with yt_dlp.YoutubeDL({**_BASE_OPTIONS, "logger": _Quiet(), "extract_flat": True}) as ydl:
        info = ydl.extract_info(_uploads_url(url), download=False)
    return [
        {"id": entry["id"], "title": entry["title"], "duration": entry.get("duration")}
        for entry in info.get("entries") or []
        if entry and entry.get("id") and entry.get("title")
    ]


def _title_scores(episode: Episode, video: dict) -> tuple[float, float]:
    """Score token overlap, then whole-title likeness to split ties among subset titles."""
    titles = (episode.title, video["title"])
    return (
        fuzz.token_set_ratio(*titles, processor=utils.default_process),
        fuzz.ratio(*titles, processor=utils.default_process),
    )


def _numbers(title: str) -> set[str]:
    return {digits.lstrip("0") for digits in _DIGITS.findall(title)}


def _title_fits(episode: Episode, video: dict) -> bool:
    """Say whether a title names this episode, and not just one like it.

    token_set_ratio rewards shared words and barely sees the rest, so "Episode 101: Grid Weekly"
    scores high against "Episode 102: Grid Weekly". A number on one side alone proves nothing,
    since feeds and channels number things differently, but two that differ mean two episodes.
    """
    overlap, likeness = _title_scores(episode, video)
    if overlap < MIN_TITLE_SCORE:
        return False
    ours, theirs = _numbers(episode.title), _numbers(video["title"])
    if ours - theirs and theirs - ours:
        return False
    our_words = set(utils.default_process(episode.title).split())
    their_words = set(utils.default_process(video["title"]).split())
    return len(our_words & their_words) >= MIN_SHARED_WORDS or likeness >= MIN_TITLE_SCORE


def _duration_gap(episode: Episode, video: dict) -> float:
    if not episode.duration_sec or not video["duration"]:
        return math.inf
    return abs(video["duration"] - episode.duration_sec)


def _duration_fits(episode: Episode, video: dict) -> bool:
    gap = _duration_gap(episode, video)
    return gap == math.inf or gap <= DURATION_TOLERANCE * episode.duration_sec


def _matches(episode: Episode, video: dict) -> bool:
    return _title_fits(episode, video) and _duration_fits(episode, video)


def _fits_another_better(episode: Episode, video: dict, catalog: Iterable[Episode]) -> bool:
    """Say whether the video belongs to another episode, as a video can only be of one.

    Otherwise an episode with no video takes its neighbour's. An exact tie goes by ID, so the
    answer never depends on which of the two is asked first.
    """

    def rank(candidate: Episode) -> tuple:
        scores = _title_scores(candidate, video)
        return (*scores, -_duration_gap(candidate, video), candidate.id)

    return any(
        rank(other) > rank(episode)
        for other in catalog
        if other.id != episode.id and _matches(other, video)
    )


def match_video(
    episode: Episode, videos: list[dict], catalog: Iterable[Episode] = ()
) -> dict | None:
    """Find the episode's video. A clip of it shares the title, so duration has a veto."""
    matches = [
        video
        for video in videos
        if _matches(episode, video) and not _fits_another_better(episode, video, catalog)
    ]
    return max(matches, key=lambda video: _title_scores(episode, video), default=None)


def _is_stale(context: TierContext, listing: Path, episode: Episode) -> bool:
    """A listing made on or before an episode's date may predate its upload."""
    if context.refresh or not listing.exists():
        return True
    return date.fromtimestamp(listing.stat().st_mtime) <= episode.date


def _refresh_listing(listing: Path, show: Show) -> str | None:
    """Replace the cached listing, or return why not. An empty result is a failure to list."""
    try:
        videos = list_channel(show.youtube)
    except yt_dlp.utils.YoutubeDLError as error:
        return describe(error)
    if not videos:
        return "no videos listed"
    atomic_write_json(listing, videos)
    return None


def _channel_videos(
    context: TierContext, episode: Episode, show: Show
) -> tuple[list[dict], bool]:
    """Return the show's videos, and whether the list is recent enough to rule one out."""
    listing = context.paths.cache / "youtube" / f"{show.id}.json"
    with _lane:
        current = not _is_stale(context, listing, episode)
        if not current:
            # One attempt a run per channel, even a failed one: a failure repeated for every
            # episode of a show would only deepen a rate limit.
            if show.id not in context.listed_channels:
                context.listed_channels[show.id] = _refresh_listing(listing, show)
            failure = context.listed_channels[show.id]
            if failure and not listing.exists():
                raise TierFailed(f"channel listing failed: {failure}", transient=True)
            current = failure is None
        return json.loads(listing.read_text(encoding="utf-8")), current


def _catalog(context: TierContext, show: Show) -> list[Episode]:
    """Return every episode of the show, once a run. Workers racing here only read it twice."""
    if show.id not in context.catalogs:
        context.catalogs[show.id] = load_catalog([show], context.paths)[0]
    return context.catalogs[show.id]


def _no_subtitles(warnings: list[str]) -> TierFailed:
    """Explain finding no subtitles. A rate limit looks just the same, but for a warning."""
    refusal = next(filter(_PASSING.search, warnings), None)
    if refusal:
        return TierFailed(" ".join(refusal.split())[:MAX_REASON_CHARS], transient=True)
    return TierFailed("no English subtitles")


def _download_subtitles(video_id: str) -> tuple[str, bool]:
    """Return a video's English subtitles as VTT text, and whether a person wrote them.

    With no language list, yt-dlp fetches a single track: manual English, then automatic
    English, then anything at all, which is why the result still needs a language check.
    """
    logger = _Quiet()
    with tempfile.TemporaryDirectory(prefix="kb-subtitles-") as folder:
        options = {
            **_BASE_OPTIONS,
            "logger": logger,
            "skip_download": True,
            "writesubtitles": True,
            "writeautomaticsub": True,
            "subtitlesformat": "vtt",
            # Formats go unused, and YouTube may offer none to a client that only wants captions.
            "ignore_no_formats_error": True,
            "outtmpl": str(Path(folder) / "%(id)s.%(ext)s"),
        }
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(f"{WATCH_URL}{video_id}", download=True)
        language = next(iter(info.get("requested_subtitles") or {}), "")
        files = list(Path(folder).glob("*.vtt"))
        if not files or not (language == "en" or language.startswith("en-")):
            raise _no_subtitles(logger.warnings)
        return files[0].read_text(encoding="utf-8", errors="replace"), language in (
            info.get("subtitles") or {}
        )


def fetch(context: TierContext, episode: Episode, show: Show) -> Found:
    videos, current = _channel_videos(context, episode, show)
    video = match_video(episode, videos, _catalog(context, show))
    if video is None:
        # An out-of-date list cannot show that a video does not exist.
        raise TierFailed("no matching video", transient=not current)
    try:
        with _lane:
            text, manual = _download_subtitles(video["id"])
    except yt_dlp.utils.YoutubeDLError as error:
        reason = describe(error)
        raise TierFailed(reason, transient=not _GONE.search(reason)) from error
    segments = parse_vtt(text)
    passed, reason = passes_gate(segments, episode.duration_sec or int(video["duration"] or 0))
    if not passed:
        raise TierFailed(reason)
    return Found(
        segments=segments,
        source_url=f"{WATCH_URL}{video['id']}",
        engine="youtube-manual" if manual else "youtube-auto",
    )
