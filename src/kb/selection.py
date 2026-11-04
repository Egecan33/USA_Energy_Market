"""Decide which catalogued episodes are worth transcribing and mining."""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from functools import cache
from math import isclose
from pathlib import PurePosixPath
from urllib.parse import urlparse

from pydantic import BaseModel, Field, ValidationError
from rapidfuzz import fuzz

from kb.config import Paths, get_paths
from kb.models import Episode, Show
from kb.registry import _load_yaml
from kb.textutil import HTML_TAG, decode_references, normalize_for_match

TIER_WEIGHTS = {"core": 3.0, "extended": 1.5, "watch": 0.5}
TITLE_HIT_MULTIPLIER = 3
# The strongest hit counts in full, and each hit after it counts this share of the one before.
KEYWORD_DECAY = 0.65
KEYWORD_SCORE_CAP = 10.0
RECENCY_MAX_BONUS = 2.0
RECENCY_SPAN_DAYS = 6 * 365.25
MIN_DURATION_SEC = 8 * 60
UNKNOWN_DURATION_SEC = 45 * 60
MAX_PLAUSIBLE_DURATION_SEC = 12 * 3600
FILTERED_SHOW_MIN_KEYWORD_TOTAL = 3.0
# A sponsor paragraph this short only names the sponsor. The ad itself is the next paragraph.
SPONSOR_LINE_MAX_CHARS = 140
CROSS_POST_WINDOW_DAYS = 14
CROSS_POST_MIN_RATIO = 92
# Two copies of one episode differ by their ad breaks, so lengths agree within the larger of these.
CROSS_POST_LENGTH_SEC = 180
CROSS_POST_LENGTH_SHARE = 0.05
# Feeds such as Modo's Transmission publish each episode twice, as audio and as video.
VIDEO_EXTENSIONS = frozenset({".mp4", ".m4v", ".mov", ".webm"})
# feeds caps no title, and token_set_ratio is quadratic. No real title comes near this.
MAX_TITLE_CHARS = 500

_ACRONYM = re.compile(r"[A-Z0-9][A-Z0-9&/-]*s?")
_WORD_SEPARATOR = re.compile(r"[\s-]+")
_SENTENCE_END = re.compile(r"[.!?]['\"”’)\]]*\s")

# Singular only, because "tube trailers" are hydrogen logistics.
_TRAILER = re.compile(r"\btrailer\b", re.IGNORECASE)
_RERUN_WORD = r"(?:re-?runs?|re-?broadcasts?|replays?|encores?)"
_BEST_OF = r"best[\s-]+of\b(?![\s-]+(?:all|both|breed|luck|times)\b)"
_YEAR = r"(?:19|20)\d\d\b"
# Punctuation ends a part of a title, except where it carries a sentence on, as in "Rerun? Not yet",
# "Rerun, reform or repeal" and "Encore's restart", or joins a word, as in "Encore.org".
# The lead-in is bounded because an unbounded \W* backtracks badly on a title of punctuation.
_PART_START = r"(?:^|[^\w\s'’,&+.-]|[.-]\s)\W{0,4}"
_PART_END = r"\s*(?:$|[^\w\s'’,?&+.-]|[.-](?!\w))"
# Closed, because any word before the marker would take in "The PJM Auction Rerun: What's Next".
_QUALIFIER = (
    r"(?:summer|winter|spring|fall|autumn|christmas|thanksgiving|vacation|weekend|\w*days?"
    r"|new\s+year(?:['’]s)?|year[\s-]end|classic|bonus|special|favou?rite|throwback|flashback"
    r"|evergreen|s(?:eason)?\s*\d+|(?:s\d+\s*)?(?:ep?(?:isode)?\.?\s*|#)\d+)"
)
_LABEL_START = rf"(?:{_PART_START}|(?<![\w'’]){_QUALIFIER}\s+)"
_PROVENANCE = (
    rf",?\s+(?:from\b|originally\b|first\s+aired\b|ep\b|{_YEAR}"
    r"|of\s+(?:our\b|ep(?:isode)?\b|[#\"“]))"
)
# The marker must label the episode: as a part of the title, opening a bracket, naming the episode,
# or naming a year. Elsewhere it is ordinary English, as in "why PJM must rerun its auction".
_RERUN_MARK = re.compile(
    rf"{_LABEL_START}{_RERUN_WORD}(?:\s+(?:special|week))?(?:{_PART_END}|{_PROVENANCE})"
    rf"|[(\[]\W{{0,4}}{_RERUN_WORD}\b"
    rf"|\b{_RERUN_WORD}\s+(?:broadcast|episode|edition|presentation)\b"
    rf"|{_LABEL_START}(?:the\s+)?{_BEST_OF}"
    rf"|\b{_YEAR}\s+{_BEST_OF}"
    rf"|\bbest[\s-]+of\s+(?:{_YEAR}|episode|edition)\b",
    re.IGNORECASE,
)


