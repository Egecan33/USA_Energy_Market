"""Shared data models. These are the contracts between pipeline stages."""

from __future__ import annotations

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field

FREE_PREVIEW_NOTICE = "this is a free preview of a paid episode"

ShowTier = Literal["core", "extended", "watch"]
ShowAccess = Literal["open", "partial", "paywalled", "spotify-exclusive"]
TranscriptSource = Literal[
    "publisher-rss", "publisher-web", "youtube-captions", "asr-parakeet", "asr-whisper"
]


class Show(BaseModel):
    """One podcast, as curated in registry/podcasts.yaml."""

    id: str
    name: str
    hosts: list[str] = Field(default_factory=list)  # the current line-up
    past_hosts: list[str] = Field(default_factory=list)  # "Name (last heard 2025-12)"
    publisher: str | None = None
    rss: str | None = None
    apple_id: int | None = None
    spotify_url: str | None = None
    youtube: str | None = None
    website: str | None = None
    tier: ShowTier = "extended"
    access: ShowAccess = "open"
    pillars: list[str] = Field(default_factory=list)
    focus: str = ""
    perspective: str = ""
    web_transcripts: bool = False
    relevance_filter: bool = False


class TranscriptRef(BaseModel):
    """A <podcast:transcript> entry from a feed."""

    url: str
    mime: str | None = None
    language: str | None = None
    rel: str | None = None


class Episode(BaseModel):
    """One episode as catalogued from a feed."""

    id: str
    show_id: str
    guid: str
    title: str
    date: date
    duration_sec: int | None = None
    description: str = ""
    link: str | None = None
    audio_url: str | None = None
    season: int | None = None
    number: int | None = None
    transcript_refs: list[TranscriptRef] = Field(default_factory=list)

    @property
    def is_free_preview(self) -> bool:
        """Whether the publisher says the feed carries only the preview of a paid episode.

        Substack writes this notice at the top of the description, and the feed audio then
        stops a few minutes in, so a transcript of it covers only the start of the episode.
        """
        return FREE_PREVIEW_NOTICE in " ".join(self.description.lower().split())


class Segment(BaseModel):
    """A contiguous run of speech. Timing is optional for untimed publisher text."""

    start: float | None = None
    end: float | None = None
    speaker: str | None = None
    text: str


class Transcript(BaseModel):
    """The raw-layer record of one episode's transcript."""

    episode_id: str
    source: TranscriptSource
    engine: str | None = None
    language: str = "en"
    source_url: str | None = None
    fetched_at: datetime
    # The fingerprint of the spelling rules this text went through. None means no record of any.
    corrections: str | None = None
    segments: list[Segment]

    @property
    def word_count(self) -> int:
        return sum(len(segment.text.split()) for segment in self.segments)
