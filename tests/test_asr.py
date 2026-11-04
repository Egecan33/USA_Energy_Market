"""Tests for local speech-to-text. A fake engine stands in for every model."""

import _thread
import contextlib
import fcntl
import gzip
import os
import shutil
import signal
import subprocess
import sys
import threading
import time
import tracemalloc
import types
import wave
from datetime import UTC, date, datetime
from pathlib import Path

import httpx
import pytest
import respx
from typer.testing import CliRunner

from kb import asr, http
from kb.commands import asr as asr_commands
from kb.config import get_paths
from kb.corrections import fingerprint, load_corrections
from kb.feeds import MAX_ID_CHARS
from kb.http import make_client
from kb.io import (
    append_jsonl,
    read_jsonl_dicts,
    read_model,
    write_jsonl,
    write_model,
    write_new_model,
)
from kb.models import Episode, Segment, Transcript
from kb.selection import SelectionRow

CDN = "https://cdn.example.com"


def speech(seconds: float) -> list[Segment]:
    """A transcript this long, at a pace the quality gate accepts."""
    return [Segment(start=0.0, end=seconds, text=" ".join(["power"] * int(seconds)))]


SPEECH = speech(600.0)  # As long as `make_episode` says its episode is.


@pytest.fixture
def paths(tmp_path, monkeypatch):
    monkeypatch.setenv("KB_ROOT", str(tmp_path))
    monkeypatch.setattr("kb.http.MIN_HOST_INTERVAL_SEC", 0)
    return get_paths()


@pytest.fixture
def router():
    with respx.mock(assert_all_called=False) as mock:
        yield mock


def make_episode(slug: str, show: str = "volts", url: str | None = None, duration=600) -> Episode:
    return Episode(
        id=f"{show}-2024-05-22-{slug}",
        show_id=show,
        guid=slug,
        title=slug,
        date=date(2024, 5, 22),
        duration_sec=duration,
        audio_url=url or f"{CDN}/{slug}.mp3",
    )


def episode_with_id_of(length: int) -> Episode:
    """`slugify` caps words, not letters, so one long word in a title makes a long permanent ID."""
    episode = make_episode("x" * (length - len(make_episode("").id)))
    assert len(episode.id) == length
    return episode


def download(episode: Episode, paths, stop: threading.Event | None = None) -> Path:
    with make_client() as client:
        return asr.download_audio(client, episode, paths, stop or threading.Event())


def cached_files(paths) -> list[str]:
    return sorted(path.name for path in paths.cache_audio.glob("*"))


class FakeEngine:
    """Stands in for a model. `script` maps an episode ID to segments or an exception."""

    name = "parakeet"
    model = "fake/model"

    def __init__(self, script: dict | None = None) -> None:
        self.script = script or {}
        self.seen: list[str] = []

    def transcribe(self, audio: Path) -> list[Segment]:
        self.seen.append(audio.stem)
        outcome = self.script.get(audio.stem, SPEECH)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


def serve(router, *episodes: Episode, body: bytes = b"audio") -> None:
    for episode in episodes:
        router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=body))


def run(paths, engine, *episodes: Episode, prefetch: int = 2, keep_audio: bool = False, **kwargs):
    return asr.run_queue(engine, list(episodes), paths, prefetch, keep_audio, **kwargs)


def cached_audio(paths, episode: Episode, body: bytes = b"audio") -> Path:
    """Place finished audio in the cache, so a run needs no download."""
    audio = paths.cache_audio / f"{episode.id}.audio"
    audio.parent.mkdir(parents=True, exist_ok=True)
    audio.write_bytes(body)
    return audio


def manifest(paths) -> list[dict]:
    return read_jsonl_dicts(paths.manifests / "asr.jsonl")


def transcript_path(paths, episode: Episode) -> Path:
    return paths.transcripts / episode.show_id / f"{episode.id}.json"


def transcript_of(paths, episode: Episode) -> Transcript:
    return read_model(transcript_path(paths, episode), Transcript)


def transcript_files(paths) -> list[str]:
    """Every file under data/transcripts, so a stray temp file shows up too."""
    return sorted(path.name for path in paths.transcripts.rglob("*") if path.is_file())


def lock_file(paths) -> Path:
    return paths.cache / "asr.lock"


def hold_lock(paths, pid: int | str) -> Path:
    lock = lock_file(paths)
    lock.parent.mkdir(parents=True, exist_ok=True)
    lock.write_text(str(pid))
    return lock


def dead_pid() -> int:
    process = subprocess.Popen([sys.executable, "-c", ""])
    process.wait()
    return process.pid


def wait_until(condition, timeout: float = 5.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if condition():
            return True
        time.sleep(0.002)
    return condition()


# Downloads


@pytest.mark.parametrize(
    "url",
    [
        "file:///etc/passwd",
        "ftp://example.com/episode.mp3",
        "data:audio/mpeg;base64,AAAA",
        "javascript:alert(1)",
        "/relative/episode.mp3",
    ],
)
def test_download_refuses_schemes_other_than_http_and_https(paths, router, url):
    with pytest.raises(ValueError, match="scheme"):
        download(make_episode("a", url=url), paths)
    assert router.calls.call_count == 0
    assert cached_files(paths) == []


def test_download_refuses_an_episode_with_no_audio_url(paths, router):
    episode = make_episode("a").model_copy(update={"audio_url": None})
    with pytest.raises(ValueError, match="no audio URL"):
        download(episode, paths)
    assert router.calls.call_count == 0


@pytest.mark.parametrize(
    "url",
    ["http://cdn.example.com/a.mp3", "https://cdn.example.com/a.mp3", "HTTPS://cdn.example.com/a"],
)
def test_download_accepts_http_and_https(paths, router, url):
    router.route(host="cdn.example.com").mock(return_value=httpx.Response(200, content=b"audio"))
    assert download(make_episode("a", url=url), paths).read_bytes() == b"audio"


def test_download_streams_to_a_part_file_then_renames(paths, router):
    episode = make_episode("a")
    seen_mid_stream = []

    def body():
        yield b"first"
        seen_mid_stream.append(cached_files(paths))
        yield b"second"

    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=body()))
    audio = download(episode, paths)

    assert audio.read_bytes() == b"firstsecond"
    assert seen_mid_stream == [[f"{episode.id}.part"]]
    assert cached_files(paths) == [audio.name]


def test_download_over_the_cap_fails_and_leaves_nothing(paths, router, monkeypatch):
    monkeypatch.setattr(asr, "MAX_AUDIO_BYTES", 10)
    episode = make_episode("a")
    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=b"x" * 11))
    with pytest.raises(ValueError, match="exceeds"):
        download(episode, paths)
    assert cached_files(paths) == []


def test_download_at_the_cap_succeeds(paths, router, monkeypatch):
    monkeypatch.setattr(asr, "MAX_AUDIO_BYTES", 10)
    episode = make_episode("a")
    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=b"x" * 10))
    assert download(episode, paths).stat().st_size == 10


def test_download_asks_for_the_file_as_it_is(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    download(episode, paths)
    assert router.calls.last.request.headers["accept-encoding"] == "identity"


def test_download_never_inflates_a_stacked_encoding_in_memory(paths, router):
    episode = make_episode("a")
    inflated = 32 * 1024 * 1024
    tiny = gzip.compress(gzip.compress(bytes(inflated)))
    assert len(tiny) < 16 * 1024
    router.get(episode.audio_url).mock(
        return_value=httpx.Response(
            200, headers={"Content-Encoding": "gzip, gzip"}, content=iter([tiny])
        )
    )

    tracemalloc.start()
    try:
        with contextlib.suppress(ValueError):
            download(episode, paths)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    assert peak < inflated / 4


@pytest.mark.parametrize("encoding", ["gzip", "gzip, gzip", "br", "GZIP"])
def test_download_refuses_a_compressed_body_and_leaves_nothing(paths, router, encoding):
    episode = make_episode("a")
    router.get(episode.audio_url).mock(
        return_value=httpx.Response(
            200, headers={"Content-Encoding": encoding}, content=iter([b"compressed"])
        )
    )
    with pytest.raises(ValueError, match="content encoding"):
        download(episode, paths)
    assert cached_files(paths) == []


def test_download_accepts_a_body_marked_as_not_encoded(paths, router):
    episode = make_episode("a")
    router.get(episode.audio_url).mock(
        return_value=httpx.Response(
            200, headers={"Content-Encoding": "identity"}, content=iter([b"audio"])
        )
    )
    assert download(episode, paths).read_bytes() == b"audio"


def test_a_compressed_enclosure_is_logged_and_the_queue_continues(paths, router):
    bad, good = make_episode("a"), make_episode("b")
    router.get(bad.audio_url).mock(
        return_value=httpx.Response(
            200, headers={"Content-Encoding": "gzip, gzip"}, content=iter([b"compressed"])
        )
    )
    serve(router, good)

    summary = run(paths, FakeEngine(), bad, good)

    assert (summary.done, summary.failed) == (1, 1)
    assert "content encoding" in manifest(paths)[0]["reason"]


def test_download_http_error_leaves_nothing(paths, router):
    episode = make_episode("a")
    router.get(episode.audio_url).mock(return_value=httpx.Response(404))
    with pytest.raises(httpx.HTTPStatusError):
        download(episode, paths)
    assert cached_files(paths) == []


def test_download_broken_stream_leaves_nothing(paths, router):
    episode = make_episode("a")

    def body():
        yield b"partial"
        raise httpx.ReadError("connection reset")

    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=body()))
    with pytest.raises(httpx.ReadError):
        download(episode, paths)
    assert cached_files(paths) == []


def test_download_replaces_a_part_file_left_by_a_killed_run(paths, router):
    episode = make_episode("a")
    paths.cache_audio.mkdir(parents=True)
    (paths.cache_audio / f"{episode.id}.part").write_bytes(b"stale bytes from a killed run")
    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=b"fresh"))
    assert download(episode, paths).read_bytes() == b"fresh"


def test_download_reuses_finished_audio_without_a_request(paths, router):
    episode = make_episode("a")
    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=b"audio"))
    first = download(episode, paths)
    second = download(episode, paths)
    assert second == first
    assert router.calls.call_count == 1


def test_download_stops_when_cancelled(paths, router):
    episode = make_episode("a")
    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=b"audio"))
    stop = threading.Event()
    stop.set()
    with pytest.raises(asr.DownloadCancelled):
        download(episode, paths, stop)
    assert cached_files(paths) == []


def test_download_notices_a_stop_without_waiting_to_fill_a_buffer(paths, router):
    episode = make_episode("a")
    stop = threading.Event()
    read_past_the_stop = []

    def body():
        yield b"first"
        stop.set()
        yield b"second"
        read_past_the_stop.append(True)
        yield b"third"

    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=body()))
    with pytest.raises(asr.DownloadCancelled):
        download(episode, paths, stop)
    assert read_past_the_stop == []
    assert cached_files(paths) == []