@cache
def _form_pattern(form: str) -> re.Pattern[str]:
    """Compile one spelling of a term.

    An acronym matches verbatim, so MISO never finds miso soup. A phrase ignores case and
    also covers its plural and its hyphenated and closed-up spellings. The boundaries are
    lookarounds because \\b cannot match after the closing parenthesis of 202(c).
    """
    if _ACRONYM.fullmatch(form):
        return re.compile(rf"(?<!\w){re.escape(form)}(?!\w)")
    words = (re.escape(word) for word in _WORD_SEPARATOR.split(form.strip()))
    return re.compile(rf"(?<!\w){r'[\s-]*'.join(words)}s?(?!\w)", re.IGNORECASE)


@cache
def _form_words(form: str) -> tuple[str, ...]:
    return tuple(_WORD_SEPARATOR.split(form.strip().casefold()))


@cache
def _sponsor_pattern(patterns: tuple[str, ...]) -> re.Pattern[str]:
    return re.compile("|".join(f"(?:{pattern})" for pattern in patterns), re.IGNORECASE)


class RelevanceTerm(BaseModel):
    """One weighted term from registry/relevance.yaml. Aliases are its other spellings."""

    term: str
    weight: float
    pillar: str = ""
    aliases: list[str] = Field(default_factory=list)

    def found_in(self, text: str, folded: str) -> bool:
        """Search `text`, given its casefolded copy.

        A form can only match if all its words appear. Checking that first skips nearly every
        regex, which makes scoring a catalog about ten times faster.
        """
        return any(
            all(word in folded for word in _form_words(form)) and _form_pattern(form).search(text)
            for form in (self.term, *self.aliases)
        )


class RelevanceTerms(BaseModel):
    terms: list[RelevanceTerm] = Field(default_factory=list)
    sponsor_patterns: list[str] = Field(default_factory=list)


def load_terms(paths: Paths | None = None) -> RelevanceTerms:
    paths = paths or get_paths()
    return RelevanceTerms.model_validate(_load_yaml(paths.registry / "relevance.yaml"))


def load_catalog(shows: Iterable[Show], paths: Paths | None = None) -> tuple[list[Episode], int]:
    """Read the shows' catalogs, returning their episodes and a count of unreadable lines."""
    paths = paths or get_paths()
    episodes: list[Episode] = []
    unreadable = 0
    for show in shows:
        path = paths.catalog_episodes / f"{show.id}.jsonl"
        if not path.exists():
            continue
        # Read as bytes, so that a line which cannot be decoded costs only that line.
        with path.open("rb") as stream:
            for line in stream:
                if not line.strip():
                    continue
                try:
                    episodes.append(Episode.model_validate_json(line))
                except ValidationError:
                    unreadable += 1
    return episodes, unreadable


@dataclass(frozen=True)
class ScoredEpisode:
    """`keyword_score` ranks an episode, and `keyword_total` says whether it is on topic at all."""

    episode: Episode
    score: float
    keyword_score: float
    keyword_total: float
    reasons: list[str]


