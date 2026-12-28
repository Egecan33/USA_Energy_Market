"""Loaders for the hand-curated YAML registries in registry/."""

from __future__ import annotations

from typing import Literal

import yaml
from pydantic import BaseModel, Field

from kb.config import Paths, get_paths
from kb.models import Show

EntityKind = Literal["market", "agency", "company", "organization", "person", "law", "event"]
Importance = Literal["seminal", "core", "recent", "supporting"]

# libyaml reads the 1.6 MB of registry files about ten times faster than the pure Python loader.
_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


class Pillar(BaseModel):
    id: str
    name: str
    scope: str = ""


class Concept(BaseModel):
    name: str
    aliases: list[str] = Field(default_factory=list)
    pillars: list[str] = Field(default_factory=list)
    definition: str = ""
    no_autolink: list[str] = Field(default_factory=list)


class Entity(BaseModel):
    name: str
    kind: EntityKind
    aliases: list[str] = Field(default_factory=list)
    pillars: list[str] = Field(default_factory=list)
    note: str = ""
    no_autolink: list[str] = Field(default_factory=list)


class Taxonomy(BaseModel):
    pillars: list[Pillar] = Field(default_factory=list)
    concepts: list[Concept] = Field(default_factory=list)
    entities: list[Entity] = Field(default_factory=list)


class PaperEntry(BaseModel):
    """One academic paper in registry/papers.yaml."""

    id: str
    title: str
    authors: list[str] = Field(default_factory=list)
    year: int | None = None
    venue: str | None = None
    doi: str | None = None
    # Opt in to authoritative nonempty identity fields; acquisition remains provider-owned.
    prefer_registry_metadata: bool = False
    url: str | None = None
    importance: Importance = "supporting"
    pillars: list[str] = Field(default_factory=list)
    why: str = ""


class ReportEntry(BaseModel):
    """One report or grey-literature document in registry/reports.yaml."""

    id: str
    title: str
    publisher: str
    year: int | None = None
    url: str | None = None
    pdf_url: str | None = None
    cadence: str | None = None
    importance: Importance = "supporting"
    pillars: list[str] = Field(default_factory=list)
    why: str = ""


def _load_yaml(path) -> dict:
    if not path.exists():
        return {}
    return yaml.load(path.read_text(encoding="utf-8"), Loader=_LOADER) or {}


def load_shows(paths: Paths | None = None) -> list[Show]:
    paths = paths or get_paths()
    raw = _load_yaml(paths.registry / "podcasts.yaml")
    return [Show.model_validate(entry) for entry in raw.get("shows", [])]


def load_taxonomy(paths: Paths | None = None) -> Taxonomy:
    paths = paths or get_paths()
    return Taxonomy.model_validate(_load_yaml(paths.registry / "taxonomy.yaml"))


def load_papers(paths: Paths | None = None) -> list[PaperEntry]:
    paths = paths or get_paths()
    raw = _load_yaml(paths.registry / "papers.yaml")
    return [PaperEntry.model_validate(entry) for entry in raw.get("papers", [])]


def load_reports(paths: Paths | None = None) -> list[ReportEntry]:
    paths = paths or get_paths()
    raw = _load_yaml(paths.registry / "reports.yaml")
    return [ReportEntry.model_validate(entry) for entry in raw.get("reports", [])]