def test_download_stops_at_its_time_limit_and_leaves_nothing(paths, router, monkeypatch):
    monkeypatch.setattr(asr, "MAX_DOWNLOAD_SEC", 0.05)
    episode = make_episode("a")
    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=endless_body()))

    with pytest.raises(TimeoutError):
        download(episode, paths)

    assert cached_files(paths) == []


def test_http_stream_spaces_out_requests_to_one_host(router, monkeypatch):
    monkeypatch.setattr("kb.http.MIN_HOST_INTERVAL_SEC", 0.05)
    url = "https://spaced.example.com/a"
    router.get(url).mock(return_value=httpx.Response(200))
    started = time.monotonic()
    with make_client() as client:
        for _ in range(3):
            with http.stream(client, url):
                pass
    assert time.monotonic() - started >= 0.1


def test_http_stream_raises_for_error_statuses(router):
    url = "https://errors.example.com/a"
    router.get(url).mock(return_value=httpx.Response(503))
    with make_client() as client, pytest.raises(httpx.HTTPStatusError):  # noqa: SIM117
        with http.stream(client, url):
            pass


def test_http_stream_counts_a_bare_304_as_an_error(router):
    url = "https://errors.example.com/a"
    router.get(url).mock(return_value=httpx.Response(304))
    with make_client() as client, pytest.raises(httpx.HTTPStatusError):  # noqa: SIM117
        with http.stream(client, url):
            pass


def test_download_never_reads_the_body_of_a_redirect(paths, router):
    pulled = []

    def body():
        pulled.append(1)
        yield b"x"

    episode = make_episode("a")
    final = f"{CDN}/final.mp3"
    moved = httpx.Response(302, headers={"location": final}, content=body())
    router.get(episode.audio_url).mock(return_value=moved)
    router.get(final).mock(return_value=httpx.Response(200, content=b"audio"))

    assert download(episode, paths).read_bytes() == b"audio"
    assert pulled == []


# Engines


def sentence(start: float, end: float, text: str) -> types.SimpleNamespace:
    """Mirror parakeet_mlx.AlignedSentence."""
    return types.SimpleNamespace(
        text=text, tokens=[], start=start, end=end, duration=end - start, confidence=0.9
    )


@pytest.fixture
def ffmpeg(tmp_path, monkeypatch):
    """Put a stand-in ffmpeg on PATH, and return the function that sets what it does."""
    folder = tmp_path / "bin"
    folder.mkdir()
    tool = folder / "ffmpeg"

    def behave(script: str = "exit 0") -> None:
        tool.write_text(f"#!/bin/sh\n{script}\n")
        tool.chmod(0o755)

    behave()
    monkeypatch.setenv("PATH", f"{folder}{os.pathsep}{os.environ['PATH']}")
    return behave


@pytest.fixture
def parakeet(monkeypatch, ffmpeg):
    """A stand-in parakeet_mlx module that records how it is used."""
    calls = types.SimpleNamespace(loads=[], transcribes=[])

    class Model:
        def transcribe(self, path, **options):
            calls.transcribes.append((path, options))
            sentences = [sentence(0.5, 2.0, " Hello."), sentence(2.0, 3.5, " Goodbye.")]
            return types.SimpleNamespace(text="Hello. Goodbye.", sentences=sentences)

    def from_pretrained(model_name):
        calls.loads.append(model_name)
        return Model()

    monkeypatch.setitem(
        sys.modules, "parakeet_mlx", types.SimpleNamespace(from_pretrained=from_pretrained)
    )
    return calls


def test_importing_the_commands_loads_no_model_library():
    code = (
        "import sys, kb.commands.asr\n"
        "sys.exit(any(name in sys.modules for name in ('mlx', 'parakeet_mlx', 'mlx_whisper')))"
    )
    assert subprocess.run([sys.executable, "-c", code]).returncode == 0


def test_parakeet_engine_returns_one_segment_per_sentence(parakeet):
    segments = asr.ParakeetEngine().transcribe(Path("episode.audio"))
    assert [(s.start, s.end, s.text.strip()) for s in segments] == [
        (0.5, 2.0, "Hello."),
        (2.0, 3.5, "Goodbye."),
    ]


def test_parakeet_engine_loads_the_chosen_model_once_across_episodes(parakeet):
    engine = asr.ParakeetEngine()
    assert parakeet.loads == []
    engine.transcribe(Path("one.audio"))
    engine.transcribe(Path("two.audio"))
    assert parakeet.loads == ["mlx-community/parakeet-tdt-0.6b-v3"]


def test_parakeet_engine_loading_ahead_of_time_does_not_load_twice(parakeet):
    engine = asr.ParakeetEngine()
    engine.load()
    engine.transcribe(Path("one.audio"))
    assert parakeet.loads == ["mlx-community/parakeet-tdt-0.6b-v3"]


def test_parakeet_engine_chunks_long_audio_with_overlap(parakeet):
    asr.ParakeetEngine().transcribe(Path("one.audio"))
    assert parakeet.transcribes == [
        (Path("one.audio"), {"chunk_duration": 120.0, "overlap_duration": 15.0})
    ]


def test_whisper_engine_uses_the_chosen_model_without_carrying_text_forward(monkeypatch, ffmpeg):
    calls = []

    def transcribe(path, **options):
        calls.append((path, options))
        return {
            "text": " Hello.",
            "segments": [{"id": 0, "seek": 0, "start": 0.0, "end": 2.0, "text": " Hello."}],
            "language": "en",
        }

    monkeypatch.setitem(sys.modules, "mlx_whisper", types.SimpleNamespace(transcribe=transcribe))

    segments = asr.WhisperEngine().transcribe(Path("one.audio"))

    assert [(s.start, s.end, s.text.strip()) for s in segments] == [(0.0, 2.0, "Hello.")]
    assert calls == [
        (
            "one.audio",
            {
                "path_or_hf_repo": "mlx-community/whisper-large-v3-turbo",
                "condition_on_previous_text": False,
            },
        )
    ]


@pytest.mark.parametrize(
    ("engine", "module"),
    [(asr.ParakeetEngine, "parakeet_mlx"), (asr.WhisperEngine, "mlx_whisper")],
)
def test_a_missing_library_makes_the_engine_unavailable(monkeypatch, ffmpeg, engine, module):
    monkeypatch.setitem(sys.modules, module, None)
    with pytest.raises(asr.EngineUnavailable, match=module):
        engine().transcribe(Path("one.audio"))


def test_a_model_that_will_not_load_makes_the_engine_unavailable(monkeypatch, ffmpeg):
    def from_pretrained(_):
        raise OSError("no such model")

    monkeypatch.setitem(
        sys.modules, "parakeet_mlx", types.SimpleNamespace(from_pretrained=from_pretrained)
    )
    with pytest.raises(asr.EngineUnavailable, match="no such model"):
        asr.ParakeetEngine().transcribe(Path("one.audio"))


@pytest.mark.parametrize("engine", [asr.ParakeetEngine, asr.WhisperEngine])
def test_missing_ffmpeg_makes_the_engine_unavailable(monkeypatch, parakeet, engine):
    monkeypatch.setitem(sys.modules, "mlx_whisper", types.SimpleNamespace())
    monkeypatch.setattr("kb.asr.shutil.which", lambda _: None)
    with pytest.raises(asr.EngineUnavailable, match="ffmpeg"):
        engine().transcribe(Path("one.audio"))


DECODED_BYTES_PER_SEC = 16_000 * 2  # What both engines load: 16 kHz mono, 16 bits a sample.


def test_parakeet_refuses_audio_too_long_to_hold_in_memory(parakeet, ffmpeg, monkeypatch):
    monkeypatch.setattr(asr, "MAX_DECODED_SEC", 1)
    ffmpeg("exec cat /dev/zero")

    with pytest.raises(ValueError, match="decodes to more than 1 s"):
        asr.ParakeetEngine().transcribe(Path("bomb.audio"))

    assert parakeet.transcribes == []


def test_whisper_refuses_audio_too_long_to_hold_in_memory(ffmpeg, monkeypatch):
    calls = []

    def transcribe(*_, **__):
        calls.append(1)

    monkeypatch.setitem(sys.modules, "mlx_whisper", types.SimpleNamespace(transcribe=transcribe))
    monkeypatch.setattr(asr, "MAX_DECODED_SEC", 1)
    ffmpeg("exec cat /dev/zero")

    with pytest.raises(ValueError, match="decodes to more than 1 s"):
        asr.WhisperEngine().transcribe(Path("bomb.audio"))

    assert calls == []


@pytest.mark.parametrize(
    ("decoded_bytes", "too_long"),
    [(0, False), (DECODED_BYTES_PER_SEC, False), (DECODED_BYTES_PER_SEC + 2, True)],
)
def test_the_length_limit_is_measured_in_decoded_audio(ffmpeg, decoded_bytes, too_long):
    ffmpeg(f"head -c {decoded_bytes} /dev/zero")
    assert asr._decodes_past(Path("any.audio"), 1) is too_long


def test_a_decode_bomb_is_logged_like_any_decode_failure(
    paths, router, parakeet, ffmpeg, monkeypatch
):
    bomb = make_episode("a")
    serve(router, bomb)
    monkeypatch.setattr(asr, "MAX_DECODED_SEC", 1)
    ffmpeg("exec cat /dev/zero")

    summary = run(paths, asr.ParakeetEngine(), bomb)

    assert summary.failed == 1
    assert parakeet.transcribes == []
    assert manifest(paths)[0]["reason"].startswith("decode: ValueError: audio decodes to more")


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="needs a real ffmpeg")
@pytest.mark.parametrize(("limit", "too_long"), [(1, True), (3, False)])
def test_real_ffmpeg_measures_a_file_by_decoding_it(tmp_path, limit, too_long):
    audio = tmp_path / "two_seconds.audio"
    with wave.open(str(audio), "wb") as sink:
        sink.setnchannels(1)
        sink.setsampwidth(2)
        sink.setframerate(8_000)
        sink.writeframes(bytes(2 * 8_000 * 2))

    assert asr._decodes_past(audio, limit) is too_long


# Queue


def publisher_transcript(episode: Episode) -> Transcript:
    return Transcript(
        episode_id=episode.id,
        source="publisher-rss",
        fetched_at=datetime(2026, 1, 1, tzinfo=UTC),
        segments=[Segment(text="Publisher text.")],
    )


def test_queue_runs_episodes_in_the_order_given(paths, router):
    episodes = [make_episode(slug) for slug in "cab"]
    serve(router, *episodes)
    engine = FakeEngine()

    summary = run(paths, engine, *episodes)

    assert engine.seen == [episode.id for episode in episodes]
    assert (summary.done, summary.failed, summary.skipped) == (3, 0, 0)


def test_queue_gives_the_engine_the_downloaded_audio(paths, router):
    episode = make_episode("a")
    serve(router, episode, body=b"the real bytes")
    heard = []

    class Listening(FakeEngine):
        def transcribe(self, audio):
            heard.append(audio.read_bytes())
            return super().transcribe(audio)

    run(paths, Listening(), episode)
    assert heard == [b"the real bytes"]


