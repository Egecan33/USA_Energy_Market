"""Seed notes, so that every name the pipeline links to has a note.

A seed holds a definition at most. Agents and people write the rest, so `kb stubs` never
touches a note that exists, and seeds carry no `generated` flag.
"""

from __future__ import annotations

import json
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from kb.autolink import canonical_titles
from kb.config import Paths
from kb.notes import iter_notes, write_new_note
from kb.registry import Taxonomy, load_shows, load_taxonomy
from kb.render.markup import plain
from kb.textutil import normalize_for_match, safe_title


@dataclass(frozen=True)
class _Seed:
    kind: str
    name: str
    aliases: list[str] = field(default_factory=list)
    pillars: list[str] = field(default_factory=list)
    summary: str = ""


@dataclass
class StubResult:
    created: int = 0
    existing: int = 0
    errors: list[str] = field(default_factory=list)


def _folders(paths: Paths) -> dict[str, Path]:
    return {
        "concept": paths.concepts,
        "market": paths.markets,
        "agency": paths.actors / "Agencies",
        "company": paths.actors / "Companies",
        "organization": paths.actors / "Organizations",
        "person": paths.actors / "People",
        "law": paths.rules_events / "Laws and Orders",
        "event": paths.rules_events / "Events",
    }


def _one_line(error: Exception) -> str:
    return " ".join(str(error).split())


def _taxonomy_seeds(taxonomy: Taxonomy) -> list[_Seed]:
    concepts = [
        _Seed("concept", item.name, item.aliases, item.pillars, item.definition)
        for item in taxonomy.concepts
    ]
    entities = [
        _Seed(item.kind, item.name, item.aliases, item.pillars, item.note)
        for item in taxonomy.entities
    ]
    return concepts + entities


def _is_name(value: object) -> bool:
    """A name must be text with a word in it, or it would seed a note called Untitled."""
    return isinstance(value, str) and bool(normalize_for_match(value))


def _person(name: str, summary: str) -> _Seed:
    # NFC, like the link render writes, since links resolve by exact spelling.
    return _Seed("person", unicodedata.normalize("NFC", name), summary=summary)


def _role(guest: dict) -> str:
    parts = (guest.get("role"), guest.get("org"))
    role = ", ".join(part for part in parts if part and isinstance(part, str))
    return f"{plain(role)}." if role else ""


def _host_seeds(paths: Paths, errors: list[str]) -> list[_Seed]:
    try:
        shows = load_shows(paths)
    except Exception as error:  # A hand-edited registry can fail in any way.
        errors.append(f"podcasts.yaml: {_one_line(error)}")
        return []
    return [
        _person(host, f"Host of {show.name}.")
        for show in shows
        for host in show.hosts
        if _is_name(host)
    ]


def _guest_seeds(path: Path, errors: list[str]) -> list[_Seed]:
    """Seed one extraction's guests. A bad guest costs itself, not the others."""
    try:
        guests = json.loads(path.read_text(encoding="utf-8"))["guests"]
        named = [item for item in guests if isinstance(item, dict) and _is_name(item.get("name"))]
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(f"{path.name}: {_one_line(error)}")
        return []
    if len(named) < len(guests):
        errors.append(f"{path.name}: guests with no usable name: {len(guests) - len(named)}")
    return [_person(guest["name"], _role(guest)) for guest in named]


def _people_seeds(
    paths: Paths, taxonomy: Taxonomy, from_mined: bool, errors: list[str]
) -> list[_Seed]:
    """Seed the hosts, and mined guests if asked, that the taxonomy does not already name."""
    seeds = _host_seeds(paths, errors)
    if from_mined:
        for path in sorted(paths.mined_episodes.glob("*.json")):
            seeds += _guest_seeds(path, errors)
    known = canonical_titles(taxonomy)
    return [seed for seed in seeds if normalize_for_match(seed.name) not in known]


def _meta(seed: _Seed, title: str, today: str) -> dict:
    # The taxonomy spelling may hold characters a file name cannot, so it stays as an alias.
    # Link syntax does not: lint follows links in frontmatter, and a mined name is source text.
    names = dict.fromkeys((seed.name, *seed.aliases))
    return {
        "type": seed.kind,
        "title": title,
        "aliases": [
            name for name in names if name.casefold() != title.casefold() and "[[" not in name
        ],
        "pillars": list(seed.pillars),
        "tags": [f"pillar/{pillar}" for pillar in seed.pillars],
        "status": "seed",
        "created": today,
        "updated": today,
        "sources": [],
    }


def _body(seed: _Seed) -> str:
    summary = " ".join(seed.summary.split())
    return f"> {summary}" if summary else ""


def _title_key(title: str) -> str:
    """Compare titles as Obsidian and APFS do, ignoring case and Unicode form."""
    return unicodedata.normalize("NFD", unicodedata.normalize("NFD", title).casefold())


def create_stubs(paths: Paths, from_mined: bool = False, today: date | None = None) -> StubResult:
    """Write a seed for every name with no note. Rerunning resumes, as existing notes are kept."""
    stamp = (today or date.today()).isoformat()
    taxonomy = load_taxonomy(paths)
    result = StubResult()
    seeds = _taxonomy_seeds(taxonomy) + _people_seeds(paths, taxonomy, from_mined, result.errors)

    folders = _folders(paths)
    taken = {_title_key(note.stem) for note in iter_notes(paths.vault)}
    for seed in seeds:
        title = safe_title(seed.name)
        if _title_key(title) in taken:
            result.existing += 1
            continue
        path = folders[seed.kind] / f"{title}.md"
        try:
            # The check above covers the vault as scanned. This refuses to replace anything,
            # however the file system spells names and whatever arrived since.
            created = write_new_note(path, _meta(seed, title, stamp), _body(seed))
        except (OSError, ValueError) as error:
            result.errors.append(f"{title}: {_one_line(error)}")
            continue
        taken.add(_title_key(title))
        if created:
            result.created += 1
        else:
            result.existing += 1
    return result
