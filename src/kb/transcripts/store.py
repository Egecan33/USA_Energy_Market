"""Where transcripts live on disk. One JSON file per episode, written atomically."""

from __future__ import annotations

from pathlib import Path

from kb.config import Paths
from kb.io import write_model, write_new_model
from kb.models import Episode, Transcript


def transcript_path(paths: Paths, episode: Episode) -> Path:
    return paths.transcripts / episode.show_id / f"{episode.id}.json"


def has_transcript(paths: Paths, episode: Episode) -> bool:
    return transcript_path(paths, episode).exists()


def save_transcript(paths: Paths, episode: Episode, transcript: Transcript) -> None:
    write_model(transcript_path(paths, episode), transcript)


def save_new_transcript(paths: Paths, episode: Episode, transcript: Transcript) -> bool:
    """Save unless a transcript already exists, as ASR may have written one meanwhile."""
    return write_new_model(transcript_path(paths, episode), transcript)