@pytest.mark.parametrize(
    ("name", "source", "model"),
    [
        ("parakeet", "asr-parakeet", "mlx-community/parakeet-tdt-0.6b-v3"),
        ("whisper", "asr-whisper", "mlx-community/whisper-large-v3-turbo"),
    ],
)
def test_transcript_records_the_engine_that_made_it(paths, router, name, source, model):
    episode = make_episode("a")
    serve(router, episode)
    engine = FakeEngine()
    engine.name = name

    run(paths, engine, episode)

    transcript = transcript_of(paths, episode)
    assert (transcript.source, transcript.engine) == (source, model)


def test_transcript_keeps_the_episode_identity_and_timing(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode)

    transcript = transcript_of(paths, episode)
    assert transcript.episode_id == episode.id
    assert transcript.source_url == episode.audio_url
    assert transcript.fetched_at.tzinfo is not None
    assert transcript.segments == SPEECH


def test_queue_applies_corrections_to_every_segment(paths, router):
    paths.registry.mkdir()
    (paths.registry / "asr_corrections.yaml").write_text('- {from: "Erkot", to: "ERCOT"}\n')
    episode = make_episode("a", duration=2)
    serve(router, episode)
    said = [
        Segment(start=0.0, end=1.0, text="Erkot rose."),
        Segment(start=1.0, end=2.0, text="Erkot fell."),
    ]

    run(paths, FakeEngine({episode.id: said}), episode)

    texts = [segment.text for segment in transcript_of(paths, episode).segments]
    assert texts == ["ERCOT rose.", "ERCOT fell."]


def test_the_transcript_records_the_rules_it_went_through(paths, router):
    paths.registry.mkdir()
    (paths.registry / "asr_corrections.yaml").write_text('- {from: "Erkot", to: "ERCOT"}\n')
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode)

    assert transcript_of(paths, episode).corrections == fingerprint(load_corrections(paths))


def test_with_no_rules_the_transcript_records_none(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode)

    assert transcript_of(paths, episode).corrections is None


def test_queue_trims_segment_text_and_drops_blank_segments(paths, router):
    episode = make_episode("a", duration=3)
    serve(router, episode)
    said = [
        Segment(start=0.0, end=1.0, text=" Hello. "),
        Segment(start=1.0, end=2.0, text="   "),
        Segment(start=2.0, end=3.0, text=" Goodbye."),
    ]

    run(paths, FakeEngine({episode.id: said}), episode)

    texts = [segment.text for segment in transcript_of(paths, episode).segments]
    assert texts == ["Hello.", "Goodbye."]


def test_the_queue_and_the_transcripts_module_agree_on_where_transcripts_live(paths, router):
    store = pytest.importorskip("kb.transcripts.store")
    mine, theirs = make_episode("a"), make_episode("b")
    serve(router, mine)
    store.save_transcript(paths, theirs, publisher_transcript(theirs))
    engine = FakeEngine()

    run(paths, engine, mine, theirs)

    assert engine.seen == [mine.id]
    assert store.has_transcript(paths, mine)


def test_queue_skips_an_episode_that_already_has_a_transcript(paths, router):
    finished, fresh = make_episode("a"), make_episode("b")
    serve(router, fresh)
    write_model(transcript_path(paths, finished), publisher_transcript(finished))
    before = transcript_path(paths, finished).read_bytes()
    engine = FakeEngine()

    summary = run(paths, engine, finished, fresh)

    assert engine.seen == [fresh.id]
    assert (summary.done, summary.skipped) == (1, 1)
    assert router.calls.call_count == 1
    assert transcript_path(paths, finished).read_bytes() == before


def test_a_publisher_transcript_that_appears_mid_run_is_not_replaced(paths, router):
    first, second, third = (make_episode(slug) for slug in "abc")
    serve(router, first, second, third)

    class RacedByTranscriptsFetch(FakeEngine):
        def transcribe(self, audio):
            if audio.stem == first.id:
                write_model(transcript_path(paths, third), publisher_transcript(third))
            return super().transcribe(audio)

    engine = RacedByTranscriptsFetch()
    run(paths, engine, first, second, third, prefetch=1)

    assert engine.seen == [first.id, second.id]
    assert transcript_of(paths, third).source == "publisher-rss"


def test_a_publisher_transcript_landing_inside_the_window_is_kept_and_costs_no_compute(
    paths, router
):
    store = pytest.importorskip("kb.transcripts.store")
    first, second, third = (make_episode(slug) for slug in "abc")
    serve(router, first, second, third)

    class RacedByTranscriptsFetch(FakeEngine):
        def transcribe(self, audio):
            if audio.stem == first.id:
                store.save_transcript(paths, second, publisher_transcript(second))
            return super().transcribe(audio)

    engine = RacedByTranscriptsFetch()
    summary = run(paths, engine, first, second, third, prefetch=3)

    assert engine.seen == [first.id, third.id]
    assert (summary.done, summary.failed, summary.skipped) == (2, 0, 1)
    assert transcript_of(paths, second).source == "publisher-rss"
    assert cached_files(paths) == []


