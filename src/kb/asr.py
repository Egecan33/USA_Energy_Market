"""Local speech-to-text for episodes no publisher transcript covers.

The calling thread does all transcription, while background threads download ahead of it so
the GPU rarely waits on the network. A run can be killed at any point: finished work is
skipped next time, and only a complete transcript ever reaches data/transcripts.
"""

from __future__ import annotations

import fcntl
import json
import os
import re
import shutil
import subprocess
import threading
import time
from collections import Counter, deque
from collections.abc import Callable, Collection, Iterable, Iterator
from concurrent.futures import Future, wait
from contextlib import contextmanager, suppress
from dataclasses import dataclass
from datetime import UTC, datetime
from functools import partial
from itertools import islice
from pathlib import Path
from typing import Protocol
from urllib.parse import urlparse

import httpx
import yaml
from pydantic import BaseModel, ConfigDict, Field

from kb.config import Paths
from kb.http import make_client, stream
from kb.io import append_jsonl, atomic_write_text, read_jsonl_dicts, write_new_model
from kb.models import Episode, Segment, Transcript
from kb.registry import load_shows
from kb.selection import MAX_PLAUSIBLE_DURATION_SEC, estimated_seconds, load_catalog
from kb.transcripts.gate import passes_gate
from kb.transcripts.store import has_transcript, transcript_path

CORRECTIONS_FILE = "asr_corrections.yaml"
MANIFEST_FILE = "asr.jsonl"
LOCK_FILE = "asr.lock"
IN_FLIGHT_FILE = "asr.inflight"
ALLOWED_AUDIO_SCHEMES = ("http", "https")
MAX_AUDIO_BYTES = 1_000_000_000
# The client's timeout only limits the gap between reads, which a dripping server never reaches.
MAX_DOWNLOAD_SEC = 30 * 60
MAX_ERROR_CHARS = 280
CTRL_C_CHECK_SEC = 0.2
SHUTDOWN_GRACE_SEC = 1.0
ALREADY_TRANSCRIBED = {"status": "skipped", "reason": "a transcript arrived first"}
CRASH_REASON = "crash: the run died while the engine had this episode"
# One crash looks the same as a `kill -9`, which must resume, so it takes a second to give up.
MAX_CRASHES = 2
# Speech must reach this share of the feed's length. An outro or a lighter ad load than the feed
# measured can end it early, while a cut-off download ends it wherever the connection dropped.
MIN_SPEECH_COVERAGE = 0.8
# Both engines hold every decoded sample in memory, about 0.5 GB an hour, so length is what
# bounds their memory. The download cap does not: a silent file decodes to 700 times its size.
MAX_DECODED_SEC = MAX_PLAUSIBLE_DURATION_SEC
DECODE_SAMPLE_RATE = 16_000
DECODE_READ_BYTES = 1 << 20
PARAKEET_CHUNK_SEC = 120.0
PARAKEET_OVERLAP_SEC = 15.0


class DownloadCancelled(Exception):
    """A running download stopped because the queue is shutting down."""


class EngineUnavailable(RuntimeError):
    """The engine cannot run at all, so every episode would fail the same way."""


class AsrLocked(RuntimeError):
    """Another live run holds the lock."""


@dataclass
class AsrSummary:
    """What one run did."""

    done: int = 0
    failed: int = 0
    skipped: int = 0
    audio_sec: float = 0.0
    compute_sec: float = 0.0
    interrupted: bool = False

    def add(self, record: dict) -> None:
        """Count one manifest record."""
        if record["status"] == "done":
            self.done += 1
            self.audio_sec += record["audio_sec"]
            self.compute_sec += record["compute_sec"]
        elif record["status"] == "skipped":
            self.skipped += 1
        else:
            self.failed += 1


@dataclass
class AsrStatus:
    """Where the selection stands. Failures are retried, but do not count as remaining."""

    done: int = 0
    pending: int = 0
    failed: int = 0
    remaining_sec: int = 0
    speed: float | None = None

    @property
    def remaining_hours(self) -> float:
        return self.remaining_sec / 3600

    @property
    def eta_hours(self) -> float | None:
        return None if self.speed is None else self.remaining_hours / self.speed


class Engine(Protocol):
    """Speech-to-text. `name` is a key of ENGINES, because the transcript records it.

    An engine may also define `load()`, which the queue calls before it starts the clock.
    """

    name: str

    def transcribe(self, audio: Path) -> list[Segment]: ...


def _require_ffmpeg() -> None:
    if shutil.which("ffmpeg") is None:
        raise EngineUnavailable("ffmpeg is not on PATH")


