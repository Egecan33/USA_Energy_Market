"""Run the transcript tiers over a batch of episodes.

A run can be killed at any moment. Transcripts are written atomically and finished episodes
are skipped, so a rerun picks up where the last one stopped. Attempts go to a log, and the
log remembers lasting failures per tier: a tier that has failed for good is not tried again
without --retry, while one that has not been tried yet still will be. An error that may pass
is tried again, after everything new, until it has lasted long enough to count as a failure.
"""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import UTC, datetime
from types import ModuleType

import httpx

from kb.config import Paths
from kb.corrections import correct_transcript, load_corrections
from kb.http import is_transient
from kb.io import append_jsonl, read_jsonl_dicts, read_model
from kb.models import Episode, Show, Transcript
from kb.selection import load_catalog
from kb.transcripts import tier_rss, tier_web, tier_youtube
from kb.transcripts.common import Found, TierContext, TierFailed, describe
from kb.transcripts.store import has_transcript, save_new_transcript

TIERS: dict[str, ModuleType] = {"rss": tier_rss, "web": tier_web, "youtube": tier_youtube}
MANIFEST_FILE = "transcripts.jsonl"
UNREADABLE = "unreadable"
# A dead host looks like a passing outage from any one attempt, so only time can tell them apart.
# Days, not attempts, or a few runs during a real outage would write off every episode they met.
GIVE_UP_AFTER_ERROR_DAYS = 3

Attempt = tuple[str, str]


@dataclass
class Job:
    episode: Episode
    show: Show
    tiers: list[str]


@dataclass
class Plan:
    jobs: list[Job] = field(default_factory=list)
    have: int = 0
    known_failures: int = 0
    no_tier: int = 0


@dataclass
class Result:
    episode: Episode
    source: str | None = None
    words: int = 0
    failures: list[str] = field(default_factory=list)
    kept: bool = False  # A transcript arrived after planning and was left alone.


@dataclass
class Status:
    by_source: Counter[str] = field(default_factory=Counter)
    have_by_show: Counter[str] = field(default_factory=Counter)
    remaining_by_show: Counter[str] = field(default_factory=Counter)


def load_episodes(
    paths: Paths, shows: list[Show], use_selection: bool
) -> tuple[list[Episode], int]:
    """Return the shows' episodes, in selection order if asked, and a count of unreadable lines."""
    episodes, unreadable = load_catalog(shows, paths)
    catalog = {episode.id: episode for episode in episodes}
    if not use_selection:
        return list(catalog.values()), unreadable
    selected = (row["episode_id"] for row in read_jsonl_dicts(paths.selection))
    return [catalog[episode_id] for episode_id in selected if episode_id in catalog], unreadable


def _read_manifest(paths: Paths) -> list[dict]:
    """Return the attempt log, skipping a line torn by a killed run."""
    path = paths.manifests / MANIFEST_FILE
    if not path.exists():
        return []
    records = []
    with path.open(encoding="utf-8", errors="replace") as lines:
        for line in lines:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return records


def _read_history(paths: Paths) -> tuple[set[Attempt], dict[Attempt, str]]:
    """Return the (episode, tier) pairs to leave alone, and when each open error last happened.

    To leave alone are those whose latest attempt failed for a lasting reason, and those whose
    latest attempts were errors on enough separate days.
    """
    failed: set[Attempt] = set()
    errors: dict[Attempt, list[str]] = {}
    for row in _read_manifest(paths):
        attempt = (row["episode"], row["tier"])
        failed.discard(attempt)
        if row["outcome"] == "error":
            errors.setdefault(attempt, []).append(row["at"])
            continue
        errors.pop(attempt, None)
        if row["outcome"] == "failed":
            failed.add(attempt)
    given_up = {
        attempt
        for attempt, times in errors.items()
        if len({time[:10] for time in times}) >= GIVE_UP_AFTER_ERROR_DAYS
    }
    return failed | given_up, {attempt: times[-1] for attempt, times in errors.items()}


