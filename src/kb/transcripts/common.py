"""What the transcript tiers share."""

from __future__ import annotations

from dataclasses import dataclass, field
from urllib.parse import urlparse

import httpx

from kb.config import Paths
from kb.corrections import Correction
from kb.models import Episode, Segment

MAX_REASON_CHARS = 300
ALLOWED_SCHEMES = ("http", "https")


@dataclass
class TierContext:
    client: httpx.Client
    paths: Paths
    # Set by --retry: what is cached may be the very thing that failed.
    refresh: bool = False
    # The shows whose listing this run has tried to refresh, each with why that failed, if it did.
    listed_channels: dict[str, str | None] = field(default_factory=dict)
    catalogs: dict[str, list[Episode]] = field(default_factory=dict)
    # One rule set for the whole run, so its transcripts all record the same fingerprint.
    corrections: list[Correction] = field(default_factory=list)


@dataclass
class Found:
    """A transcript that has passed the quality gate."""

    segments: list[Segment]
    source_url: str
    engine: str | None = None


class TierFailed(Exception):
    """A tier found no usable transcript. The message is the reason.

    `transient` marks a failure that says nothing about the episode, such as a timeout, so
    that the next run tries again without needing --retry.
    """

    def __init__(self, reason: str, transient: bool = False) -> None:
        super().__init__(reason)
        self.reason = reason
        self.transient = transient


def is_web_url(url: str | None) -> bool:
    """Feeds are untrusted, and httpx would treat another scheme as a retryable failure."""
    return bool(url) and urlparse(url).scheme in ALLOWED_SCHEMES


def describe(error: Exception) -> str:
    """Render an exception as a short, single-line reason for the failure log."""
    if isinstance(error, httpx.HTTPStatusError):
        return f"http {error.response.status_code}"
    return " ".join(f"{type(error).__name__}: {error}".split())[:MAX_REASON_CHARS]
