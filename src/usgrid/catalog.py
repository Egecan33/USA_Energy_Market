"""The usgrid dataset catalog: one call key per dataset, in the style of eptr2's path map.

The catalog is plain YAML shipped with the package. It needs no network and no pandas, so
discovery (`list`, `search`, `describe`) works before any fetch library is installed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import cache
from importlib import resources
from typing import Any

import yaml

OPERATORS = ("pjm", "miso", "ercot", "spp", "caiso", "nyiso", "isone", "eia", "ferc")
CATEGORIES = (
    "price-da",
    "price-rt",
    "load",
    "load-forecast",
    "generation",
    "renewables-forecast",
    "constraints",
    "ancillary",
    "outages",
    "queue",
    "interchange",
    "gas",
    "reference",
)
ACCESS = ("open", "key", "us-only", "session")
PUDL_LIBRARY = "usgrid.pudl"


@dataclass(frozen=True)
class Backend:
    library: str
    cls: str
    method: str
    kwargs: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Dataset:
    key: str
    operator: str
    category: str
    title: str
    backend: Backend
    resolution: str
    published: str
    access: str
    env: tuple[str, ...]
    eptr2: str | None
    learn: tuple[str, ...]
    source_feed: str
    pitfalls: tuple[str, ...]
    params: dict[str, str] = field(default_factory=dict)
    keys: tuple[str, ...] = ()

    @property
    def release(self) -> str | None:
        """The pinned PUDL release behind this entry. EQR has one live set and no release."""
        if self.backend.library != PUDL_LIBRARY or self.backend.method.startswith("eqr_"):
            return None
        from usgrid.pudl import RELEASE

        return RELEASE

    def as_dict(self) -> dict[str, Any]:
        return {
            "key": self.key,
            "operator": self.operator,
            "category": self.category,
            "title": self.title,
            "backend": f"{self.backend.library}.{self.backend.cls}.{self.backend.method}",
            "resolution": self.resolution,
            "published": self.published,
            "access": self.access,
            "env": list(self.env),
            "eptr2": self.eptr2,
            "learn": list(self.learn),
            "source_feed": self.source_feed,
            "params": dict(self.params),
            "fixed": dict(self.backend.kwargs),
            "release": self.release,
            "pitfalls": list(self.pitfalls),
        }


class CatalogError(ValueError):
    """The catalog file breaks its own contract."""


def _parse(key: str, raw: dict[str, Any]) -> Dataset:
    required = (
        "operator", "category", "title", "backend", "resolution",
        "published", "access", "source_feed",
    )
    missing = [name for name in required if name not in raw]
    if missing:
        raise CatalogError(f"{key}: missing {', '.join(missing)}")
    if raw["operator"] not in OPERATORS:
        raise CatalogError(f"{key}: unknown operator {raw['operator']!r}")
    if raw["category"] not in CATEGORIES:
        raise CatalogError(f"{key}: unknown category {raw['category']!r}")
    if raw["access"] not in ACCESS:
        raise CatalogError(f"{key}: unknown access {raw['access']!r}")
    if not key.startswith(f"{raw['operator']}-"):
        raise CatalogError(f"{key}: key must start with its operator")
    b = raw["backend"]
    return Dataset(
        key=key,
        operator=raw["operator"],
        category=raw["category"],
        title=raw["title"],
        backend=Backend(b["library"], b["cls"], b["method"], dict(b.get("kwargs") or {})),
        resolution=str(raw["resolution"]),
        published=str(raw["published"]),
        access=raw["access"],
        env=tuple(raw.get("env") or ()),
        eptr2=raw.get("eptr2"),
        learn=tuple(raw.get("learn") or ()),
        source_feed=str(raw["source_feed"]),
        pitfalls=tuple(raw.get("pitfalls") or ()),
        params=dict(raw.get("params") or {}),
        keys=tuple(raw.get("keys") or ()),
    )


@cache
def load_catalog() -> dict[str, Dataset]:
    text = resources.files("usgrid").joinpath("catalog.yaml").read_text(encoding="utf-8")
    raw = yaml.safe_load(text)["datasets"]
    return {key: _parse(key, value) for key, value in raw.items()}


def get(key: str) -> Dataset:
    catalog = load_catalog()
    if key not in catalog:
        close = [k for k in catalog if key in k or k in key]
        hint = f" Did you mean: {', '.join(close[:5])}?" if close else ""
        raise KeyError(f"Unknown dataset {key!r}.{hint}")
    return catalog[key]


def list_datasets(operator: str | None = None, category: str | None = None) -> list[Dataset]:
    return [
        d
        for d in load_catalog().values()
        if (operator is None or d.operator == operator)
        and (category is None or d.category == category)
    ]


def search(keyword: str) -> list[Dataset]:
    """Match every word of `keyword` against key, title, feed name and eptr2 key."""
    words = keyword.lower().split()
    hits = []
    for d in load_catalog().values():
        haystack = " ".join([d.key, d.title, d.source_feed, d.eptr2 or "", d.category]).lower()
        if all(w in haystack for w in words):
            hits.append(d)
    return hits


def by_eptr2(eptr2_key: str) -> list[Dataset]:
    """US datasets that play the role of an eptr2 call key, for example `mcp` or `smp`."""
    return [d for d in load_catalog().values() if d.eptr2 == eptr2_key]
