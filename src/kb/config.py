"""Canonical repository paths. Every module resolves locations through this file."""

from __future__ import annotations

import os
from pathlib import Path

USER_AGENT = "energy-kb/0.1 (personal research knowledge base)"


def repo_root() -> Path:
    """Return the repo root. `KB_ROOT` overrides it so tests can run against a temp tree."""
    override = os.environ.get("KB_ROOT")
    if override:
        return Path(override).resolve()
    return Path(__file__).resolve().parents[2]


class Paths:
    """All repository locations, derived from a root directory."""

    def __init__(self, root: Path | None = None) -> None:
        self.root = (root or repo_root()).resolve()

        self.registry = self.root / "registry"
        self.schemas = self.root / "schemas"

        self.data = self.root / "data"
        self.catalog = self.data / "catalog"
        self.catalog_episodes = self.catalog / "episodes"
        self.catalog_papers = self.catalog / "papers.jsonl"
        self.selection = self.catalog / "selection.jsonl"
        self.transcripts = self.data / "transcripts"
        self.text_papers = self.data / "text" / "papers"
        self.mined_episodes = self.data / "mined" / "episodes"
        self.mined_papers = self.data / "mined" / "papers"
        self.manifests = self.data / "manifests"
        self.cache = self.data / "cache"
        self.cache_audio = self.cache / "audio"
        self.cache_papers = self.cache / "papers"
        self.cache_html = self.cache / "html"
        self.search_db = self.cache / "search.db"

        self.vault = self.root / "vault"
        self.atlas = self.vault / "00 Atlas"
        self.concepts = self.vault / "10 Concepts"
        self.markets = self.vault / "20 Markets"
        self.actors = self.vault / "30 Actors"
        self.rules_events = self.vault / "40 Rules and Events"
        self.insights = self.vault / "50 Insights"
        self.playbooks = self.vault / "60 Playbooks"
        self.field_guides = self.vault / "70 Field Guides"
        self.library = self.vault / "80 Library"
        self.lib_papers = self.library / "Papers"
        self.lib_reports = self.library / "Reports"
        self.lib_books = self.library / "Books"
        self.lib_data_sources = self.library / "Data Sources"
        self.lib_shows = self.library / "Podcasts" / "Shows"
        self.lib_episodes = self.library / "Podcasts" / "Episodes"
        self.lib_transcripts = self.library / "Podcasts" / "Transcripts"
        self.system = self.vault / "90 System"

        self.dashboard = self.root / "dashboard"
        self.dashboard_app = self.dashboard / "app"
        self.dashboard_labs = self.dashboard / "labs"
        self.dashboard_content = self.dashboard / "content"
        self.dashboard_vendor = self.dashboard / "vendor"
        self.dashboard_output = self.dashboard / "dist" / "index.html"


def get_paths() -> Paths:
    return Paths()