class SelectionRow(BaseModel):
    """One line of data/catalog/selection.jsonl, which runs from the top rank down."""

    rank: int
    episode_id: str
    show_id: str
    date: date
    title: str
    duration_sec: int | None
    score: float
    reasons: list[str]


def _plain_text(stored: str) -> str:
    """Clear markup that survived feeds by being escaped twice.

    A tag counts as a word break here, unlike in html_to_text, which feeds has already run.
    """
    return decode_references(HTML_TAG.sub(" ", stored)).strip()


def _plain_title(episode: Episode) -> str:
    return _plain_text(episode.title[:MAX_TITLE_CHARS])


def _sponsor_start(paragraph: str, sponsor: re.Pattern[str], show_name: str) -> int | None:
    """Find an ad within one sentence; paragraph anchors still apply only at its opening."""
    # A show's punctuation belongs to its name, as in "Factor This! is sponsored by ...".
    names = [match.span() for match in _form_pattern(show_name).finditer(paragraph)]
    start = 0
    for ending in _SENTENCE_END.finditer(paragraph):
        if any(
            left <= ending.start() < right
            or (
                ending.start() == right
                and paragraph[ending.end() :].casefold().startswith(("is ", "was "))
            )
            for left, right in names
        ):
            continue
        if sponsor.search(paragraph, start, ending.end()):
            return start
        start = ending.end()
    return start if sponsor.search(paragraph, start) else None


def _without_sponsor_copy(text: str, patterns: tuple[str, ...], show_name: str) -> str:
    """Remove ads, which are written to sound on topic and say nothing about the episode.

    An ad runs from the sentence that matches to the end of its paragraph. When that is a short
    paragraph on its own after substantial notes, the ad continues in the next one. An opening
    hook is not enough evidence to discard the next paragraph: it may be the episode summary.
    """
    if not patterns:
        return text
    sponsor = _sponsor_pattern(patterns)
    kept: list[str] = []
    ad_continues = False
    for line in text.splitlines():
        paragraph = " ".join(line.split())
        if not paragraph:
            continue
        start = _sponsor_start(paragraph, sponsor, show_name)
        if start is None:
            if not ad_continues:
                kept.append(paragraph)
            ad_continues = False
            continue
        ad_continues = (
            sum(map(len, kept)) > SPONSOR_LINE_MAX_CHARS
            and start == 0
            and len(paragraph) <= SPONSOR_LINE_MAX_CHARS
        )
        if start:
            kept.append(paragraph[:start])
    return "\n".join(kept)


def _keyword_score(
    episode: Episode, terms: RelevanceTerms, show_name: str
) -> tuple[float, float, list[str]]:
    """Return the score that ranks an episode, the plain total of its hits, and the hits.

    A term counts once per field, so repeating a word cannot stuff the score. The hits then count
    in falling shares, strongest first, so that a long description cannot reach the cap on
    breadth alone and a dense episode still outranks a thin one.
    """
    title = _plain_title(episode)
    description = _without_sponsor_copy(
        _plain_text(episode.description), tuple(terms.sponsor_patterns), show_name
    )
    folded_title = title.casefold()
    folded_description = description.casefold()
    values: list[float] = []
    hits: list[str] = []
    for term in terms.terms:
        if term.found_in(title, folded_title):
            values.append(term.weight * TITLE_HIT_MULTIPLIER)
            hits.append(f"title:{term.term}")
        if term.found_in(description, folded_description):
            values.append(term.weight)
            hits.append(f"desc:{term.term}")
    values.sort(reverse=True)
    ranked = sum(value * KEYWORD_DECAY**place for place, value in enumerate(values))
    return min(ranked, KEYWORD_SCORE_CAP), sum(values), hits


def _recency_bonus(published: date, today: date) -> float:
    age_days = max((today - published).days, 0)
    return RECENCY_MAX_BONUS * max(1 - age_days / RECENCY_SPAN_DAYS, 0.0)