def _decodes_past(audio: Path, limit_sec: int) -> bool:
    """Whether `audio` runs past `limit_sec`, measured by decoding it and keeping nothing.

    The file is untrusted, so its headers cannot be taken at their word.
    """
    limit_bytes = limit_sec * DECODE_SAMPLE_RATE * 2
    # The format the engines ask ffmpeg for. A file it cannot read ends at 0 bytes, which leaves
    # the engine to report the failure.
    command = ["ffmpeg", "-nostdin", "-v", "quiet", "-i", str(audio)]
    command += ["-f", "s16le", "-ac", "1", "-ar", str(DECODE_SAMPLE_RATE), "-"]
    size = 0
    with subprocess.Popen(command, stdout=subprocess.PIPE) as decoder:
        while chunk := decoder.stdout.read(DECODE_READ_BYTES):
            size += len(chunk)
            if size > limit_bytes:
                decoder.kill()
                return True
    return False


def _refuse_overlong(audio: Path) -> None:
    if _decodes_past(audio, MAX_DECODED_SEC):
        raise ValueError(f"audio decodes to more than {MAX_DECODED_SEC} s")


class ParakeetEngine:
    """The default engine, chosen in ADR 0001."""

    name = "parakeet"
    model = "mlx-community/parakeet-tdt-0.6b-v3"

    def __init__(self) -> None:
        self._loaded = None

    def load(self) -> None:
        if self._loaded is not None:
            return
        _require_ffmpeg()
        try:
            from parakeet_mlx import from_pretrained

            self._loaded = from_pretrained(self.model)
        except Exception as error:
            raise EngineUnavailable(f"cannot load parakeet_mlx: {error}") from error

    def transcribe(self, audio: Path) -> list[Segment]:
        self.load()
        _refuse_overlong(audio)
        result = self._loaded.transcribe(
            audio, chunk_duration=PARAKEET_CHUNK_SEC, overlap_duration=PARAKEET_OVERLAP_SEC
        )
        return [
            Segment(start=sentence.start, end=sentence.end, text=sentence.text)
            for sentence in result.sentences
        ]


class WhisperEngine:
    """The fallback engine. mlx_whisper caches its model between calls."""

    name = "whisper"
    model = "mlx-community/whisper-large-v3-turbo"

    def transcribe(self, audio: Path) -> list[Segment]:
        _require_ffmpeg()
        try:
            import mlx_whisper
        except ImportError as error:
            raise EngineUnavailable(f"cannot load mlx_whisper: {error}") from error
        _refuse_overlong(audio)
        result = mlx_whisper.transcribe(
            str(audio), path_or_hf_repo=self.model, condition_on_previous_text=False
        )
        return [
            Segment(start=segment["start"], end=segment["end"], text=segment["text"])
            for segment in result["segments"]
        ]


ENGINES = {"parakeet": ParakeetEngine, "whisper": WhisperEngine}


class Correction(BaseModel):
    """One rule from registry/asr_corrections.yaml."""

    model_config = ConfigDict(populate_by_name=True)

    from_: str = Field(alias="from", min_length=1)
    to: str
    ignore_case: bool = False


def load_corrections(paths: Paths) -> list[Correction]:
    path = paths.registry / CORRECTIONS_FILE
    if not path.exists():
        return []
    rules = yaml.safe_load(path.read_text(encoding="utf-8")) or []
    return [Correction.model_validate(rule) for rule in rules]


def apply_corrections(text: str, corrections: list[Correction]) -> str:
    """Apply each rule in order, on word boundaries only."""
    for correction in corrections:
        # Lookarounds, because \b fails next to a source that ends in punctuation.
        pattern = rf"(?<!\w){re.escape(correction.from_)}(?!\w)"
        flags = re.IGNORECASE if correction.ignore_case else 0
        text = re.sub(pattern, lambda _, to=correction.to: to, text, flags=flags)
    return text


def audio_file(paths: Paths, episode: Episode) -> Path:
    return paths.cache_audio / f"{episode.id}.audio"


def _checked_audio_url(url: str | None) -> str:
    """Return an enclosure URL, which comes from a feed and is untrusted, if it is allowed."""
    if not url:
        raise ValueError("no audio URL")
    scheme = urlparse(url).scheme
    if scheme not in ALLOWED_AUDIO_SCHEMES:
        raise ValueError(f"unsupported audio URL scheme: {scheme!r}")
    return url


