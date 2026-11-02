"""Build the registries from their shards.

Agents write one library shard and one taxonomy shard per pillar, so a paper or concept that
matters to two pillars arrives twice, in two spellings. `kb registry merge` turns the shards into
the files every other command reads, by rule, so that a rerun gives the same bytes.

Shards are read in sorted file order, and "first" means first in that order. An unreadable shard
or bad entry costs itself alone and is reported, as taxonomy shards may still be being written.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from itertools import count
from pathlib import Path
from typing import Any, get_args
from urllib.parse import urlsplit

import yaml
from pydantic import BaseModel, Field, ValidationError

from kb.autolink import SHORT_ALIAS_LENGTH
from kb.config import Paths
from kb.io import atomic_write_text
from kb.papers import normalize_doi
from kb.registry import Concept, Entity, Importance, PaperEntry, Pillar, ReportEntry
from kb.textutil import normalize_for_match, printable_line

PILLARS = (
    Pillar(
        id="grid-fundamentals",
        name="Grid Fundamentals",
        scope="Physics and economics of the grid: dispatch, merit order, reserves",
    ),
    Pillar(
        id="wholesale-design",
        name="Wholesale Market Design",
        scope="LMP, day-ahead and real-time, ancillary services, scarcity pricing, mitigation",
    ),
    Pillar(
        id="capacity-adequacy",
        name="Capacity and Resource Adequacy",
        scope="Capacity markets, ELCC, resource adequacy, reliability standards",
    ),
    Pillar(
        id="regional-markets",
        name="Regional Markets",
        scope=(
            "PJM, MISO, ERCOT, CAISO/EDAM, SPP/Markets+, NYISO, ISO-NE, "
            "non-RTO West and Southeast"
        ),
    ),
    Pillar(
        id="transmission-interconnection",
        name="Transmission and Interconnection",
        scope="Planning, cost allocation, queues, GETs, permitting, Orders 2023 and 1920",
    ),
    Pillar(
        id="regulation-institutions",
        name="Regulation and Institutions",
        scope="FPA, FERC, state PUCs, rate cases, restructuring history, case law",
    ),
    Pillar(
        id="utilities-finance",
        name="Utilities and Finance",
        scope=(
            "Regulated utility model, ROE, capex, munis and co-ops, wildfire liability, "
            "securitization"
        ),
    ),
    Pillar(
        id="generation",
        name="Generation",
        scope="Gas, coal, nuclear, wind, solar, hydro, geothermal: cost, tech, supply chain",
    ),
    Pillar(
        id="storage-flexibility",
        name="Storage and Flexibility",
        scope="Batteries, revenue stacks, tolling, DERs, VPPs, demand response",
    ),
    Pillar(
        id="demand-load-growth",
        name="Demand and Load Growth",
        scope="Data centers and AI, electrification, large-load tariffs, co-location",
    ),
    Pillar(
        id="natural-gas",
        name="Natural Gas",
        scope="Henry Hub, basis, pipelines, storage, production, LNG",
    ),
    Pillar(
        id="oil-refined-products",
        name="Oil and Refined Products",
        scope="WTI/Brent, Cushing, shale economics, refining, SPR, crude exports",
    ),
    Pillar(
        id="coal-nuclear-fuel",
        name="Coal and Nuclear Fuel",
        scope="Coal markets, uranium, enrichment, HALEU, fuel cycle",
    ),
    Pillar(
        id="environmental-markets",
        name="Environmental Markets",
        scope=(
            "RGGI, California cap-and-invest, RECs, hourly matching, RFS/RINs, LCFS, EPA rules"
        ),
    ),
    Pillar(
        id="federal-policy-tax",
        name="Federal Policy and Tax",
        scope=(
            "IRA and OBBBA, 45Y/48E/45X/45Q/45V, FEOC, transferability, tariffs, emergency orders"
        ),
    ),
    Pillar(
        id="trading-risk",
        name="Trading and Risk",
        scope="Forwards, options, FTRs/CRRs, virtuals, spark spreads, hedging, credit",
    ),
    Pillar(
        id="project-finance-development",
        name="Project Finance and Development",
        scope="PPAs, tax equity, merchant risk, development, EPC",
    ),
    Pillar(
        id="retail-affordability",
        name="Retail and Affordability",
        scope="Retail choice, CCAs, net metering, tariffs, bills, affordability",
    ),
    Pillar(
        id="reliability-resilience",
        name="Reliability and Resilience",
        scope="NERC, Uri, Elliott, extreme weather, wildfire, cyber",
    ),
    Pillar(
        id="data-analytics",
        name="Data and Analytics",
        scope="EIA, ISO data, FERC forms, gridstatus, PUDL, modeling tools",
    ),
)

_PILLAR_IDS = frozenset(pillar.id for pillar in PILLARS)
_IMPORTANCE = get_args(Importance)  # strongest first
_NO_FOLDING = 1_000_000  # a folded line would make every edit to a `why` a three-line diff
_PUBLISHER_TAIL = re.compile(r"\([^)]*\)|,.*$|\b(?:llc|inc|ltd|the)\b", re.IGNORECASE)
# Dropped before names are compared, so that `US EPA` and `The EPA` nest, as do the two spellings
# of `United States`.
_NAME_NOISE = frozenset({"the", "u", "us", "s", "united", "states"})
# Capitalised, these open ordinary sentences. In capitals they stay linkable, since autolink
# matches short forms exactly and `CAP` in prose is the acronym.
_EVERYDAY_WORDS = frozenset(
    {
        "apex", "bank", "base", "bid", "bill", "block", "bond", "call", "cap", "card", "cost",
        "crude", "curve", "dated", "debt", "duck", "form", "fuel", "gas", "grid", "heat", "hedge",
        "hub", "load", "loan", "lock", "long", "meter", "oil", "order", "park", "peak", "pipe",
        "plan", "plant", "power", "price", "put", "queue", "rate", "rider", "rule", "scout",
        "share", "shale", "short", "solar", "spark", "spot", "stack", "steel", "storm", "swap",
        "tax", "toll", "trade", "trust", "wind", "wire", "yield",
    }
)  # fmt: skip


class _Book(BaseModel):
    """One book in registry/books.yaml. Only render reads these, as raw mappings."""

    id: str
    title: str
    authors: list[str] = Field(default_factory=list)
    year: int | None = None
    publisher: str | None = None
    url: str | None = None
    importance: Importance = "supporting"
    pillars: list[str] = Field(default_factory=list)
    why: str = ""


class _Dataset(BaseModel):
    """One data source in registry/data_sources.yaml. Render reads these as raw mappings too."""

    id: str
    name: str
    publisher: str | None = None
    url: str | None = None
    cadence: str | None = None
    access: str | None = None
    pillars: list[str] = Field(default_factory=list)
    what: str = ""
    why: str = ""


@dataclass(frozen=True)
class Count:
    read: int
    kept: int


@dataclass
class MergeResult:
    counts: dict[str, Count] = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)  # decisions a person may want to review
    errors: list[str] = field(default_factory=list)  # what was skipped, and why


class _Groups:
    """Disjoint sets of indexes. A set is known by its earliest member."""

    def __init__(self, size: int) -> None:
        self._parents = list(range(size))

    def leader(self, index: int) -> int:
        while self._parents[index] != index:
            self._parents[index] = self._parents[self._parents[index]]
            index = self._parents[index]
        return index

    def join(self, first: int, second: int) -> None:
        low, high = sorted((self.leader(first), self.leader(second)))
        self._parents[high] = low

    def of[ItemT](self, items: list[ItemT]) -> list[list[ItemT]]:
        """The items of each set in their original order, earliest set first."""
        members: dict[int, list[ItemT]] = defaultdict(list)
        for index, item in enumerate(items):
            members[self.leader(index)].append(item)
        return [members[leader] for leader in sorted(members)]


def _read_shards(folder: Path, result: MergeResult) -> list[tuple[str, dict]]:
    """Return each readable shard, by pillar, in sorted file order. An empty file adds nothing."""
    shards = []
    for path in sorted(folder.glob("*.yaml"), key=lambda item: item.name):
        if path.stem not in _PILLAR_IDS:
            result.errors.append(f"{path.name}: not named for a pillar, skipped")
            continue
        try:
            raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, ValueError, yaml.YAMLError) as error:
            result.errors.append(f"{path.name}: skipped: {printable_line(str(error))}")
            continue
        if isinstance(raw, dict):
            shards.append((path.stem, raw))
        elif raw is not None:
            result.errors.append(f"{path.name}: skipped: not a mapping")
    return shards


def _label(row: Any) -> str:
    return row.title if hasattr(row, "title") else row.name


def _key(text: str) -> str:
    """Normalise for comparing. A plus sign counts: `OPEC+` and `LEU+` are not `OPEC` and `LEU`."""
    return normalize_for_match(text.replace("&", " and ").replace("+", " plus "))


def _pillars_of(row: BaseModel, shard: str, result: MergeResult) -> list[str]:
    """Everything in a shard belongs to its pillar. The taxonomy shards state nothing else."""
    pillars = dict.fromkeys([*row.pillars, shard])
    unknown = [pillar for pillar in pillars if pillar not in _PILLAR_IDS]
    if unknown:
        result.errors.append(f"{shard}.yaml: {_label(row)}: unknown pillars dropped: {unknown}")
    return [pillar for pillar in pillars if pillar in _PILLAR_IDS]


def _rejection(entry: Any, error: Exception | str) -> str:
    named = entry.get("id") or entry.get("name") if isinstance(entry, dict) else None
    if isinstance(error, ValidationError):
        first = error.errors(include_url=False, include_input=False)[0]
        error = f"{'.'.join(map(str, first['loc']))}: {first['msg']}"
    return f"{named or printable_line(str(entry))[:60]}: {error}"


def _valid_rows(
    shards: list[tuple[str, dict]], key: str, model: type[BaseModel], result: MergeResult
) -> list[Any]:
    """Read the entries under `key`. Anything a loader would refuse goes no further."""
    rows = []
    for shard, raw in shards:
        entries = raw.get(key) or []
        if not isinstance(entries, list):
            result.errors.append(f"{shard}.yaml: {key} is not a list, skipped")
            continue
        for entry in entries:
            try:
                row = model.model_validate(entry)
            except ValidationError as error:
                result.errors.append(f"{shard}.yaml: {key}: {_rejection(entry, error)}")
                continue
            if not _key(_label(row)):
                reason = _rejection(entry, "no usable name")
                result.errors.append(f"{shard}.yaml: {key}: {reason}")
                continue
            row.pillars = _pillars_of(row, shard, result)
            rows.append(row)
    return rows


def _url_key(url: str) -> str:
    """Compare addresses whatever their scheme, `www.`, host case or trailing slash."""
    try:
        parts = urlsplit(url.strip())
    except ValueError:
        return url.strip().casefold()
    address = parts.netloc.lower().removeprefix("www.") + parts.path.rstrip("/")
    return f"{address}?{parts.query}" if parts.query else address


def _surname(row: Any) -> str:
    words = normalize_for_match(row.authors[0]).split() if row.authors else []
    return words[-1] if words else ""


def _publisher_key(publisher: str) -> str:
    """Reduce a publisher to its name. Shards add `(Market Monitor for PJM)`, `, LLC` and so on."""
    return normalize_for_match(_PUBLISHER_TAIL.sub(" ", publisher.replace(".", "")))


def _paper_keys(row: PaperEntry) -> Iterator[tuple]:
    if doi := normalize_doi(row.doi):
        yield "doi", doi
    # With the surname, because `Electricity Market Design` is the title of several papers.
    yield "title", _key(row.title), _surname(row)


def _report_keys(row: ReportEntry) -> Iterator[tuple]:
    title = _key(row.title)
    yield "edition", title, _publisher_key(row.publisher)
    if row.pdf_url:
        yield "document", _url_key(row.pdf_url)
    if row.url:
        # A web page proves nothing alone. NERC's event-analysis page is the `url` of seven
        # different reports, and one PJM page of every section of its State of the Market.
        address = _url_key(row.url)
        if address.partition("?")[0].lower().endswith(".pdf"):
            yield "document", address
        else:
            yield "page", address, title


def _book_keys(row: _Book) -> Iterator[tuple]:
    yield "title", _key(row.title), _surname(row)


def _dataset_keys(row: _Dataset) -> Iterator[tuple]:
    yield "name", _key(row.name)


def _same_work(first: Any, second: Any) -> bool:
    """Whether two entries with one ID are one work. In the shards they nearly always are.

    They are spelled differently often enough, as `Grid Status` and `gridstatus`, that only a
    conflict says no: two DOIs, or titles with little in common at different addresses.
    """
    dois = normalize_doi(getattr(first, "doi", None)), normalize_doi(getattr(second, "doi", None))
    if all(dois) and dois[0] != dois[1]:
        return False
    if first.url and second.url and _url_key(first.url) == _url_key(second.url):
        return True
    words = [set(_key(_label(row)).split()) for row in (first, second)]
    return 2 * len(words[0] & words[1]) >= min(map(len, words))


def _grouped(rows: list[Any], keys_of: Callable[[Any], Iterable[tuple]]) -> list[list[Any]]:
    groups = _Groups(len(rows))
    holders: dict[tuple, int] = {}
    by_id: dict[str, list[int]] = defaultdict(list)
    for index, row in enumerate(rows):
        for key in keys_of(row):
            groups.join(holders.setdefault(key, index), index)
        for other in by_id[row.id]:
            if _same_work(rows[other], row):
                groups.join(other, index)
        by_id[row.id].append(index)
    return groups.of(rows)


def _year(row: Any) -> int:
    return getattr(row, "year", None) or 0


def _fullest(texts: Iterable[str]) -> str:
    return max(texts, key=lambda text: len(text.strip()), default="").strip()


def _merged_entry(group: list[Any]) -> Any:
    """One entry for duplicates listed in shard order.

    The newest edition speaks for the bibliographic fields, and a copy of that edition fills its
    gaps. An older edition cannot, as its PDF is not the one the year now names.
    """
    newest = max(group, key=_year)
    fields = newest.model_dump()
    for name, value in fields.items():
        if not value:
            copies = (getattr(row, name) for row in group if _year(row) == _year(newest))
            fields[name] = next(filter(None, copies), value)
    fields["id"] = group[0].id
    fields["pillars"] = list(dict.fromkeys(pillar for row in group for pillar in row.pillars))
    for name in {"why", "what"} & fields.keys():
        fields[name] = _fullest(getattr(row, name) for row in group)
    if "importance" in fields:
        fields["importance"] = min((row.importance for row in group), key=_IMPORTANCE.index)
    return type(newest).model_validate(fields)


def _make_ids_unique(shelves: dict[str, list[Any]], result: MergeResult) -> None:
    """Give a repeated ID the next free number. The catalog and PDF cache share one namespace.

    They live in one folder on a file system that ignores case, so IDs differing by case clash.
    Every ID a shard gave is reserved first, so a new number never takes one.
    """
    taken = {entry.id.casefold() for rows in shelves.values() for entry in rows}
    seen: set[str] = set()
    for shelf, rows in shelves.items():
        for entry in rows:
            if entry.id.casefold() in seen:
                numbered = (f"{entry.id}-{number}" for number in count(2))
                unused = next(new for new in numbered if new.casefold() not in taken)
                result.notes.append(f"{shelf}: {entry.id} repeated, renamed {unused}")
                entry.id = unused
                taken.add(unused.casefold())
            seen.add(entry.id.casefold())


def _sort_key(entry: Any) -> tuple:
    importance = getattr(entry, "importance", _IMPORTANCE[-1])
    return _IMPORTANCE.index(importance), -_year(entry), entry.id


def _plain(entry: BaseModel) -> dict:
    return {
        key: value
        for key, value in entry.model_dump().items()
        if value not in (None, "", [])
        and not (key == "prefer_registry_metadata" and value is False)
    }


def _yaml_text(part: str, body: dict) -> str:
    header = (
        f"# Generated from registry/shards/{part} by `kb registry merge`. "
        "Edit the shards, not this file.\n"
    )
    dumped = yaml.safe_dump(body, sort_keys=False, allow_unicode=True, width=_NO_FOLDING)
    return header + dumped


_SHELVES: tuple[tuple[str, str, type[BaseModel], Callable[[Any], Iterable[tuple]]], ...] = (
    ("papers", "papers.yaml", PaperEntry, _paper_keys),
    ("reports", "reports.yaml", ReportEntry, _report_keys),
    ("books", "books.yaml", _Book, _book_keys),
    ("datasets", "data_sources.yaml", _Dataset, _dataset_keys),
)


def _merge_library(paths: Paths, result: MergeResult) -> None:
    shards = _read_shards(paths.registry / "shards" / "library", result)
    if not shards:
        result.notes.append("library: no shards, nothing written")
        return
    shelves = {}
    for key, _, model, keys_of in _SHELVES:
        rows = _valid_rows(shards, key, model, result)
        shelves[key] = [_merged_entry(group) for group in _grouped(rows, keys_of)]
        result.counts[key] = Count(len(rows), len(shelves[key]))
    _make_ids_unique(shelves, result)
    outputs = {
        file_name: _yaml_text(
            "library", {key: [_plain(row) for row in sorted(shelves[key], key=_sort_key)]}
        )
        for key, file_name, _, _ in _SHELVES
    }
    for file_name, text in outputs.items():
        atomic_write_text(paths.registry / file_name, text)


def _name_words(name: str) -> set[str]:
    return {word.rstrip("s") for word in _key(name).split() if word not in _NAME_NOISE}


def _names_nest(first: str, second: str) -> bool:
    """Whether one name is the other with words added, as in `Order 2222` and `FERC Order 2222`."""
    words = _name_words(first), _name_words(second)
    return all(words) and (words[0] <= words[1] or words[1] <= words[0])


def _claim(term: str) -> str:
    """What two entries must share to want one term. Autolink keeps `VAR` and `VaR` apart too."""
    return term if len(term) <= SHORT_ALIAS_LENGTH else _key(term)


def _spelling(term: str) -> str:
    """Tell terms apart as autolink does: short forms exactly, long ones ignoring case."""
    return term if len(term) <= SHORT_ALIAS_LENGTH else term.casefold()


def _grouped_terms(rows: list[Concept | Entity]) -> list[list[Concept | Entity]]:
    """Group the rows that name one thing.

    A shared name decides it, and so does a name that is another row's alias. A shared alias
    alone does not, as `ATC` could be a transfer capability or a power strip. It takes names that
    nest as well, which still finds two spellings of the Department of Energy.
    """
    groups = _Groups(len(rows))
    names: dict[str, int] = {}
    named: dict[str, int] = {}
    for index, row in enumerate(rows):
        groups.join(names.setdefault(_key(row.name), index), index)
        named.setdefault(_claim(row.name), index)
    claims: dict[str, int] = {}
    for index, row in enumerate(rows):
        for claim in map(_claim, filter(_key, row.aliases)):
            if claim in named:
                groups.join(named[claim], index)
            elif _names_nest(rows[claims.setdefault(claim, index)].name, row.name):
                groups.join(claims[claim], index)
    return groups.of(rows)


def _is_ambiguous(alias: str) -> bool:
    """Whether linking this short alias would catch prose that means something else."""
    if len(alias) > SHORT_ALIAS_LENGTH:
        return False
    if len(alias) <= 2 or (alias.isalpha() and alias.islower()):
        return True
    return not alias.isupper() and alias.casefold() in _EVERYDAY_WORDS


def _assigned_aliases(
    groups: list[list[Concept | Entity]], result: MergeResult
) -> tuple[list[list[str]], set[str]]:
    """Give each alias to the first group that claims it, and return what was contested."""
    owners = {_claim(row.name): group[0].name for group in groups for row in group}
    contested: set[str] = set()
    collisions: dict[str, None] = {}
    assigned = []
    for group in groups:
        name = group[0].name
        aliases: dict[str, str] = {}
        terms = (term for row in group for term in (row.name, *row.aliases))
        for term in filter(_key, terms):
            claim = _claim(term)
            if owners.setdefault(claim, name) != name:
                contested.add(claim)
                collisions[f"alias {term}: kept on {owners[claim]}, dropped from {name}"] = None
            elif _spelling(term) != _spelling(name):
                aliases.setdefault(_spelling(term), term)
        assigned.append(list(aliases.values()))
    result.notes += collisions
    return assigned, contested


def _merged_term(
    group: list[Concept | Entity], aliases: list[str], no_autolink: list[str], result: MergeResult
) -> Concept | Entity:
    name = group[0].name
    others = dict.fromkeys(row.name for row in group if _key(row.name) != _key(name))
    if others:
        result.notes.append(f"merged {', '.join(others)} into {name}")
    pillars = list(dict.fromkeys(pillar for row in group for pillar in row.pillars))
    text = _fullest(row.note if isinstance(row, Entity) else row.definition for row in group)
    kinds = list(dict.fromkeys(row.kind for row in group if isinstance(row, Entity)))
    if len(kinds) > 1:
        result.notes.append(f"kind of {name}: kept {kinds[0]}, also given {', '.join(kinds[1:])}")
    if kinds:  # A name in both lists has one note, in the folder its kind picks.
        return Entity(
            name=name,
            kind=kinds[0],
            aliases=aliases,
            pillars=pillars,
            note=text,
            no_autolink=no_autolink,
        )
    return Concept(
        name=name, aliases=aliases, pillars=pillars, definition=text, no_autolink=no_autolink
    )


def _merge_taxonomy(paths: Paths, result: MergeResult) -> None:
    shards = _read_shards(paths.registry / "shards" / "taxonomy", result)
    if not shards:
        result.notes.append("taxonomy: no shards, nothing written")
        return
    rows: list[Concept | Entity] = []
    for shard in shards:
        rows += _valid_rows([shard], "concepts", Concept, result)
        rows += _valid_rows([shard], "entities", Entity, result)

    groups = _grouped_terms(rows)
    assigned, contested = _assigned_aliases(groups, result)
    blocked = set()
    for row in rows:
        # Local blocks ignore case, but only their owner's actual short spellings may travel.
        local_blocks = {term.casefold() for term in row.no_autolink}
        normalized_blocks = {_claim(term) for term in row.no_autolink}
        for term in (row.name, *row.aliases):
            if term.casefold() in local_blocks or (
                len(term) > SHORT_ALIAS_LENGTH and _claim(term) in normalized_blocks
            ):
                blocked.add(_claim(term))
    terms = []
    for group, aliases in zip(groups, assigned, strict=True):
        no_autolink = [
            term
            for term in (group[0].name, *aliases)
            if _claim(term) in blocked
            or (term != group[0].name and _is_ambiguous(term))
            or (term in contested and len(term) <= SHORT_ALIAS_LENGTH)
        ]
        terms.append(_merged_term(group, aliases, no_autolink, result))

    terms.sort(key=lambda term: (term.name.casefold(), term.name))
    concepts = [_plain(term) for term in terms if isinstance(term, Concept)]
    entities = [_plain(term) for term in terms if isinstance(term, Entity)]
    read_concepts = sum(isinstance(row, Concept) for row in rows)
    result.counts["concepts"] = Count(read_concepts, len(concepts))
    result.counts["entities"] = Count(len(rows) - read_concepts, len(entities))
    pillars = [pillar.model_dump() for pillar in PILLARS]
    body = {"pillars": pillars, "concepts": concepts, "entities": entities}
    atomic_write_text(paths.registry / "taxonomy.yaml", _yaml_text("taxonomy", body))


def merge_registries(paths: Paths, only: str | None = None) -> MergeResult:
    """Write the registries from their shards. Rerunning is safe and changes nothing."""
    result = MergeResult()
    if only in (None, "library"):
        _merge_library(paths, result)
    if only in (None, "taxonomy"):
        _merge_taxonomy(paths, result)
    return result