def score_episode(
    episode: Episode, show: Show, terms: RelevanceTerms, today: date
) -> ScoredEpisode:
    keyword_score, keyword_total, hits = _keyword_score(episode, terms, show.name)
    recency = _recency_bonus(episode.date, today)
    reasons = [f"tier:{show.tier}", *hits, f"keywords:{keyword_score:g}", f"recency:{recency:.2f}"]
    return ScoredEpisode(
        episode=episode,
        score=round(TIER_WEIGHTS[show.tier] + keyword_score + recency, 3),
        keyword_score=keyword_score,
        keyword_total=keyword_total,
        reasons=reasons,
    )


def _known_seconds(duration_sec: int | None) -> int | None:
    """A length to trust. Zero or an absurd length is a broken feed, so it counts as unknown."""
    if duration_sec and duration_sec <= MAX_PLAUSIBLE_DURATION_SEC:
        return duration_sec
    return None


def estimated_seconds(duration_sec: int | None) -> int:
    """Audio length for budgeting.

    An unknown length gets a typical one, because the fill stops at the first episode that does
    not fit and one bad length must not end the whole selection.
    """
    return _known_seconds(duration_sec) or UNKNOWN_DURATION_SEC


def _after_show_name(title: str, show: Show) -> str:
    """Drop a leading show name, so that "Volts Rerun: Grid 101" opens with its label."""
    if title.casefold().startswith(show.name.casefold()):
        return title[len(show.name) :]
    return title


def _is_excluded(episode: Episode, show: Show, since: date | None) -> bool:
    if since is not None and episode.date < since:
        return True
    if episode.duration_sec and episode.duration_sec < MIN_DURATION_SEC:
        return True
    title = _after_show_name(_plain_title(episode), show)
    return bool(_TRAILER.search(title) or _RERUN_MARK.search(title))


@dataclass(frozen=True)
class _Copy:
    """What cross-post matching needs to know about one episode."""

    episode: Episode
    title: str
    title_without_show: str
    seconds: int | None


def _show_name_pattern(shows: Iterable[Show]) -> re.Pattern[str]:
    """Match a leading show name in a normalized title. The trailing space keeps a word whole."""
    names = {normalize_for_match(show.name) for show in shows}
    longest_first = sorted(names, key=lambda name: (-len(name), name))
    return re.compile("|".join(f"{re.escape(name)} " for name in longest_first))


def _as_copy(episode: Episode, show_names: re.Pattern[str]) -> _Copy:
    title = normalize_for_match(_plain_title(episode))
    leading = show_names.match(title)
    return _Copy(
        episode=episode,
        title=title,
        title_without_show=title[leading.end() :] if leading else title,
        seconds=_known_seconds(episode.duration_sec),
    )


def _same_episode(copy: _Copy, other: _Copy) -> bool:
    """Judge two copies. Losing a real episode is worse than transcribing a duplicate.

    Equal titles are enough unless both lengths are known and disagree. A title that is only
    similar needs both lengths known and in agreement. Similarity compares whole titles, because
    a title cut down to one word would sit inside any title holding that word.
    """
    lengths_known = copy.seconds is not None and other.seconds is not None
    if lengths_known and not isclose(
        copy.seconds,
        other.seconds,
        rel_tol=CROSS_POST_LENGTH_SHARE,
        abs_tol=CROSS_POST_LENGTH_SEC,
    ):
        return False
    if copy.title_without_show == other.title_without_show:
        return bool(copy.title)
    return lengths_known and fuzz.token_set_ratio(copy.title, other.title) >= CROSS_POST_MIN_RATIO


def _is_cross_post(copy: _Copy, kept: list[_Copy]) -> bool:
    """Whether another show already supplied this episode, close enough in time to be the same."""
    return any(
        other.episode.show_id != copy.episode.show_id
        and abs((other.episode.date - copy.episode.date).days) <= CROSS_POST_WINDOW_DAYS
        and _same_episode(copy, other)
        for other in kept
    )