def plan_fetch(
    paths: Paths,
    episodes: list[Episode],
    shows: dict[str, Show],
    tier_names: list[str],
    retry: bool = False,
    limit: int | None = None,
) -> Plan:
    """Work out what is left to do. `limit` counts only that, so reruns keep moving forward."""
    known, open_errors = _read_history(paths)
    if retry:
        known = set()
    plan = Plan()
    for episode in episodes:
        if has_transcript(paths, episode):
            plan.have += 1
            continue
        show = shows[episode.show_id]
        applicable = [name for name in tier_names if TIERS[name].applies(episode, show)]
        untried = [name for name in applicable if (episode.id, name) not in known]
        if untried:
            plan.jobs.append(Job(episode, show, untried))
        elif applicable:
            plan.known_failures += 1
        else:
            plan.no_tier += 1
    # New work first and then the oldest errors, or an error at the head of the queue would be
    # all that --limit ever reached. The sort is stable, so the selection's order holds.
    plan.jobs.sort(
        key=lambda job: max(open_errors.get((job.episode.id, tier), "") for tier in job.tiers)
    )
    plan.jobs = plan.jobs[:limit]
    return plan


def _log(paths: Paths, episode: Episode, tier: str, outcome: str, reason: str) -> None:
    record = {
        "episode": episode.id,
        "tier": tier,
        "outcome": outcome,
        "reason": reason,
        "at": datetime.now(UTC).isoformat(timespec="seconds"),
    }
    append_jsonl(paths.manifests / MANIFEST_FILE, record)


def _save(context: TierContext, episode: Episode, tier: str, found: Found) -> Result:
    found_transcript = Transcript(
        episode_id=episode.id,
        source=TIERS[tier].SOURCE,
        engine=found.engine,
        source_url=found.source_url,
        fetched_at=datetime.now(UTC),
        segments=found.segments,
    )
    transcript = correct_transcript(found_transcript, context.corrections)
    if not save_new_transcript(context.paths, episode, transcript):
        _log(context.paths, episode, tier, "skipped", "a transcript arrived first")
        return Result(episode, kept=True)
    _log(context.paths, episode, tier, "ok", f"{transcript.word_count} words")
    return Result(episode, source=transcript.source, words=transcript.word_count)


def _outcome(error: Exception) -> str:
    """Sort a failure into "failed", which is remembered, and "error", which is tried again.

    A problem with the disk says nothing about the episode.
    """
    return "error" if isinstance(error, OSError) or is_transient(error) else "failed"


def _run_job(context: TierContext, job: Job) -> Result:
    """Try the job's tiers in order. A failing tier, for any reason, costs only that tier."""
    failures: list[str] = []
    for tier in job.tiers:
        try:
            found = TIERS[tier].fetch(context, job.episode, job.show)
            return _save(context, job.episode, tier, found)
        except TierFailed as failure:
            outcome, reason = ("error" if failure.transient else "failed"), failure.reason
        except Exception as error:
            outcome, reason = _outcome(error), describe(error)
        _log(context.paths, job.episode, tier, outcome, reason)
        failures.append(f"{tier}: {reason}")
    return Result(job.episode, failures=failures)


def run_jobs(
    client: httpx.Client,
    paths: Paths,
    jobs: list[Job],
    workers: int,
    report: Callable[[Result], object],
    retry: bool = False,
) -> None:
    """Run jobs across worker threads.

    Workers call `report` themselves, so a job that finishes during an interrupted run's
    shutdown is still counted.
    """
    corrections = load_corrections(paths)
    context = TierContext(client=client, paths=paths, refresh=retry, corrections=corrections)

    def work(job: Job) -> None:
        report(_run_job(context, job))

    with ThreadPoolExecutor(max_workers=workers, thread_name_prefix="transcripts") as pool:
        futures = [pool.submit(work, job) for job in jobs]
        try:
            for future in as_completed(futures):
                future.result()
        finally:
            # Otherwise an interrupted run works through the rest of the queue before exiting.
            pool.shutdown(cancel_futures=True)


def transcript_status(paths: Paths, episodes: list[Episode]) -> Status:
    """Count stored transcripts, and the `episodes` still without one."""
    status = Status()
    for path in paths.transcripts.glob("*/*.json"):
        try:
            source = read_model(path, Transcript).source
        except ValueError:
            source = UNREADABLE
        status.by_source[source] += 1
        status.have_by_show[path.parent.name] += 1
    for episode in episodes:
        if not has_transcript(paths, episode):
            status.remaining_by_show[episode.show_id] += 1
    return status