def test_a_publisher_transcript_landing_during_transcription_is_kept(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    class RacedByTranscriptsFetch(FakeEngine):
        def transcribe(self, audio):
            write_model(transcript_path(paths, episode), publisher_transcript(episode))
            return super().transcribe(audio)

    summary = run(paths, RacedByTranscriptsFetch(), episode)

    assert (summary.done, summary.failed, summary.skipped) == (0, 0, 1)
    assert transcript_of(paths, episode).source == "publisher-rss"
    assert transcript_files(paths) == [f"{episode.id}.json"]
    assert manifest(paths)[0]["status"] == "skipped"
    assert cached_files(paths) == []


def test_write_new_model_refuses_to_replace_a_file(tmp_path):
    path = tmp_path / "show" / "episode.json"
    first, second = make_episode("a"), make_episode("b")

    assert write_new_model(path, first) is True
    assert write_new_model(path, second) is False

    assert read_model(path, Episode) == first
    assert [entry.name for entry in path.parent.iterdir()] == [path.name]


def test_limit_counts_only_episodes_that_still_need_work(paths, router):
    finished, second, third = (make_episode(slug) for slug in "abc")
    serve(router, second, third)
    write_model(transcript_path(paths, finished), publisher_transcript(finished))
    engine = FakeEngine()

    summary = run(paths, engine, finished, second, third, limit=1)

    assert engine.seen == [second.id]
    assert summary.done == 1
    assert router.calls.call_count == 1


# Failures


def test_download_failure_is_logged_and_the_queue_continues(paths, router):
    bad, good = make_episode("a"), make_episode("b")
    router.get(bad.audio_url).mock(return_value=httpx.Response(404))
    serve(router, good)
    engine = FakeEngine()

    summary = run(paths, engine, bad, good)

    assert (summary.done, summary.failed) == (1, 1)
    assert engine.seen == [good.id]
    assert transcript_files(paths) == [f"{good.id}.json"]
    failure = manifest(paths)[0]
    assert (failure["episode_id"], failure["status"]) == (bad.id, "failed")
    assert failure["reason"].startswith("download")
    assert "404" in failure["reason"]


def test_enclosure_with_a_forbidden_scheme_is_logged_and_never_fetched(paths, router):
    bad = make_episode("a", url="file:///etc/passwd")
    engine = FakeEngine()

    summary = run(paths, engine, bad)

    assert summary.failed == 1
    assert engine.seen == []
    assert router.calls.call_count == 0
    assert "scheme" in manifest(paths)[0]["reason"]


def test_decode_failure_is_logged_and_the_queue_continues(paths, router):
    bad, good = make_episode("a"), make_episode("b")
    serve(router, bad, good)
    engine = FakeEngine({bad.id: RuntimeError("Failed to load audio: moov atom not found")})

    summary = run(paths, engine, bad, good)

    assert (summary.done, summary.failed) == (1, 1)
    assert transcript_files(paths) == [f"{good.id}.json"]
    reason = manifest(paths)[0]["reason"]
    assert reason.startswith("decode")
    assert "moov atom not found" in reason


@pytest.mark.parametrize("said", [[], [Segment(start=0.0, end=1.0, text="   ")]])
def test_empty_result_is_logged_and_writes_no_transcript(paths, router, said):
    episode = make_episode("a")
    serve(router, episode)

    summary = run(paths, FakeEngine({episode.id: said}), episode)

    assert (summary.done, summary.failed) == (0, 1)
    assert transcript_files(paths) == []
    assert manifest(paths)[0]["reason"].startswith("empty")


@pytest.fixture
def stuck_before_headers(monkeypatch):
    """Hang requests to `urls`, as a server dripping its headers does.

    Nothing can interrupt that read, so this stand-in ignores the stop flag too.
    """
    stuck = types.SimpleNamespace(urls=set(), released=threading.Event(), over=threading.Event())
    real_stream = asr.stream

    @contextlib.contextmanager
    def stream(client, url, **kwargs):
        if url in stuck.urls:
            stuck.released.wait(5)  # Only so that a failing test ends.
            stuck.over.set()
        with real_stream(client, url, **kwargs) as response:
            yield response

    monkeypatch.setattr(asr, "stream", stream)
    yield stuck
    stuck.released.set()


def test_a_slow_download_past_its_time_limit_is_logged_and_the_queue_moves_on(
    paths, router, monkeypatch
):
    monkeypatch.setattr(asr, "MAX_DOWNLOAD_SEC", 0.1)
    slow, ready = make_episode("a"), make_episode("b")
    router.get(slow.audio_url).mock(return_value=httpx.Response(200, content=endless_body()))
    serve(router, ready)
    engine = FakeEngine()

    summary = run(paths, engine, slow, ready)

    assert (summary.done, summary.failed) == (1, 1)
    assert engine.seen == [ready.id]
    assert manifest(paths)[0]["reason"].startswith("download: TimeoutError")
    assert cached_files(paths) == []


def test_a_download_stuck_before_its_headers_is_given_up_on(
    paths, router, monkeypatch, stuck_before_headers
):
    monkeypatch.setattr(asr, "MAX_DOWNLOAD_SEC", 0.1)
    stuck, ready = make_episode("a"), make_episode("b")
    stuck_before_headers.urls.add(stuck.audio_url)
    serve(router, stuck, ready)
    engine = FakeEngine()

    summary = run(paths, engine, stuck, ready)

    assert not stuck_before_headers.over.is_set()
    assert (summary.done, summary.failed) == (1, 1)
    assert engine.seen == [ready.id]
    assert manifest(paths)[0]["reason"].startswith("download: TimeoutError")


def test_a_cut_off_download_is_not_stored_and_is_fetched_again_next_run(paths, router):
    episode = make_episode("a", duration=3600)
    serve(router, episode)
    half_of_it = FakeEngine({episode.id: speech(1800.0)})

    first = run(paths, half_of_it, episode)

    assert (first.done, first.failed) == (0, 1)
    assert transcript_files(paths) == []
    assert manifest(paths)[0]["reason"] == "truncated: speech ends at 1800s of 3600s"

    second = run(paths, FakeEngine({episode.id: speech(3600.0)}), episode)

    assert second.done == 1
    assert router.calls.call_count == 2


def test_keep_audio_still_drops_a_rejected_file_so_a_retry_can_fetch_a_whole_one(paths, router):
    episode = make_episode("a", duration=3600)
    serve(router, episode)

    run(paths, FakeEngine({episode.id: speech(1800.0)}), episode, keep_audio=True)

    assert cached_files(paths) == []


@pytest.mark.parametrize(
    ("speech_end", "stored"),
    [(479.0, False), (480.0, True), (600.0, True), (900.0, True)],
)
def test_speech_may_stop_short_of_the_feed_length_only_by_an_outro(
    paths, router, speech_end, stored
):
    episode = make_episode("a", duration=600)
    serve(router, episode)

    run(paths, FakeEngine({episode.id: speech(speech_end)}), episode)

    assert (transcript_files(paths) != []) is stored


def test_a_teaser_served_for_a_full_episode_fails_the_gate(paths, router):
    episode = make_episode("a", duration=3600)
    serve(router, episode)
    teaser = "This episode is for paid subscribers only. Subscribe to continue listening."

    summary = run(
        paths, FakeEngine({episode.id: [Segment(start=0.0, end=8.0, text=teaser)]}), episode
    )

    assert summary.failed == 1
    assert transcript_files(paths) == []
    assert manifest(paths)[0]["reason"].startswith("gate: ")


def test_too_few_words_for_the_length_fail_the_gate(paths, router):
    episode = make_episode("a", duration=600)
    serve(router, episode)
    sparse = [Segment(start=0.0, end=600.0, text=" ".join(["power"] * 299))]

    run(paths, FakeEngine({episode.id: sparse}), episode)

    assert transcript_files(paths) == []
    assert manifest(paths)[0]["reason"].startswith("gate: ")


@pytest.mark.parametrize(("seconds", "stored"), [(499.0, False), (500.0, True)])
def test_an_unknown_length_falls_back_to_the_gates_word_floor(paths, router, seconds, stored):
    episode = make_episode("a", duration=None)
    serve(router, episode)

    run(paths, FakeEngine({episode.id: speech(seconds)}), episode)

    assert (transcript_files(paths) != []) is stored


def test_an_absurd_feed_length_counts_as_unknown(paths, router):
    episode = make_episode("a", duration=13 * 3600)
    serve(router, episode)

    run(paths, FakeEngine({episode.id: speech(600.0)}), episode)

    assert transcript_files(paths) == [f"{episode.id}.json"]


def test_a_transcript_with_no_timing_is_judged_on_its_words(paths, router):
    episode = make_episode("a", duration=600)
    serve(router, episode)

    run(paths, FakeEngine({episode.id: [Segment(text=SPEECH[0].text)]}), episode)

    assert transcript_files(paths) == [f"{episode.id}.json"]


def test_failure_reason_is_one_short_line_that_keeps_the_end_of_the_error(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    banner = "ffmpeg version 8.0 Copyright (c) the FFmpeg developers\n" * 200
    error = RuntimeError(f"{banner}episode.audio: Invalid data found when processing input\n")

    run(paths, FakeEngine({episode.id: error}), episode)

    reason = manifest(paths)[0]["reason"]
    assert "\n" not in reason
    assert len(reason) <= 300
    assert reason.startswith("decode")
    assert reason.endswith("Invalid data found when processing input")


def test_a_failed_episode_is_retried_on_the_next_run(paths, router):
    episode = make_episode("a")
    router.get(episode.audio_url).mock(
        side_effect=[httpx.Response(503), httpx.Response(200, content=b"audio")]
    )

    first = run(paths, FakeEngine(), episode)
    second = run(paths, FakeEngine(), episode)

    assert (first.failed, second.done) == (1, 1)
    assert transcript_files(paths) == [f"{episode.id}.json"]


def test_past_failures_go_last_so_a_limit_cannot_stick_on_them(paths, router):
    stuck, fresh = make_episode("a"), make_episode("b")
    router.get(stuck.audio_url).mock(return_value=httpx.Response(404))
    serve(router, fresh)
    run(paths, FakeEngine(), stuck)
    engine = FakeEngine()

    run(paths, engine, stuck, fresh, limit=1)

    assert engine.seen == [fresh.id]


def test_an_unavailable_engine_stops_the_run_without_blaming_any_episode(paths, router):
    first, second = make_episode("a"), make_episode("b")
    serve(router, first, second)
    engine = FakeEngine({first.id: asr.EngineUnavailable("no model")})

    with pytest.raises(asr.EngineUnavailable):
        run(paths, engine, first, second)

    assert engine.seen == [first.id]
    assert manifest(paths) == []
    assert not lock_file(paths).exists()
    assert f"{first.id}.audio" in cached_files(paths)


def test_the_longest_id_a_feed_can_assign_is_stored(paths, router):
    episode = episode_with_id_of(MAX_ID_CHARS)
    serve(router, episode)

    summary = run(paths, FakeEngine(), episode)

    assert summary.done == 1
    assert transcript_files(paths) == [f"{episode.id}.json"]


# Manifest


def test_success_records_audio_compute_and_speed(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    class Timed(FakeEngine):
        def transcribe(self, audio):
            time.sleep(0.02)
            return super().transcribe(audio)

    summary = run(paths, Timed(), episode)

    record = manifest(paths)[0]
    assert (record["episode_id"], record["status"]) == (episode.id, "done")
    assert record["audio_sec"] == 600.0
    assert 0.02 <= record["compute_sec"] < 0.9
    assert record["speed"] == pytest.approx(600.0 / record["compute_sec"], rel=0.05)
    assert summary.audio_sec == 600.0
    assert summary.compute_sec == record["compute_sec"]


def test_model_loading_stays_out_of_the_speed_figures(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    class SlowToLoad(FakeEngine):
        """Like ParakeetEngine, it loads on first use unless loaded ahead of time."""

        loaded = False

        def load(self):
            if not self.loaded:
                time.sleep(0.2)
                self.loaded = True

        def transcribe(self, audio):
            self.load()
            return super().transcribe(audio)

    run(paths, SlowToLoad(), episode)

    assert manifest(paths)[0]["compute_sec"] < 0.2


def test_audio_seconds_fall_back_to_the_feed_when_the_engine_gives_no_timing(paths, router):
    episode = make_episode("a", duration=600)
    serve(router, episode)

    untimed = [Segment(text=SPEECH[0].text)]

    run(paths, FakeEngine({episode.id: untimed}), episode)

    assert manifest(paths)[0]["audio_sec"] == 600


def test_a_run_survives_a_torn_manifest_line(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    paths.manifests.mkdir(parents=True)
    (paths.manifests / "asr.jsonl").write_text('{"episode_id": "volts-torn", "sta\n')

    summary = run(paths, FakeEngine(), episode)

    assert summary.done == 1


# Audio cleanup


def test_audio_is_deleted_after_transcription(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    run(paths, FakeEngine(), episode)
    assert cached_files(paths) == []


def test_keep_audio_leaves_the_file_in_the_cache(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    run(paths, FakeEngine(), episode, keep_audio=True)
    assert cached_files(paths) == [f"{episode.id}.audio"]


def test_audio_is_deleted_after_a_decode_failure_so_a_retry_downloads_again(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine({episode.id: RuntimeError("not audio")}), episode)
    assert cached_files(paths) == []

    summary = run(paths, FakeEngine(), episode)
    assert summary.done == 1
    assert router.calls.call_count == 2


def test_a_run_clears_part_files_left_by_a_killed_run(paths, router):
    orphan = cached_audio(paths, make_episode("gone")).with_suffix(".part")
    orphan.write_bytes(b"partial")
    orphan.with_suffix(".audio").unlink()

    run(paths, FakeEngine())

    assert cached_files(paths) == []


# Prefetch


def test_downloads_stay_within_the_prefetch_window(paths, router):
    episodes = [make_episode(slug) for slug in "abcde"]
    serve(router, *episodes)
    started = []

    class Watching(FakeEngine):
        def transcribe(self, audio):
            started.append(router.calls.call_count)
            return super().transcribe(audio)

    summary = run(paths, Watching(), *episodes, prefetch=2)

    assert summary.done == 5
    # The episode in progress, plus at most two ahead of it.
    assert all(count <= position + 3 for position, count in enumerate(started))


def test_the_next_download_runs_while_the_engine_is_busy(paths, router):
    first, second = make_episode("a"), make_episode("b")
    serve(router, first, second)
    ready = []

    class Busy(FakeEngine):
        def transcribe(self, audio):
            if audio.stem == first.id:
                next_audio = paths.cache_audio / f"{second.id}.audio"
                ready.append(wait_until(next_audio.exists))
            return super().transcribe(audio)

    run(paths, Busy(), first, second, prefetch=1)

    assert ready == [True]


def test_all_transcription_happens_on_the_calling_thread(paths, router):
    episodes = [make_episode(slug) for slug in "abc"]
    serve(router, *episodes)
    threads = set()

    class Tracking(FakeEngine):
        def transcribe(self, audio):
            threads.add(threading.get_ident())
            return super().transcribe(audio)

    run(paths, Tracking(), *episodes, prefetch=3)

    assert threads == {threading.get_ident()}


# Lock


def test_the_lock_holds_the_pid_during_a_run_and_is_removed_after(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    held = []

    class Inspecting(FakeEngine):
        def transcribe(self, audio):
            held.append(lock_file(paths).read_text().splitlines()[0])
            return super().transcribe(audio)

    run(paths, Inspecting(), episode)

    assert held == [str(os.getpid())]
    assert not lock_file(paths).exists()


def test_a_lock_left_by_a_dead_process_is_reclaimed(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    hold_lock(paths, dead_pid())

    summary = run(paths, FakeEngine(), episode)

    assert summary.done == 1
    assert not lock_file(paths).exists()


@pytest.mark.parametrize("content", ["", "not a pid", "0", "-1", "99999999999999999999"])
def test_a_garbled_lock_is_reclaimed(paths, router, content):
    episode = make_episode("a")
    serve(router, episode)
    hold_lock(paths, content)

    assert run(paths, FakeEngine(), episode).done == 1


def test_a_lock_held_by_a_live_process_refuses_the_run(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    holder = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    try:
        lock = hold_lock(paths, holder.pid)
        engine = FakeEngine()

        with pytest.raises(asr.AsrLocked, match=str(holder.pid)):
            run(paths, engine, episode)

        assert engine.seen == []
        assert router.calls.call_count == 0
        assert lock.read_text() == str(holder.pid)
    finally:
        holder.kill()
        holder.wait()


def test_a_refused_run_leaves_the_active_runs_downloads_alone(paths):
    episode = make_episode("a")
    part = cached_audio(paths, episode).with_suffix(".part")
    part.write_bytes(b"still downloading")
    hold_lock(paths, os.getpid())

    with pytest.raises(asr.AsrLocked):
        run(paths, FakeEngine(), episode)

    assert part.exists()


def test_two_runs_cannot_both_reclaim_a_stale_lock(paths, monkeypatch):
    hold_lock(paths, dead_pid())
    real_check = asr._process_alive
    first_is_checking = threading.Event()
    finish_check = threading.Event()

    def slow_check(pid):
        first_is_checking.set()
        finish_check.wait(5)
        return real_check(pid)

    monkeypatch.setattr(asr, "_process_alive", slow_check)
    holding = threading.Event()
    release = threading.Event()
    outcomes = []

    def attempt():
        try:
            with asr.run_lock(paths):
                outcomes.append("held")
                holding.set()
                release.wait(5)
        except asr.AsrLocked:
            outcomes.append("refused")

    first = threading.Thread(target=attempt)
    second = threading.Thread(target=attempt)
    first.start()
    assert first_is_checking.wait(5)
    second.start()
    time.sleep(0.05)
    finish_check.set()
    assert holding.wait(5)
    assert wait_until(lambda: len(outcomes) == 2)
    release.set()
    first.join(5)
    second.join(5)

    assert sorted(outcomes) == ["held", "refused"]


# Interruption


KILLED_RUN = """
import os, signal, sys

from kb import asr
from kb.config import get_paths
from kb.models import Episode


class KilledMidEpisode:
    name = "parakeet"

    def transcribe(self, audio):
        os.kill(os.getpid(), signal.SIGKILL)


episode = Episode.model_validate_json(sys.argv[1])
asr.run_queue(KilledMidEpisode(), [episode], get_paths(), 1, False)
"""

CTRL_C_RUN = """
import signal, sys, time

from kb import asr
from kb.config import get_paths
from kb.models import Episode

# A process started in the background inherits an ignored SIGINT.
signal.signal(signal.SIGINT, signal.default_int_handler)


class Slow:
    name = "parakeet"

    def transcribe(self, audio):
        print("busy", flush=True)
        time.sleep(30)


episode = Episode.model_validate_json(sys.argv[1])
summary = asr.run_queue(Slow(), [episode], get_paths(), 1, False)
print("interrupted" if summary.interrupted else "finished", flush=True)
"""


STUCK_RUN = """
import signal, sys, threading
from contextlib import contextmanager

from kb import asr
from kb.config import get_paths
from kb.models import Episode

signal.signal(signal.SIGINT, signal.default_int_handler)
asr.SHUTDOWN_GRACE_SEC = float(sys.argv[2])


@contextmanager
def never_answers(client, url, **kwargs):
    print("stuck", flush=True)
    threading.Event().wait()
    yield


asr.stream = never_answers
episode = Episode.model_validate_json(sys.argv[1])
summary = asr.run_queue(None, [episode], get_paths(), 1, False)
print("interrupted" if summary.interrupted else "finished", flush=True)
"""

CRASHING_RUN = """
import os, signal, sys

from kb import asr
from kb.config import get_paths
from kb.models import Episode, Segment


def die():
    os.kill(os.getpid(), signal.SIGKILL)


class Engine:
    name = "parakeet"

    def load(self):
        if os.environ.get("DIE_LOADING"):
            die()

    def transcribe(self, audio):
        if audio.stem.endswith("poison"):
            die()
        return [Segment(start=0.0, end=600.0, text=" ".join(["power"] * 600))]


episodes = [Episode.model_validate_json(line) for line in sys.argv[1:]]
shard = asr.Shard.parse(os.environ.get("SHARD", "0/1"))
summary = asr.run_queue(Engine(), episodes, get_paths(), 1, False, shard=shard)
print(summary.done, summary.failed, summary.skipped)
"""


def child_run(*episodes: Episode, **env: str) -> subprocess.CompletedProcess:
    arguments = [episode.model_dump_json() for episode in episodes]
    return subprocess.run(
        [sys.executable, "-c", CRASHING_RUN, *arguments],
        capture_output=True,
        text=True,
        env=os.environ | env,
    )


def crash_reports(paths) -> list[str]:
    return [
        record["episode_id"]
        for record in manifest(paths)
        if record.get("reason", "").startswith("crash")
    ]


def test_an_episode_that_kills_the_run_is_named_and_the_queue_gets_past_it(paths):
    poison, after = make_episode("poison"), make_episode("after")
    cached_audio(paths, poison)
    cached_audio(paths, after)

    assert child_run(poison, after).returncode == -signal.SIGKILL
    assert transcript_files(paths) == []

    assert child_run(poison, after).returncode == -signal.SIGKILL
    assert transcript_files(paths) == [f"{after.id}.json"]
    assert crash_reports(paths) == [poison.id]


def test_an_episode_that_killed_the_run_twice_stops_being_tried(paths):
    poison, after = make_episode("poison"), make_episode("after")
    cached_audio(paths, poison)
    cached_audio(paths, after)
    child_run(poison, after)
    child_run(poison, after)

    third = child_run(poison, after)

    assert third.returncode == 0
    assert third.stdout.split() == ["0", "0", "2"]
    assert crash_reports(paths) == [poison.id, poison.id]
    assert transcript_files(paths) == [f"{after.id}.json"]


def test_status_counts_an_episode_that_kills_the_run_as_failed(paths):
    poison = make_episode("poison")
    seed_selection(paths, poison)
    cached_audio(paths, poison)
    child_run(poison)
    child_run(poison)

    status = asr.queue_status(paths)

    assert (status.pending, status.failed) == (0, 1)


def test_one_crash_is_not_held_against_an_episode_that_then_works(paths, router):
    """A crash and a `kill -9` look the same, and a killed run must resume."""
    episode = make_episode("a")
    cached_audio(paths, episode)
    killed = subprocess.run([sys.executable, "-c", KILLED_RUN, episode.model_dump_json()])
    assert killed.returncode == -signal.SIGKILL
    lines = []

    assert run(paths, FakeEngine(), episode, report=lines.append).done == 1
    assert crash_reports(paths) == [episode.id]
    assert lines[0].startswith(f"failed {episode.id} crash")


def test_ctrl_c_is_not_blamed_on_the_episode_it_lands_on(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine({episode.id: KeyboardInterrupt()}), episode)
    run(paths, FakeEngine(), episode)

    assert crash_reports(paths) == []


def test_a_broken_engine_is_not_blamed_on_the_episode_it_lands_on(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    with pytest.raises(asr.EngineUnavailable):
        run(paths, FakeEngine({episode.id: asr.EngineUnavailable("no model")}), episode)

    run(paths, FakeEngine(), episode)

    assert crash_reports(paths) == []


def test_a_model_that_dies_loading_is_not_blamed_on_the_episode_it_lands_on(paths):
    episode = make_episode("a")
    cached_audio(paths, episode)
    assert child_run(episode, DIE_LOADING="1").returncode == -signal.SIGKILL

    child_run(episode)

    assert crash_reports(paths) == []
    assert transcript_files(paths) == [f"{episode.id}.json"]


def test_interrupt_leaves_no_partial_transcript_and_the_next_run_resumes(paths, router):
    first, second, third = (make_episode(slug) for slug in "abc")
    serve(router, first, second, third)
    engine = FakeEngine({second.id: KeyboardInterrupt()})

    summary = run(paths, engine, first, second, third)

    assert summary.interrupted
    assert summary.done == 1
    assert transcript_files(paths) == [f"{first.id}.json"]
    assert [record["episode_id"] for record in manifest(paths)] == [first.id]
    assert not lock_file(paths).exists()

    resumed = FakeEngine()
    summary = run(paths, resumed, first, second, third)

    assert not summary.interrupted
    assert resumed.seen == [second.id, third.id]
    assert (summary.done, summary.skipped) == (2, 1)


def test_interrupt_keeps_finished_audio_so_the_next_run_need_not_download_it(paths, router):
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine({episode.id: KeyboardInterrupt()}), episode)
    assert cached_files(paths) == [f"{episode.id}.audio"]

    run(paths, FakeEngine(), episode)
    assert router.calls.call_count == 1
    assert cached_files(paths) == []


def test_interrupt_before_the_first_episode_still_finishes_cleanly(paths, monkeypatch):
    def interrupted(_):
        raise KeyboardInterrupt

    monkeypatch.setattr(asr, "read_manifest", interrupted)

    summary = run(paths, FakeEngine(), make_episode("a"))

    assert summary.interrupted
    assert not lock_file(paths).exists()


def test_interrupt_during_the_write_leaves_no_temp_file(paths, monkeypatch):
    episode = make_episode("a")
    cached_audio(paths, episode)

    def interrupted(source, target):
        raise KeyboardInterrupt

    monkeypatch.setattr("kb.io.os.link", interrupted)
    summary = run(paths, FakeEngine(), episode)

    assert summary.interrupted
    assert transcript_files(paths) == []


def endless_body(seconds: float = 5.0):
    """A stream that never ends by itself within a test's patience."""
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        yield b"x" * 1024
        time.sleep(0.001)


def test_interrupt_stops_running_downloads_and_leaves_no_part_file(paths, router):
    first, second = make_episode("a"), make_episode("b")
    serve(router, first)
    router.get(second.audio_url).mock(return_value=httpx.Response(200, content=endless_body()))

    class Interrupting(FakeEngine):
        def transcribe(self, audio):
            wait_until((paths.cache_audio / f"{second.id}.part").exists)
            raise KeyboardInterrupt

    summary = run(paths, Interrupting(), first, second, prefetch=1)

    assert summary.interrupted
    assert cached_files(paths) == [f"{first.id}.audio"]


def press_ctrl_c() -> None:
    signal.pthread_kill(threading.main_thread().ident, signal.SIGINT)


def press_ctrl_c_as_a_wait_begins() -> None:
    """Flag the interrupt without waking the main thread.

    A real signal does the same when it lands just before a blocking call starts: the handler
    has already run, so nothing ends the wait.
    """
    _thread.interrupt_main()


@pytest.mark.parametrize("press", [press_ctrl_c, press_ctrl_c_as_a_wait_begins])
def test_ctrl_c_while_waiting_on_a_download_ends_the_run(paths, router, monkeypatch, press):
    episode = make_episode("a")
    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=endless_body()))
    waiting = threading.Event()
    real_attempt = asr._attempt

    def attempt(*args):
        waiting.set()
        return real_attempt(*args)

    monkeypatch.setattr(asr, "_attempt", attempt)

    def press_once_blocked():
        waiting.wait(5)
        wait_until((paths.cache_audio / f"{episode.id}.part").exists)
        time.sleep(0.05)
        press()

    # A test run in the background can inherit an ignored SIGINT.
    previous_handler = signal.signal(signal.SIGINT, signal.default_int_handler)
    presser = threading.Thread(target=press_once_blocked)
    presser.start()
    try:
        engine = FakeEngine()
        summary = run(paths, engine, episode, prefetch=1)
    finally:
        presser.join()
        signal.signal(signal.SIGINT, previous_handler)

    assert summary.interrupted
    assert engine.seen == []
    assert cached_files(paths) == []
    assert not lock_file(paths).exists()


def test_a_real_ctrl_c_finishes_cleanly(paths):
    episode = make_episode("a")
    cached_audio(paths, episode)
    child = subprocess.Popen(
        [sys.executable, "-c", CTRL_C_RUN, episode.model_dump_json()],
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert child.stdout.readline().strip() == "busy"
        child.send_signal(signal.SIGINT)
        output, _ = child.communicate(timeout=20)
    finally:
        child.kill()
        child.wait()

    assert output.strip() == "interrupted"
    assert child.returncode == 0
    assert not lock_file(paths).exists()
    assert transcript_files(paths) == []
    assert cached_files(paths) == [f"{episode.id}.audio"]


def stuck_child(episode: Episode, grace_sec: float) -> subprocess.Popen:
    """Start a run whose only download never gets an answer, and return once it is stuck."""
    child = subprocess.Popen(
        [sys.executable, "-c", STUCK_RUN, episode.model_dump_json(), str(grace_sec)],
        stdout=subprocess.PIPE,
        text=True,
    )
    assert child.stdout.readline().strip() == "stuck"
    time.sleep(0.3)  # Time for the main thread to reach its wait.
    return child


def test_a_real_ctrl_c_ends_a_run_stuck_on_a_download_at_once(paths):
    child = stuck_child(make_episode("a"), grace_sec=0.1)
    try:
        child.send_signal(signal.SIGINT)
        output, _ = child.communicate(timeout=10)
    finally:
        child.kill()
        child.wait()

    assert output.strip() == "interrupted"
    assert child.returncode == 0
    assert not lock_file(paths).exists()


def test_a_second_ctrl_c_does_not_undo_a_clean_finish(paths):
    child = stuck_child(make_episode("a"), grace_sec=1.5)
    try:
        child.send_signal(signal.SIGINT)
        time.sleep(0.5)  # Now in the grace period.
        child.send_signal(signal.SIGINT)
        output, _ = child.communicate(timeout=10)
    finally:
        child.kill()
        child.wait()

    assert output.strip() == "interrupted"
    assert child.returncode == 0
    assert not lock_file(paths).exists()


# Shards


def shard_file(paths, shard: asr.Shard, suffix: str) -> Path:
    return paths.cache / f"asr.{shard.index}of{shard.count}.{suffix}"


def hold_shard(paths, shard: asr.Shard, pid: int) -> Path:
    lock = shard_file(paths, shard, "lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    lock.write_text(str(pid))
    return lock


def leave_in_flight(paths, name: str, episode_id: str) -> Path:
    marker = paths.cache / name
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(episode_id)
    return marker


def leave_part(paths, name: str) -> Path:
    part = paths.cache_audio / name
    part.parent.mkdir(parents=True, exist_ok=True)
    part.write_bytes(b"still downloading")
    return part


@pytest.fixture
def live_pid():
    holder = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    yield holder.pid
    holder.kill()
    holder.wait()


@pytest.mark.parametrize(
    ("text", "shard"),
    [("0/1", asr.Shard()), ("0/2", asr.Shard(0, 2)), ("2/3", asr.Shard(2, 3))],
)
def test_a_shard_reads_from_i_over_n(text, shard):
    assert asr.Shard.parse(text) == shard


@pytest.mark.parametrize(
    "text", ["", "1", "3/3", "4/3", "0/0", "-1/3", "1/-3", "a/b", "1/3/5", " 1/3", "1 / 3"]
)
def test_a_shard_must_be_a_position_under_a_count(text):
    with pytest.raises(ValueError):
        asr.Shard.parse(text)


def test_a_shard_takes_the_episodes_at_its_positions_in_the_selection(paths):
    a, b, c, d, e = (make_episode(slug) for slug in "abcde")
    seed_selection(paths, a, b, c, d, e)

    assert asr.load_queue(paths, shard=asr.Shard(0, 2)) == [a, c, e]
    assert asr.load_queue(paths, shard=asr.Shard(1, 2)) == [b, d]


def test_the_shards_of_a_queue_cover_it_exactly_once(paths):
    episodes = [make_episode(f"e{index}") for index in range(10)]
    seed_selection(paths, *episodes)

    shares = [asr.load_queue(paths, shard=asr.Shard(index, 3)) for index in range(3)]

    assert sorted(item.id for share in shares for item in share) == sorted(e.id for e in episodes)


def test_a_share_stays_the_same_as_episodes_finish(paths):
    """Numbering only what is pending would hand a restarted shard its neighbours' episodes."""
    episodes = [make_episode(f"e{index}") for index in range(6)]
    seed_selection(paths, *episodes)
    before = asr.load_queue(paths, shard=asr.Shard(1, 2))

    write_new_model(transcript_path(paths, episodes[0]), publisher_transcript(episodes[0]))

    assert asr.load_queue(paths, shard=asr.Shard(1, 2)) == before


def test_an_episode_gone_from_the_catalog_keeps_its_place_in_the_count(paths):
    a, gone, b, c = (make_episode(slug) for slug in "agbc")
    seed_selection(paths, a, b, c, selection=[a, gone, b, c])

    assert asr.load_queue(paths, shard=asr.Shard(0, 2)) == [a, b]
    assert asr.load_queue(paths, shard=asr.Shard(1, 2)) == [c]


def test_a_show_filter_leaves_episodes_in_their_shards(paths):
    a, other, b, c = (
        make_episode("a"),
        make_episode("b", show="other"),
        make_episode("c"),
        make_episode("d"),
    )
    seed_selection(paths, a, other, b, c)

    assert asr.load_queue(paths, ["volts"], asr.Shard(0, 2)) == [a, b]
    assert asr.load_queue(paths, ["volts"], asr.Shard(1, 2)) == [c]


def test_a_shard_runs_beside_a_live_shard_of_the_same_queue(paths, router, live_pid):
    theirs = hold_shard(paths, asr.Shard(0, 2), live_pid)
    episode = make_episode("a")
    serve(router, episode)

    summary = run(paths, FakeEngine(), episode, shard=asr.Shard(1, 2))

    assert summary.done == 1
    assert theirs.read_text() == str(live_pid)


def test_a_shard_holds_a_lock_of_its_own_and_gives_it_back(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    shard = asr.Shard(1, 2)
    held = []

    class Inspecting(FakeEngine):
        def transcribe(self, audio):
            held.append(shard_file(paths, shard, "lock").read_text().splitlines()[0])
            held.append(lock_file(paths).exists())
            return super().transcribe(audio)

    run(paths, Inspecting(), episode, shard=shard)

    assert held == [str(os.getpid()), False]
    assert not shard_file(paths, shard, "lock").exists()


def test_the_same_shard_cannot_run_twice(paths, router, live_pid):
    hold_shard(paths, asr.Shard(1, 2), live_pid)
    engine = FakeEngine()

    with pytest.raises(asr.AsrLocked, match=str(live_pid)):
        run(paths, engine, make_episode("a"), shard=asr.Shard(1, 2))

    assert engine.seen == []


@pytest.mark.parametrize(
    ("held", "wanted"),
    [
        (asr.Shard(0, 2), asr.Shard()),
        (asr.Shard(), asr.Shard(0, 2)),
        (asr.Shard(0, 2), asr.Shard(1, 3)),
    ],
)
def test_runs_that_could_reach_for_one_episode_refuse_each_other(paths, live_pid, held, wanted):
    if held == asr.Shard():
        hold_lock(paths, live_pid)
    else:
        hold_shard(paths, held, live_pid)
    engine = FakeEngine()

    with pytest.raises(asr.AsrLocked, match=str(live_pid)):
        run(paths, engine, make_episode("a"), shard=wanted)

    assert engine.seen == []


@pytest.mark.parametrize("wanted", [asr.Shard(), asr.Shard(1, 2), asr.Shard(0, 3)])
def test_a_dead_shard_blocks_nobody(paths, router, wanted):
    hold_shard(paths, asr.Shard(0, 2), dead_pid())
    episode = make_episode("a")
    serve(router, episode)

    assert run(paths, FakeEngine(), episode, shard=wanted).done == 1


def test_a_run_removes_the_locks_of_dead_shards(paths, router):
    """Left behind after a change of N, one could outlive its PID and block every later run."""
    stale = hold_shard(paths, asr.Shard(2, 3), dead_pid())
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode, shard=asr.Shard(0, 2))

    assert not stale.exists()


def test_a_refused_shard_leaves_everything_as_it_found_it(paths, live_pid):
    hold_shard(paths, asr.Shard(0, 2), live_pid)
    marker = leave_in_flight(paths, "asr.0of2.inflight", "volts-busy")
    part = leave_part(paths, "volts-busy.0of2.part")

    with pytest.raises(asr.AsrLocked):
        run(paths, FakeEngine(), make_episode("a"), shard=asr.Shard(0, 2))

    assert marker.exists() and part.exists()
    assert manifest(paths) == []


def test_a_starting_shard_leaves_a_live_shards_download_alone(paths, router, live_pid):
    hold_shard(paths, asr.Shard(0, 2), live_pid)
    theirs = leave_part(paths, "volts-busy.0of2.part")
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode, shard=asr.Shard(1, 2))

    assert theirs.exists()


@pytest.mark.parametrize("wanted", [asr.Shard(), asr.Shard(1, 2), asr.Shard(1, 3)])
def test_a_run_clears_every_download_no_live_run_owns(paths, router, wanted):
    leftovers = [
        leave_part(paths, name)
        for name in ("gone.part", "gone.0of2.part", "gone.1of2.part", "gone.2of3.part")
    ]
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode, shard=wanted)

    assert not [part for part in leftovers if part.exists()]


def test_shards_download_to_part_files_of_their_own(paths, router):
    episode = make_episode("a")
    seen_mid_stream = []

    def body():
        yield b"first"
        seen_mid_stream.append(cached_files(paths))
        yield b"second"

    router.get(episode.audio_url).mock(return_value=httpx.Response(200, content=body()))
    with make_client() as client:
        audio = asr.download_audio(client, episode, paths, threading.Event(), asr.Shard(1, 2))

    assert seen_mid_stream == [[f"{episode.id}.1of2.part"]]
    assert audio == asr.audio_file(paths, episode)
    assert audio.read_bytes() == b"firstsecond"


def test_a_crashed_shard_leaves_its_own_marker_and_its_next_run_names_the_episode(paths):
    poison, after = make_episode("poison"), make_episode("after")
    cached_audio(paths, poison)
    cached_audio(paths, after)

    assert child_run(poison, after, SHARD="1/2").returncode == -signal.SIGKILL
    assert shard_file(paths, asr.Shard(1, 2), "inflight").read_text() == poison.id
    assert not (paths.cache / "asr.inflight").exists()

    assert child_run(poison, after, SHARD="1/2").returncode == -signal.SIGKILL
    assert transcript_files(paths) == [f"{after.id}.json"]
    assert crash_reports(paths) == [poison.id]


def test_an_episode_that_killed_a_shard_twice_stops_being_tried(paths):
    poison, after = make_episode("poison"), make_episode("after")
    cached_audio(paths, poison)
    cached_audio(paths, after)
    child_run(poison, after, SHARD="1/2")
    child_run(poison, after, SHARD="1/2")

    third = child_run(poison, after, SHARD="1/2")

    assert third.returncode == 0
    assert third.stdout.split() == ["0", "0", "2"]
    assert crash_reports(paths) == [poison.id, poison.id]


def test_a_shard_does_not_blame_a_live_shard_for_the_episode_it_has(paths, router, live_pid):
    hold_shard(paths, asr.Shard(0, 2), live_pid)
    marker = leave_in_flight(paths, "asr.0of2.inflight", "volts-busy")
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode, shard=asr.Shard(1, 2))

    assert marker.read_text() == "volts-busy"
    assert crash_reports(paths) == []


@pytest.mark.parametrize("wanted", [asr.Shard(), asr.Shard(0, 2), asr.Shard(1, 3)])
def test_any_run_names_the_episode_a_dead_shard_left_in_flight(paths, router, wanted):
    """Otherwise a change of N would lose the crash, and the episode would get a third try."""
    marker = leave_in_flight(paths, "asr.1of3.inflight", "volts-poison")
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode, shard=wanted)

    assert crash_reports(paths) == ["volts-poison"]
    assert not marker.exists()


def test_a_whole_queue_run_still_finds_the_plain_marker(paths, router):
    leave_in_flight(paths, "asr.inflight", "volts-poison")
    episode = make_episode("a")
    serve(router, episode)

    run(paths, FakeEngine(), episode)

    assert crash_reports(paths) == ["volts-poison"]


def test_two_shards_starting_at_once_count_a_crash_once(paths):
    leave_in_flight(paths, "asr.1of3.inflight", "volts-poison")
    entered = threading.Barrier(2, timeout=5)

    def start(shard: asr.Shard) -> None:
        entered.wait()
        with asr.run_lock(paths, shard):
            pass

    workers = [threading.Thread(target=start, args=(asr.Shard(index, 2),)) for index in range(2)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join(5)

    assert crash_reports(paths) == ["volts-poison"]


SHARD_RUN = """
import sys

from kb import asr
from kb.config import get_paths
from kb.models import Segment


class Engine:
    name = "parakeet"

    def transcribe(self, audio):
        return [Segment(start=0.0, end=600.0, text=" ".join(["power"] * 600))]


paths = get_paths()
shard = asr.Shard.parse(sys.argv[1])
summary = asr.run_queue(Engine(), asr.load_queue(paths, shard=shard), paths, 1, True, shard=shard)
print(summary.done, summary.failed, summary.skipped)
"""


def test_real_shards_finish_a_queue_between_them_without_repeating_work(paths):
    episodes = [make_episode(f"e{index}") for index in range(9)]
    seed_selection(paths, *episodes)
    for episode in episodes:
        cached_audio(paths, episode)

    runs = [
        subprocess.Popen(
            [sys.executable, "-c", SHARD_RUN, f"{index}/3"],
            stdout=subprocess.PIPE,
            text=True,
        )
        for index in range(3)
    ]
    outputs = [run.communicate(timeout=60)[0].split() for run in runs]

    assert outputs == [["3", "0", "0"]] * 3
    assert sorted(record["episode_id"] for record in manifest(paths)) == sorted(
        episode.id for episode in episodes
    )
    assert transcript_files(paths) == sorted(f"{episode.id}.json" for episode in episodes)
    assert not list(paths.cache.glob("asr*.lock"))


def test_a_log_line_waits_for_another_writer_to_finish(tmp_path):
    log = tmp_path / "run.jsonl"
    log.touch()

    with log.open("a") as writer:
        fcntl.flock(writer, fcntl.LOCK_EX)
        waiting = threading.Thread(target=append_jsonl, args=(log, {"a": 1}))
        waiting.start()
        time.sleep(0.1)
        assert log.read_text() == ""

    waiting.join(5)
    assert log.read_text() == '{"a": 1}\n'


APPENDING_RUN = """
import sys
from pathlib import Path

from kb.io import append_jsonl

log, tag = Path(sys.argv[1]), sys.argv[2]
for index in range(100):
    append_jsonl(log, {"tag": tag, "index": index, "pad": tag * 100_000})
"""


def test_processes_sharing_a_log_keep_every_line_whole(tmp_path):
    log = tmp_path / "run.jsonl"
    tags = "abcd"

    writers = [subprocess.Popen([sys.executable, "-c", APPENDING_RUN, str(log), t]) for t in tags]
    assert [writer.wait(timeout=60) for writer in writers] == [0] * len(tags)

    records = read_jsonl_dicts(log)
    assert sorted((record["tag"], record["index"]) for record in records) == [
        (tag, index) for tag in tags for index in range(100)
    ]
    assert all(set(record["pad"]) == {record["tag"]} for record in records)


def test_a_killed_run_leaves_a_stale_lock_and_the_next_run_resumes(paths, router):
    episode = make_episode("a")
    cached_audio(paths, episode)

    killed = subprocess.run([sys.executable, "-c", KILLED_RUN, episode.model_dump_json()])

    assert killed.returncode == -signal.SIGKILL
    assert lock_file(paths).exists()
    assert transcript_files(paths) == []

    engine = FakeEngine()
    summary = run(paths, engine, episode)

    assert engine.seen == [episode.id]
    assert summary.done == 1
    assert router.calls.call_count == 0
    assert not lock_file(paths).exists()


# Queue loading and status


def seed_selection(paths, *episodes: Episode, selection: list[Episode] | None = None) -> None:
    """Write the registry, catalog and selection that `kb feeds` and `kb select` would."""
    shows = sorted({episode.show_id for episode in episodes})
    paths.registry.mkdir(exist_ok=True)
    (paths.registry / "podcasts.yaml").write_text(
        "shows:\n" + "".join(f"  - {{id: {show}, name: {show}}}\n" for show in shows)
    )
    for show in shows:
        catalog = [episode for episode in episodes if episode.show_id == show]
        write_jsonl(paths.catalog_episodes / f"{show}.jsonl", catalog)
    chosen = episodes if selection is None else selection
    rows = [
        SelectionRow(
            rank=rank,
            episode_id=episode.id,
            show_id=episode.show_id,
            date=episode.date,
            title=episode.title,
            duration_sec=episode.duration_sec,
            score=1.0,
            reasons=[],
        )
        for rank, episode in enumerate(chosen, start=1)
    ]
    write_jsonl(paths.selection, rows)


def log_run(paths, episode_id: str, audio_sec: float, compute_sec: float) -> None:
    record = {
        "episode_id": episode_id,
        "status": "done",
        "audio_sec": audio_sec,
        "compute_sec": compute_sec,
    }
    append_jsonl(paths.manifests / "asr.jsonl", record)


def log_failure(paths, episode_id: str) -> None:
    record = {"episode_id": episode_id, "status": "failed", "reason": "download: 404"}
    append_jsonl(paths.manifests / "asr.jsonl", record)


def test_load_queue_follows_the_selection_and_takes_details_from_the_catalog(paths):
    a, b, c = (make_episode(slug) for slug in "abc")
    seed_selection(paths, a, b, c, selection=[c, a])
    assert asr.load_queue(paths) == [c, a]


def test_load_queue_survives_an_unreadable_catalog_line(paths):
    episode = make_episode("a")
    seed_selection(paths, episode)
    catalog = paths.catalog_episodes / "volts.jsonl"
    catalog.write_text('{"id": "broken"}\n' + catalog.read_text())

    assert asr.load_queue(paths) == [episode]


def test_load_queue_filters_by_show(paths):
    keep, drop = make_episode("a", show="volts"), make_episode("b", show="other")
    seed_selection(paths, keep, drop)
    assert asr.load_queue(paths, ["volts"]) == [keep]


def test_load_queue_ignores_repeats_and_episodes_missing_from_the_catalog(paths):
    known, uncatalogued = make_episode("a"), make_episode("b")
    seed_selection(paths, known, selection=[known, uncatalogued, known])
    assert asr.load_queue(paths) == [known]


def test_load_queue_without_a_selection_is_empty(paths):
    assert asr.load_queue(paths) == []


def test_status_sorts_the_queue_into_done_pending_and_failed(paths):
    finished, failed, waiting, unseen = (make_episode(slug) for slug in "abcd")
    seed_selection(paths, finished, failed, waiting, unseen)
    write_model(transcript_path(paths, finished), publisher_transcript(finished))
    log_failure(paths, failed.id)

    status = asr.queue_status(paths)

    assert (status.done, status.pending, status.failed) == (1, 2, 1)


def test_status_uses_the_latest_outcome_for_an_episode(paths):
    recovered, relapsed = make_episode("a"), make_episode("b")
    seed_selection(paths, recovered, relapsed)
    log_failure(paths, recovered.id)
    log_run(paths, recovered.id, 600.0, 10.0)
    write_model(transcript_path(paths, recovered), publisher_transcript(recovered))
    log_run(paths, relapsed.id, 600.0, 10.0)
    log_failure(paths, relapsed.id)

    status = asr.queue_status(paths)

    assert (status.done, status.pending, status.failed) == (1, 0, 1)


def test_status_estimates_compute_time_from_the_observed_speed(paths):
    waiting = make_episode("a", duration=3600)
    seed_selection(paths, waiting)
    log_run(paths, "volts-earlier", 1000.0, 10.0)
    log_run(paths, "volts-longer", 3000.0, 70.0)

    status = asr.queue_status(paths)

    # 4000 audio seconds in 80 compute seconds. Averaging the two runs would give 71x.
    assert status.speed == 50.0
    assert status.remaining_hours == 1.0
    assert status.eta_hours == pytest.approx(0.02)


def test_status_counts_only_pending_audio_as_remaining(paths):
    finished, failed, waiting = (make_episode(slug, duration=3600) for slug in "abc")
    seed_selection(paths, finished, failed, waiting)
    write_model(transcript_path(paths, finished), publisher_transcript(finished))
    log_failure(paths, failed.id)

    assert asr.queue_status(paths).remaining_hours == 1.0


def test_status_makes_no_estimate_before_any_run(paths):
    seed_selection(paths, make_episode("a"))

    status = asr.queue_status(paths)

    assert status.speed is None
    assert status.eta_hours is None


def test_status_counts_unknown_lengths_the_way_the_selection_budget_does(paths):
    known = make_episode("a", duration=1800)
    unknown = make_episode("b").model_copy(update={"duration_sec": None})
    seed_selection(paths, known, unknown)

    # 30 minutes as stated, plus the 45 minutes `kb select` assumes for an unknown length.
    assert asr.queue_status(paths).remaining_hours == 1.25


@pytest.mark.parametrize(
    "torn",
    [b'{"episode_id": "volts-torn", "sta\n', b'{"reason": "mid-character caf\xc3\n'],
)
def test_status_survives_a_torn_manifest_line(paths, torn):
    failed, waiting = make_episode("a"), make_episode("b")
    seed_selection(paths, failed, waiting)
    paths.manifests.mkdir(parents=True)
    (paths.manifests / "asr.jsonl").write_bytes(torn)
    log_failure(paths, failed.id)

    status = asr.queue_status(paths)

    assert (status.pending, status.failed) == (1, 1)


# Commands


cli = CliRunner()


@pytest.fixture
def fake_engines(monkeypatch):
    """Put recording fakes behind both --engine choices, and return the ones created."""
    created = []

    class FakeParakeet(FakeEngine):
        def __init__(self):
            super().__init__()
            created.append(self)

    class FakeWhisper(FakeParakeet):
        name = "whisper"

    monkeypatch.setitem(asr.ENGINES, "parakeet", FakeParakeet)
    monkeypatch.setitem(asr.ENGINES, "whisper", FakeWhisper)
    return created


def fields(line: str) -> dict[str, str]:
    return dict(part.split("=", 1) for part in line.split() if "=" in part)


def test_commands_expose_the_group_the_cli_mounts():
    assert asr_commands.NAME == "asr"


def test_run_prints_one_line_per_episode_then_a_summary(paths, router, fake_engines):
    good, bad = make_episode("a"), make_episode("b")
    seed_selection(paths, good, bad)
    serve(router, good)
    router.get(bad.audio_url).mock(return_value=httpx.Response(404))

    result = cli.invoke(asr_commands.app, ["run"])

    assert result.exit_code == 0
    first, second, summary = result.output.splitlines()
    assert good.id in first
    assert bad.id in second and "404" in second
    assert fields(summary)["done"] == "1"
    assert fields(summary)["failed"] == "1"


def test_run_defaults_to_parakeet(paths, router, fake_engines):
    episode = make_episode("a")
    seed_selection(paths, episode)
    serve(router, episode)

    cli.invoke(asr_commands.app, ["run"])

    assert transcript_of(paths, episode).source == "asr-parakeet"


def test_run_can_choose_whisper(paths, router, fake_engines):
    episode = make_episode("a")
    seed_selection(paths, episode)
    serve(router, episode)

    result = cli.invoke(asr_commands.app, ["run", "--engine", "whisper"])

    assert result.exit_code == 0
    assert transcript_of(paths, episode).source == "asr-whisper"


def test_run_limit_stops_after_that_many_episodes(paths, router, fake_engines):
    episodes = [make_episode(slug) for slug in "abc"]
    seed_selection(paths, *episodes)
    serve(router, *episodes)

    cli.invoke(asr_commands.app, ["run", "--limit", "2"])

    assert fake_engines[0].seen == [episodes[0].id, episodes[1].id]


def test_run_show_is_repeatable(paths, router, fake_engines):
    one, two, three = (make_episode("a", show=show) for show in ("one", "two", "three"))
    seed_selection(paths, one, two, three)
    serve(router, one, two)

    cli.invoke(asr_commands.app, ["run", "--show", "one", "--show", "two"])

    assert fake_engines[0].seen == [one.id, two.id]


def test_run_keep_audio_keeps_the_file(paths, router, fake_engines):
    episode = make_episode("a")
    seed_selection(paths, episode)
    serve(router, episode)

    cli.invoke(asr_commands.app, ["run", "--keep-audio"])

    assert cached_files(paths) == [f"{episode.id}.audio"]


def test_run_prefetch_reaches_the_queue(paths, router, monkeypatch):
    episodes = [make_episode(slug) for slug in "abcde"]
    seed_selection(paths, *episodes)
    serve(router, *episodes)
    started = []

    class Watching(FakeEngine):
        def transcribe(self, audio):
            wait_until(lambda: router.calls.call_count >= 2)
            time.sleep(0.05)  # Time for a download beyond the window to start, if one could.
            started.append(router.calls.call_count)
            return super().transcribe(audio)

    monkeypatch.setitem(asr.ENGINES, "parakeet", Watching)
    result = cli.invoke(asr_commands.app, ["run", "--prefetch", "1"])

    assert result.exit_code == 0
    assert started[0] == 2


def test_run_shard_works_through_its_share_of_the_queue(paths, router, fake_engines):
    episodes = [make_episode(slug) for slug in "abcde"]
    seed_selection(paths, *episodes)
    serve(router, *episodes)

    result = cli.invoke(asr_commands.app, ["run", "--shard", "1/2"])

    assert result.exit_code == 0, result.output
    assert fake_engines[0].seen == [episodes[1].id, episodes[3].id]


def test_run_without_a_shard_works_through_the_whole_queue(paths, router, fake_engines):
    episodes = [make_episode(slug) for slug in "abc"]
    seed_selection(paths, *episodes)
    serve(router, *episodes)

    cli.invoke(asr_commands.app, ["run"])

    assert fake_engines[0].seen == [episode.id for episode in episodes]


def test_run_shard_limit_counts_only_that_shards_episodes(paths, router, fake_engines):
    episodes = [make_episode(slug) for slug in "abcde"]
    seed_selection(paths, *episodes)
    serve(router, *episodes)

    cli.invoke(asr_commands.app, ["run", "--shard", "0/2", "--limit", "2"])

    assert fake_engines[0].seen == [episodes[0].id, episodes[2].id]


@pytest.mark.parametrize(
    "arguments",
    [
        ["--prefetch", "0"],
        ["--limit", "0"],
        ["--engine", "vosk"],
        ["--shard", "2/2"],
        ["--shard", "one"],
        ["--shard", "1"],
    ],
)
def test_run_rejects_bad_options_before_doing_anything(paths, fake_engines, arguments):
    result = cli.invoke(asr_commands.app, ["run", *arguments])
    assert result.exit_code == 2
    assert fake_engines == []


def test_run_refuses_while_another_run_is_active(paths, router, fake_engines):
    episode = make_episode("a")
    seed_selection(paths, episode)
    serve(router, episode)
    hold_lock(paths, os.getpid())

    result = cli.invoke(asr_commands.app, ["run"])

    assert result.exit_code == 1
    assert str(os.getpid()) in result.output
    assert transcript_files(paths) == []


def test_run_reports_an_unavailable_engine_without_a_traceback(paths, router, monkeypatch):
    episode = make_episode("a")
    seed_selection(paths, episode)
    serve(router, episode)

    class Broken(FakeEngine):
        def transcribe(self, audio):
            raise asr.EngineUnavailable("ffmpeg is not on PATH")

    monkeypatch.setitem(asr.ENGINES, "parakeet", Broken)
    result = cli.invoke(asr_commands.app, ["run"])

    assert result.exit_code == 1
    assert "ffmpeg is not on PATH" in result.output


def test_run_marks_an_interrupted_batch_in_its_summary_and_exit_code(paths, router, monkeypatch):
    episode = make_episode("a")
    seed_selection(paths, episode)
    serve(router, episode)

    class Interrupted(FakeEngine):
        def transcribe(self, audio):
            raise KeyboardInterrupt

    monkeypatch.setitem(asr.ENGINES, "parakeet", Interrupted)
    result = cli.invoke(asr_commands.app, ["run"])

    assert result.exit_code == 130
    assert "interrupted" in result.output.splitlines()[-1]


def test_status_prints_the_queue_state_on_one_line(paths):
    finished, failed, waiting = (make_episode(slug, duration=3600) for slug in "abc")
    seed_selection(paths, finished, failed, waiting)
    write_model(transcript_path(paths, finished), publisher_transcript(finished))
    log_failure(paths, failed.id)
    log_run(paths, finished.id, 3600.0, 72.0)

    result = cli.invoke(asr_commands.app, ["status"])

    assert result.exit_code == 0
    assert len(result.output.splitlines()) == 1
    values = fields(result.output)
    assert (values["done"], values["pending"], values["failed"]) == ("1", "1", "1")
    assert values["audio_h"] == "1.00"
    assert values["speed"] == "50.0x"
    assert values["eta_h"] == "0.02"


def test_status_says_when_it_cannot_estimate(paths):
    seed_selection(paths, make_episode("a"))

    values = fields(cli.invoke(asr_commands.app, ["status"]).output)

    assert values["speed"] == "unknown"
    assert values["eta_h"] == "unknown"


def test_an_append_after_a_torn_last_line_starts_on_its_own_line(tmp_path):
    # A kill partway through a write leaves a line with no newline; the next record must survive.
    log = tmp_path / "asr.jsonl"
    log.write_text('{"episode_id": "a", "status": "done"}\n{"episode_id": "b", "sta', "utf-8")
    append_jsonl(log, {"episode_id": "c", "status": "failed"})
    lines = log.read_text("utf-8").splitlines()
    assert lines[-1] == '{"episode_id": "c", "status": "failed"}'
    assert lines[1] == '{"episode_id": "b", "sta'


def test_an_append_to_an_empty_log_adds_no_blank_line(tmp_path):
    log = tmp_path / "asr.jsonl"
    log.write_text("", "utf-8")
    append_jsonl(log, {"a": 1})
    assert log.read_text("utf-8") == '{"a": 1}\n'


# A lock names its process by PID and start time, and the selection it loaded (#34).


def test_a_lock_whose_pid_was_reused_by_a_later_process_is_reclaimed(paths, router):
    episode = make_episode("a")
    serve(router, episode)
    # This process is alive, but it did not start at the time the stale lock recorded.
    hold_lock(paths, f"{os.getpid()}\nThu Jan  1 00:00:00 1970\n")

    summary = run(paths, FakeEngine(), episode)

    assert summary.done == 1


def test_a_lock_held_by_the_same_live_process_still_refuses(paths):
    hold_lock(paths, f"{os.getpid()}\n{asr._process_started(os.getpid())}\n")

    with pytest.raises(asr.AsrLocked), asr.run_lock(paths):
        pass


def test_a_run_records_its_pid_start_time_and_selection(paths):
    paths.selection.parent.mkdir(parents=True, exist_ok=True)
    paths.selection.write_text('{"episode_id": "a"}\n', encoding="utf-8")
    with asr.run_lock(paths):
        pid, started, selection = lock_file(paths).read_text().splitlines()
    assert int(pid) == os.getpid()
    assert started == asr._process_started(os.getpid())
    assert selection == asr._selection_fingerprint(paths)


def test_a_shard_refuses_to_join_shards_running_on_another_selection(paths):
    paths.selection.parent.mkdir(parents=True, exist_ok=True)
    paths.selection.write_text('{"episode_id": "a"}\n', encoding="utf-8")
    other = asr.Shard(1, 2)
    started = asr._process_started(os.getpid())
    shard_file(paths, other, "lock").parent.mkdir(parents=True, exist_ok=True)
    shard_file(paths, other, "lock").write_text(f"{os.getpid()}\n{started}\nolder-selection\n")

    with pytest.raises(asr.AsrLocked, match="selection"), asr.run_lock(paths, asr.Shard(0, 2)):
        pass


def test_a_shard_joins_shards_running_on_the_same_selection(paths):
    paths.selection.parent.mkdir(parents=True, exist_ok=True)
    paths.selection.write_text('{"episode_id": "a"}\n', encoding="utf-8")
    other = asr.Shard(1, 2)
    started = asr._process_started(os.getpid())
    fingerprint = asr._selection_fingerprint(paths)
    shard_file(paths, other, "lock").parent.mkdir(parents=True, exist_ok=True)
    shard_file(paths, other, "lock").write_text(f"{os.getpid()}\n{started}\n{fingerprint}\n")

    with asr.run_lock(paths, asr.Shard(0, 2)):
        pass
