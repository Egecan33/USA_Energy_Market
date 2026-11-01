"""`kb asr`: local speech-to-text for episodes no publisher transcript covers."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

import typer

from kb import asr
from kb.config import get_paths

NAME = "asr"
EXIT_INTERRUPTED = 130

app = typer.Typer(no_args_is_help=True, help="Local speech-to-text.")


class EngineChoice(StrEnum):
    parakeet = "parakeet"
    whisper = "whisper"


def _speed_label(speed: float | None) -> str:
    return "unknown" if speed is None else f"{speed:.1f}x"


@app.command()
def run(
    limit: Annotated[
        int | None, typer.Option(min=1, help="Stop after this many unfinished episodes.")
    ] = None,
    engine: Annotated[
        EngineChoice, typer.Option(help="Speech-to-text engine.")
    ] = EngineChoice.parakeet,
    show: Annotated[
        list[str] | None, typer.Option(metavar="ID", help="Only this show. Repeatable.")
    ] = None,
    keep_audio: Annotated[
        bool, typer.Option("--keep-audio", help="Keep audio after transcribing.")
    ] = False,
    prefetch: Annotated[
        int, typer.Option(min=1, help="Downloads to keep ahead of the engine.")
    ] = 3,
    shard: Annotated[
        asr.Shard | None,
        typer.Option(
            parser=asr.Shard.parse,
            metavar="I/N",
            help="Take the selection positions where position % N == I. Run one process per I.",
        ),
    ] = None,
) -> None:
    """Transcribe selected episodes that have no transcript. Safe to kill and rerun."""
    paths = get_paths()
    share = shard or asr.WHOLE_QUEUE
    try:
        summary = asr.run_queue(
            asr.ENGINES[engine.value](),
            asr.load_queue(paths, show, share),
            paths,
            prefetch,
            keep_audio,
            limit=limit,
            report=typer.echo,
            shard=share,
        )
    except (asr.AsrLocked, asr.EngineUnavailable) as error:
        typer.echo(f"asr: {error}", err=True)
        raise typer.Exit(1) from error

    speed = summary.audio_sec / summary.compute_sec if summary.compute_sec else None
    line = (
        f"done={summary.done} failed={summary.failed} skipped={summary.skipped} "
        f"audio_h={summary.audio_sec / 3600:.2f} compute_h={summary.compute_sec / 3600:.2f} "
        f"speed={_speed_label(speed)}"
    )
    if summary.interrupted:
        typer.echo(f"{line} interrupted")
        raise typer.Exit(EXIT_INTERRUPTED)
    typer.echo(line)


@app.command()
def status() -> None:
    """Show progress through the selection, and the compute time left."""
    state = asr.queue_status(get_paths())
    eta = "unknown" if state.eta_hours is None else f"{state.eta_hours:.2f}"
    typer.echo(
        f"done={state.done} pending={state.pending} failed={state.failed} "
        f"audio_h={state.remaining_hours:.2f} speed={_speed_label(state.speed)} eta_h={eta}"
    )