def _is_video(episode: Episode) -> bool:
    suffix = PurePosixPath(urlparse(episode.audio_url or "").path).suffix.lower()
    return suffix in VIDEO_EXTENSIONS


def _video_editions_with_audio_twin(episodes: Iterable[Episode]) -> set[str]:
    """IDs of video files whose audio edition is also a candidate.

    One show publishing the same title on the same day, with both lengths known and in
    agreement, once as audio and once as video, is one episode in two editions. The audio
    edition is the one worth downloading, so the video gives way to it. Anything less certain
    stays, because losing a real episode is worse than transcribing a duplicate.
    """
    audio: defaultdict[tuple[str, date, str], list[int]] = defaultdict(list)
    videos: list[tuple[tuple[str, date, str], int, str]] = []
    for episode in episodes:
        seconds = _known_seconds(episode.duration_sec)
        title = normalize_for_match(_plain_title(episode))
        if seconds is None or not title:
            continue
        key = (episode.show_id, episode.date, title)
        if _is_video(episode):
            videos.append((key, seconds, episode.id))
        else:
            audio[key].append(seconds)
    return {
        episode_id
        for key, seconds, episode_id in videos
        if any(
            isclose(seconds, other, rel_tol=CROSS_POST_LENGTH_SHARE, abs_tol=CROSS_POST_LENGTH_SEC)
            for other in audio[key]
        )
    }


def _rank_key(item: ScoredEpisode) -> tuple[float, int, str]:
    """Order by score, then newest first, then ID, so any input order gives one result."""
    return (-item.score, -item.episode.date.toordinal(), item.episode.id)


def build_selection(
    episodes: Iterable[Episode],
    shows: Iterable[Show],
    terms: RelevanceTerms,
    budget_hours: float,
    max_per_show: int | None,
    since: date | None,
    today: date,
) -> list[ScoredEpisode]:
    """Fill the budget from the top of the ranking, stopping at the first episode too long for it.

    Only a kept episode suppresses its cross-posts, so a copy that fell to the show cap leaves
    the other copy free to be chosen.
    """
    shows_by_id = {show.id: show for show in shows}
    candidates = []
    for episode in episodes:
        show = shows_by_id.get(episode.show_id)
        if show is None or _is_excluded(episode, show, since):
            continue
        scored = score_episode(episode, show, terms, today)
        if not show.relevance_filter or scored.keyword_total >= FILTERED_SHOW_MIN_KEYWORD_TOTAL:
            candidates.append(scored)
    redundant = _video_editions_with_audio_twin(item.episode for item in candidates)
    candidates = [item for item in candidates if item.episode.id not in redundant]

    show_names = _show_name_pattern(shows_by_id.values())
    seconds_left = budget_hours * 3600
    per_show: Counter[str] = Counter()
    kept: list[_Copy] = []
    selected: list[ScoredEpisode] = []
    for item in sorted(candidates, key=_rank_key):
        episode = item.episode
        if max_per_show is not None and per_show[episode.show_id] >= max_per_show:
            continue
        copy = _as_copy(episode, show_names)
        if _is_cross_post(copy, kept):
            continue
        cost = estimated_seconds(episode.duration_sec)
        if cost > seconds_left:
            break
        seconds_left -= cost
        per_show[episode.show_id] += 1
        kept.append(copy)
        selected.append(item)
    return selected


def selection_rows(selected: Iterable[ScoredEpisode]) -> list[SelectionRow]:
    return [
        SelectionRow(
            rank=rank,
            episode_id=item.episode.id,
            show_id=item.episode.show_id,
            date=item.episode.date,
            title=item.episode.title,
            duration_sec=item.episode.duration_sec,
            score=item.score,
            reasons=item.reasons,
        )
        for rank, item in enumerate(selected, start=1)
    ]