def download_audio(
    client: httpx.Client, episode: Episode, paths: Paths, stop: threading.Event
) -> Path:
    """Stream an enclosure into the cache and return the file. A finished file is reused."""
    url = _checked_audio_url(episode.audio_url)
    target = audio_file(paths, episode)
    if target.exists():
        return target
    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_name(f"{episode.id}.part")
    deadline = time.monotonic() + MAX_DOWNLOAD_SEC
    size = 0
    try:
        headers = {"Accept-Encoding": "identity"}
        with stream(client, url, headers=headers) as response, part.open("wb") as sink:
            encoding = response.headers.get("content-encoding") or "identity"
            if encoding.lower() != "identity":
                raise ValueError(f"unexpected content encoding: {encoding!r}")
            # Raw, so nothing inflates a body before the size check sees it. No chunk size, so a
            # slow stream reaches the stop and size checks on every read.
            for chunk in response.iter_raw():
                if stop.is_set():
                    raise DownloadCancelled(episode.id)
                if time.monotonic() > deadline:
                    raise TimeoutError(f"audio took over {MAX_DOWNLOAD_SEC} s")
                size += len(chunk)
                if size > MAX_AUDIO_BYTES:
                    raise ValueError(f"audio exceeds {MAX_AUDIO_BYTES} bytes")
                sink.write(chunk)
        part.replace(target)
    finally:
        part.unlink(missing_ok=True)
    return target


