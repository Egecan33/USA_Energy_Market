"""Dated, cited settlement rules: which formula and parameters applied on an operating day.

The tables are YAML files next to this module, one per market. `rule` returns the version in
force on a date and refuses a date it has no version for, so a calculation never falls back on
today's rule by accident. The functions that use these rules live in `usgrid.settlement` for
PJM and in `usgrid.settlement_<market>` for the others.
docs/settlement-rules.md says what is covered, what is not verified and how to add a rule.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from functools import cache
from importlib import resources
from types import MappingProxyType
from typing import Any

import yaml

MARKETS = ("pjm", "miso", "spp", "isone", "ercot", "nyiso", "caiso")
STATUSES = ("verified", "unverified")
FROM_BASES = ("rule-change", "earliest-source")


class RuleTableError(ValueError):
    """A rule file breaks its own contract."""


class NoRuleInForce(LookupError):
    """The table has no version of this rule for the date asked."""


@dataclass(frozen=True)
class Source:
    """The text a rule version was read from. `opened` is the day we read the URL.

    `revision` is a number at PJM and the operator's own label elsewhere, such as "6.0.2".
    """

    document: str
    revision: int | float | str
    revision_date: date
    section: str
    pages: str
    url: str
    opened: date


@dataclass(frozen=True)
class Example:
    """A published example that a test reproduces."""

    document: str
    date: date
    pages: str
    url: str
    reproduces: str
    carried_over: str | None = None


@dataclass(frozen=True)
class Rule:
    """One version of a rule. `effective_to` is inclusive, and None while it is in force."""

    id: str
    market: str
    name: str
    effective_from: date
    effective_to: date | None
    from_basis: str
    source: Source
    formula: str
    units: str
    sign: str
    params: Mapping[str, Any]
    status: str
    status_note: str | None
    examples: tuple[Example, ...]
    notes: tuple[str, ...]

    def covers(self, on: date) -> bool:
        return self.effective_from <= on and (self.effective_to is None or on <= self.effective_to)


def _parse_version(rule_id: str, market: str, name: str, raw: dict[str, Any]) -> Rule:
    where = f"{rule_id} from {raw.get('effective_from')}"
    try:
        version = Rule(
            id=rule_id,
            market=market,
            name=name,
            effective_from=raw["effective_from"],
            effective_to=raw["effective_to"],
            from_basis=raw["from_basis"],
            source=Source(**raw["source"]),
            formula=raw["formula"],
            units=raw["units"],
            sign=raw["sign"],
            params=MappingProxyType(dict(raw["params"])),
            status=raw["status"],
            status_note=raw.get("status_note"),
            examples=tuple(Example(**e) for e in raw["examples"]),
            notes=tuple(raw["notes"]),
        )
    except (KeyError, TypeError) as err:
        raise RuleTableError(f"{where}: missing or unknown field ({err})") from err

    if version.from_basis not in FROM_BASES:
        raise RuleTableError(f"{where}: unknown from_basis {version.from_basis!r}")
    if version.status not in STATUSES:
        raise RuleTableError(f"{where}: unknown status {version.status!r}")
    if version.status == "verified" and not version.examples:
        raise RuleTableError(f"{where}: verified needs a published example")
    if version.status == "unverified" and not version.status_note:
        raise RuleTableError(f"{where}: unverified needs a status_note")
    for example in version.examples:
        if not version.covers(example.date) and not example.carried_over:
            raise RuleTableError(
                f"{where}: the example of {example.date} is outside the version's period, "
                "so it needs carried_over"
            )
    return version


def parse_table(raw: dict[str, Any]) -> dict[str, tuple[Rule, ...]]:
    """Check one market's table and return its versions by rule id, oldest first."""
    market = raw["market"]
    if market not in MARKETS:
        raise RuleTableError(f"unknown market {market!r}")
    table: dict[str, tuple[Rule, ...]] = {}
    for entry in raw["rules"]:
        rule_id = entry["id"]
        if not rule_id.startswith(f"{market}."):
            raise RuleTableError(f"{rule_id}: id must start with its market")
        if rule_id in table:
            raise RuleTableError(f"{rule_id}: listed twice")
        versions = tuple(
            _parse_version(rule_id, market, entry["name"], v) for v in entry["versions"]
        )
        if not versions:
            raise RuleTableError(f"{rule_id}: no versions")
        for older, newer in zip(versions, versions[1:], strict=False):
            if older.effective_to is None or (
                newer.effective_from != older.effective_to + timedelta(days=1)
            ):
                raise RuleTableError(
                    f"{rule_id}: gap or overlap between the versions from "
                    f"{older.effective_from} and {newer.effective_from}"
                )
        for v in versions:
            if v.effective_to is not None and v.effective_to < v.effective_from:
                raise RuleTableError(f"{rule_id}: version from {v.effective_from} ends before it")
        table[rule_id] = versions
    return table


@cache
def load_rules() -> Mapping[str, tuple[Rule, ...]]:
    """Every rule in every market file, by id, versions oldest first."""
    folder = resources.files("usgrid").joinpath("rules")
    rules: dict[str, tuple[Rule, ...]] = {}
    for market in MARKETS:
        text = folder.joinpath(f"{market}.yaml").read_text(encoding="utf-8")
        rules.update(parse_table(yaml.safe_load(text)))
    return MappingProxyType(rules)


def versions(rule_id: str) -> tuple[Rule, ...]:
    """Every version of a rule, oldest first."""
    rules = load_rules()
    if rule_id not in rules:
        raise KeyError(f"Unknown rule {rule_id!r}. Known: {', '.join(rules)}")
    return rules[rule_id]


def rule(rule_id: str, on: date) -> Rule:
    """The version of a rule in force on an operating day.

    `on` is the market's own operating day, so a datetime is refused: turning one into a day
    needs a time zone. Raises NoRuleInForce for a day no version covers.
    """
    if isinstance(on, datetime) or not isinstance(on, date):
        raise TypeError(f"on must be a datetime.date (the operating day), not {on!r}")
    known = versions(rule_id)
    for version in known:
        if version.covers(on):
            return version
    last = known[-1].effective_to
    raise NoRuleInForce(
        f"{rule_id} has no version for {on}. The table covers {known[0].effective_from} "
        f"to {last or 'now'}."
    )
