"""Decide which catalogued episodes are worth transcribing and mining."""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from functools import cache

from pydantic import BaseModel, Field, ValidationError
from rapidfuzz import fuzz

from kb.config import Paths, get_paths
from kb.models import Episode, Show
from kb.registry import _load_yaml
from kb.textutil import HTML_TAG, decode_references, normalize_for_match

TIER_WEIGHTS = {"core": 3.0, "extended": 1.5, "watch": 0.5}
TITLE_HIT_MULTIPLIER = 3
KEYWORD_SCORE_CAP = 10.0
RECENCY_MAX_BONUS = 2.0
RECENCY_SPAN_DAYS = 6 * 365.25
MIN_DURATION_SEC = 8 * 60
UNKNOWN_DURATION_SEC = 45 * 60
MAX_PLAUSIBLE_DURATION_SEC = 12 * 3600
FILTERED_SHOW_MIN_KEYWORD_SCORE = 3.0
CROSS_POST_WINDOW_DAYS = 14
CROSS_POST_MIN_RATIO = 92
# feeds caps no title, and token_set_ratio is quadratic. No real title comes near this.
MAX_TITLE_CHARS = 500

_ACRONYM = re.compile(r"[A-Z0-9][A-Z0-9&/-]*s?")
_WORD_SEPARATOR = re.compile(r"[\s-]+")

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
    episode: Episode
    score: float
    keyword_score: float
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


def _keyword_score(episode: Episode, terms: RelevanceTerms) -> tuple[float, list[str]]:
    """Sum each term's weight once per field, so repeating a word cannot stuff the score."""
    title = _plain_title(episode)
    description = _plain_text(episode.description)
    folded_title = title.casefold()
    folded_description = description.casefold()
    total = 0.0
    hits: list[str] = []
    for term in terms.terms:
        if term.found_in(title, folded_title):
            total += term.weight * TITLE_HIT_MULTIPLIER
            hits.append(f"title:{term.term}")
        if term.found_in(description, folded_description):
            total += term.weight
            hits.append(f"desc:{term.term}")
    return min(total, KEYWORD_SCORE_CAP), hits


def _recency_bonus(published: date, today: date) -> float:
    age_days = max((today - published).days, 0)
    return RECENCY_MAX_BONUS * max(1 - age_days / RECENCY_SPAN_DAYS, 0.0)


def score_episode(
    episode: Episode, show: Show, terms: RelevanceTerms, today: date
) -> ScoredEpisode:
    keyword_score, hits = _keyword_score(episode, terms)
    recency = _recency_bonus(episode.date, today)
    reasons = [f"tier:{show.tier}", *hits, f"keywords:{keyword_score:g}", f"recency:{recency:.2f}"]
    return ScoredEpisode(
        episode=episode,
        score=round(TIER_WEIGHTS[show.tier] + keyword_score + recency, 3),
        keyword_score=keyword_score,
        reasons=reasons,
    )


def estimated_seconds(duration_sec: int | None) -> int:
    """Audio length for budgeting.

    Zero or an absurd length is a broken feed. It counts as unknown, because the fill stops at
    the first episode that does not fit and one bad length must not end the whole selection.
    """
    if duration_sec and duration_sec <= MAX_PLAUSIBLE_DURATION_SEC:
        return duration_sec
    return UNKNOWN_DURATION_SEC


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


def _comparable_title(episode: Episode) -> str:
    return normalize_for_match(_plain_title(episode))


def _is_cross_post(episode: Episode, title: str, kept: list[tuple[Episode, str]]) -> bool:
    """Whether another show already supplied this episode. Equal titles score 100, empty ones 0.

    This is the rule as specified, and it also merges distinct episodes. The xfail tests beside
    the cross-post tests show how, and the fix awaits the owner's decision.
    """
    return any(
        other.show_id != episode.show_id
        and abs((other.date - episode.date).days) <= CROSS_POST_WINDOW_DAYS
        and fuzz.token_set_ratio(title, other_title) >= CROSS_POST_MIN_RATIO
        for other, other_title in kept
    )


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
        if not show.relevance_filter or scored.keyword_score >= FILTERED_SHOW_MIN_KEYWORD_SCORE:
            candidates.append(scored)

    seconds_left = budget_hours * 3600
    per_show: Counter[str] = Counter()
    kept: list[tuple[Episode, str]] = []
    selected: list[ScoredEpisode] = []
    for item in sorted(candidates, key=_rank_key):
        episode = item.episode
        if max_per_show is not None and per_show[episode.show_id] >= max_per_show:
            continue
        title = _comparable_title(episode)
        if _is_cross_post(episode, title, kept):
            continue
        cost = estimated_seconds(episode.duration_sec)
        if cost > seconds_left:
            break
        seconds_left -= cost
        per_show[episode.show_id] += 1
        kept.append((episode, title))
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