def _lock_owner(lock: Path) -> int | None:
    """Return the PID in the lock file, or None when the file is missing or garbled."""
    try:
        pid = int(lock.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return None
    return pid if 0 < pid < 2**31 else None


def _process_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True  # It exists, under another user.
    return True


@contextmanager
def run_lock(paths: Paths) -> Iterator[None]:
    """Hold data/cache/asr.lock for one run, reclaiming it from a dead process.

    Raises AsrLocked when a live process holds it.
    """
    lock = paths.cache / LOCK_FILE
    lock.parent.mkdir(parents=True, exist_ok=True)
    # flock makes the check and the claim one step, so two runs cannot both reclaim a stale lock.
    directory = os.open(lock.parent, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        owner = _lock_owner(lock)
        if owner is not None and _process_alive(owner):
            raise AsrLocked(f"pid {owner} holds {lock}")
        atomic_write_text(lock, f"{os.getpid()}\n")
    finally:
        os.close(directory)
    try:
        yield
    finally:
        lock.unlink(missing_ok=True)


def read_manifest(paths: Paths) -> list[dict]:
    """Return the run log, skipping a line torn by a killed run."""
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


def _latest_outcomes(records: list[dict]) -> dict[str, str]:
    return {record["episode_id"]: record["status"] for record in records}


def _log(paths: Paths, episode_id: str, record: dict) -> None:
    stamp = datetime.now(UTC).isoformat(timespec="seconds")
    append_jsonl(paths.manifests / MANIFEST_FILE, {"episode_id": episode_id, **record, "at": stamp})


@contextmanager
def _in_flight(paths: Paths, episode: Episode) -> Iterator[None]:
    """Name the episode on disk while the engine has it.

    Python clears this on anything it survives, Ctrl-C included. Only a death it never sees,
    such as an OOM kill or a Metal abort, leaves the name for the next run to find.
    """
    marker = paths.cache / IN_FLIGHT_FILE
    atomic_write_text(marker, episode.id)
    try:
        yield
    finally:
        marker.unlink(missing_ok=True)


def _blame_crash(paths: Paths, report: Callable[[str], object]) -> None:
    """Log the episode a dead run left in flight, which sends it behind the rest of the queue."""
    marker = paths.cache / IN_FLIGHT_FILE
    if marker.exists():
        episode_id = marker.read_text(encoding="utf-8")
        marker.unlink()  # First, because a crash counted twice costs more than one not counted.
        _log(paths, episode_id, {"status": "failed", "reason": CRASH_REASON})
        report(f"failed {episode_id} {CRASH_REASON}")


def _repeat_killers(records: list[dict]) -> set[str]:
    crashes = Counter(
        record["episode_id"] for record in records if record.get("reason") == CRASH_REASON
    )
    return {episode_id for episode_id, count in crashes.items() if count >= MAX_CRASHES}


def _describe(error: Exception) -> str:
    """Reduce an error to one line. ffmpeg puts the useful part last, so keep the tail."""
    return " ".join(f"{type(error).__name__}: {error}".split())[-MAX_ERROR_CHARS:]


def _corrected(segments: list[Segment], corrections: list[Correction]) -> list[Segment]:
    """Apply corrections, trim the text and drop segments left blank."""
    cleaned = []
    for segment in segments:
        text = apply_corrections(segment.text, corrections).strip()
        if text:
            cleaned.append(segment.model_copy(update={"text": text}))
    return cleaned


def _speech_end(segments: list[Segment]) -> float | None:
    return max((segment.end for segment in segments if segment.end is not None), default=None)


def _feed_seconds(episode: Episode) -> int | None:
    """Return the feed's length. As in kb.selection, an absurd one tells us nothing."""
    duration = episode.duration_sec
    return duration if duration and duration <= MAX_PLAUSIBLE_DURATION_SEC else None


def _rejection(segments: list[Segment], episode: Episode) -> str | None:
    """Say why `segments` cannot stand in for the whole episode, if they cannot.

    Half an episode of normal speech clears the gate's words per second, and a connection that
    drops mid-body can look like a clean end of file, so the gate alone does not catch that.
    """
    duration = _feed_seconds(episode)
    passed, reason = passes_gate(segments, duration)
    if not passed:
        return f"gate: {reason}"
    end = _speech_end(segments)
    if duration and end is not None and end < duration * MIN_SPEECH_COVERAGE:
        return f"truncated: speech ends at {end:.0f}s of {duration}s"
    return None


def _transcribe(
    engine: Engine, episode: Episode, audio: Path, corrections: list[Correction], paths: Paths
) -> dict:
    """Transcribe one file, store the transcript and return its manifest record."""
    started = time.perf_counter()
    heard = engine.transcribe(audio)
    compute_sec = time.perf_counter() - started

    segments = _corrected(heard, corrections)
    if not segments:
        return {"status": "failed", "reason": "empty: the engine returned no text"}
    rejection = _rejection(segments, episode)
    if rejection:
        return {"status": "failed", "reason": rejection}

    model = ENGINES[engine.name].model
    transcript = Transcript(
        episode_id=episode.id,
        source=f"asr-{engine.name}",
        engine=model,
        source_url=episode.audio_url,
        fetched_at=datetime.now(UTC),
        segments=segments,
    )
    if not write_new_model(transcript_path(paths, episode), transcript):
        return ALREADY_TRANSCRIBED

    # The audio itself is better evidence of its length than the feed, when there is timing.
    audio_sec = _speech_end(segments) or episode.duration_sec or 0
    return {
        "status": "done",
        "engine": model,
        "audio_sec": round(audio_sec, 3),
        "compute_sec": round(compute_sec, 3),
        "speed": round(audio_sec / max(compute_sec, 0.001), 1),
    }


def _await_download(download: Future[Path]) -> Path:
    """Wait in steps, because a signal that lands just as a wait begins does not end it.

    `download_audio` keeps its own time limit, but only between reads. This one covers a server
    that drips its headers, which holds that thread in a read for as long as the server likes.
    """
    deadline = time.monotonic() + MAX_DOWNLOAD_SEC
    while not wait([download], timeout=CTRL_C_CHECK_SEC).done:
        if time.monotonic() > deadline:
            raise TimeoutError(f"no audio after {MAX_DOWNLOAD_SEC} s")
    return download.result()


def _attempt(
    engine: Engine,
    episode: Episode,
    download: Future[Path],
    corrections: list[Correction],
    paths: Paths,
) -> dict:
    """Process one episode and return its manifest record. Only a broken engine raises."""
    stage = "download"
    try:
        audio = _await_download(download)
        if has_transcript(paths, episode):
            return ALREADY_TRANSCRIBED
        stage = "decode"
        if hasattr(engine, "load"):
            engine.load()  # A one-off cost, and no fault of this episode's if it fails.
        with _in_flight(paths, episode):
            return _transcribe(engine, episode, audio, corrections, paths)
    except EngineUnavailable:
        raise
    except Exception as error:
        return {"status": "failed", "reason": f"{stage}: {_describe(error)}"}


def _unfinished(
    episodes: Iterable[Episode], paths: Paths, summary: AsrSummary, given_up: Collection[str]
) -> Iterator[Episode]:
    """Yield episodes with no transcript, leaving out those in `given_up`.

    This runs as the queue advances, so a transcript that `kb transcripts fetch` writes during
    a long run is seen before any audio is downloaded for it. One that lands later is caught by
    `_attempt` before the engine starts, or by the write that follows it.
    """
    for episode in episodes:
        if episode.id in given_up or has_transcript(paths, episode):
            summary.skipped += 1
        else:
            yield episode


def _in_background(fetch: Callable[[Episode], Path], episode: Episode) -> Future[Path]:
    """Run `fetch` on a daemon thread.

    Not a ThreadPoolExecutor, whose threads Python joins at exit even after a shutdown that does
    not wait. A thread held in a read would then hold up Ctrl-C with it.
    """
    download: Future[Path] = Future()

    def work() -> None:
        try:
            download.set_result(fetch(episode))
        except Exception as error:
            download.set_exception(error)

    threading.Thread(target=work, name="asr-download", daemon=True).start()
    return download


def _with_downloads(
    episodes: Iterable[Episode],
    fetch: Callable[[Episode], Path],
    prefetch: int,
    started: list[Future[Path]],
) -> Iterator[tuple[Episode, Future[Path]]]:
    """Yield each episode with its download, in order, keeping `prefetch` more under way.

    Each download also goes in `started`, for the shutdown to wait on.
    """
    window: deque[tuple[Episode, Future[Path]]] = deque()
    for episode in episodes:
        started.append(_in_background(fetch, episode))
        window.append((episode, started[-1]))
        if len(window) > prefetch:
            yield window.popleft()
    while window:
        yield window.popleft()


def _report_line(episode: Episode, record: dict) -> str:
    if record["status"] == "done":
        return f"done {episode.id} {record['audio_sec']:.0f}s {record['speed']:.1f}x"
    return f"{record['status']} {episode.id} {record['reason']}"


def run_queue(
    engine: Engine,
    episodes: list[Episode],
    paths: Paths,
    prefetch: int = 3,
    keep_audio: bool = False,
    limit: int | None = None,
    report: Callable[[str], object] = lambda _: None,
) -> AsrSummary:
    """Transcribe `episodes` in order, and return what happened.

    Finished episodes are skipped and `limit` counts only the rest. Past failures are retried
    last, so that a limit cannot stick on them. An episode that has killed the run twice is
    skipped until its crash lines leave the manifest. Ctrl-C ends the run with `interrupted`
    set, and any download that finished stays cached for the next run.

    Raises AsrLocked if another run is active, and EngineUnavailable if the engine cannot run.
    """
    corrections = load_corrections(paths)
    summary = AsrSummary()
    stop = threading.Event()
    started: list[Future[Path]] = []

    with run_lock(paths), make_client() as client:
        fetch = partial(download_audio, client, paths=paths, stop=stop)
        try:
            # Holding the lock proves these belong to a run that died.
            for abandoned in paths.cache_audio.glob("*.part"):
                abandoned.unlink(missing_ok=True)

            _blame_crash(paths, report)

            records = read_manifest(paths)
            outcomes = _latest_outcomes(records)
            ordered = sorted(episodes, key=lambda episode: outcomes.get(episode.id) == "failed")
            todo = islice(_unfinished(ordered, paths, summary, _repeat_killers(records)), limit)
            for episode, download in _with_downloads(todo, fetch, prefetch, started):
                record = _attempt(engine, episode, download, corrections, paths)
                _log(paths, episode.id, record)
                summary.add(record)
                # Failed audio goes either way, or a retry would reuse the same bad file.
                if not keep_audio or record["status"] == "failed":
                    audio_file(paths, episode).unlink(missing_ok=True)
                report(_report_line(episode, record))
        except KeyboardInterrupt:
            summary.interrupted = True
        finally:
            stop.set()
            # A download sees the stop at its next read and cleans up after itself. One stuck in
            # a read is not worth waiting for: it dies with the process, and the next run clears
            # whatever it left. Ctrl-C again here must not undo the clean finish.
            with suppress(KeyboardInterrupt):
                wait(started, timeout=SHUTDOWN_GRACE_SEC)
    return summary


def load_queue(paths: Paths, shows: Collection[str] | None = None) -> list[Episode]:
    """Return the selected episodes in selection order, with details from the catalog."""
    catalogued, _ = load_catalog(load_shows(paths), paths)
    catalog = {episode.id: episode for episode in catalogued}
    selected = dict.fromkeys(record["episode_id"] for record in read_jsonl_dicts(paths.selection))
    queue = [catalog[episode_id] for episode_id in selected if episode_id in catalog]
    return [episode for episode in queue if not shows or episode.show_id in shows]


def queue_status(paths: Paths) -> AsrStatus:
    records = read_manifest(paths)
    outcomes = _latest_outcomes(records)
    status = AsrStatus()
    for episode in load_queue(paths):
        if has_transcript(paths, episode):
            status.done += 1
        elif outcomes.get(episode.id) == "failed":
            status.failed += 1
        else:
            status.pending += 1
            status.remaining_sec += estimated_seconds(episode.duration_sec)

    # Weighted by audio, so one short episode cannot skew the estimate.
    runs = [record for record in records if record["status"] == "done"]
    compute_sec = sum(record["compute_sec"] for record in runs)
    if compute_sec:
        status.speed = sum(record["audio_sec"] for record in runs) / compute_sec
    return status
