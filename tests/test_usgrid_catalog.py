"""The catalog keeps its own contract and points at things that exist."""

import inspect
from pathlib import Path

import pytest

from usgrid import catalog
from usgrid.learn import PATH

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "dashboard" / "content" / "lessons" / "tr"
LABS = ROOT / "dashboard" / "labs"


def test_catalog_loads_and_covers_every_market_operator():
    data = catalog.load_catalog()
    assert len(data) >= 40
    assert {d.operator for d in data.values()} == set(catalog.OPERATORS)
    for op in ("pjm", "miso", "ercot", "spp", "caiso", "nyiso", "isone"):
        cats = {d.category for d in catalog.list_datasets(operator=op)}
        assert "price-rt" in cats, op


def test_every_learn_reference_is_a_real_lesson():
    for d in catalog.load_catalog().values():
        for lesson in d.learn:
            assert (LESSONS / f"{lesson}.md").exists(), (d.key, lesson)


def test_learning_path_points_at_real_lessons_labs_and_keys():
    assert [s.n for s in PATH] == list(range(1, len(PATH) + 1))
    keys = set(catalog.load_catalog())
    for s in PATH:
        for ref in s.read:
            if "/" in ref:
                assert (ROOT / ref).exists(), ref
            else:
                assert (LESSONS / f"{ref}.md").exists(), ref
        for lab in s.labs:
            assert (LABS / f"{lab}.js").exists(), lab
        for cmd in s.run:
            parts = cmd.split()
            if parts[1] in ("call", "describe"):
                assert parts[2] in keys, cmd


def test_search_and_eptr2_lookup():
    hits = {d.key for d in catalog.search("day-ahead lmp isone")}
    assert "isone-da-lmp" in hits
    mcp = {d.operator for d in catalog.by_eptr2("mcp")}
    assert {"pjm", "miso", "spp", "caiso", "nyiso", "isone"} <= mcp


def test_unknown_key_suggests_neighbours():
    with pytest.raises(KeyError, match="isone-da-lmp"):
        catalog.get("isone-da")


def test_bad_entry_is_rejected():
    with pytest.raises(catalog.CatalogError, match="operator"):
        catalog._parse("x-y", {
            "operator": "x", "category": "load", "title": "t", "access": "open",
            "backend": {"library": "l", "cls": "c", "method": "m"},
            "resolution": "hourly", "published": "p", "source_feed": "f",
        })


def _check_backend(owner, dataset):
    assert hasattr(owner, dataset.backend.method), dataset.key
    names = inspect.signature(getattr(owner, dataset.backend.method)).parameters
    for name in (*dataset.params, *dataset.backend.kwargs):
        assert name in names, (dataset.key, name)
    assert not set(dataset.params) & set(dataset.backend.kwargs), dataset.key


def test_every_backend_is_a_known_library():
    libraries = {d.backend.library for d in catalog.load_catalog().values()}
    assert libraries == {"gridstatus", catalog.PUDL_LIBRARY}


def test_backend_methods_exist_in_installed_gridstatus():
    """Catches catalog drift when gridstatus renames a method. Needs the usgrid extra."""
    gridstatus = pytest.importorskip("gridstatus")

    for d in catalog.load_catalog().values():
        if d.backend.library == "gridstatus":
            _check_backend(getattr(gridstatus, d.backend.cls), d)


def test_pudl_entries_match_the_backend_and_say_what_they_are():
    """Runs without pyarrow: the module imports it only when a client is built."""
    from usgrid import pudl

    entries = [d for d in catalog.load_catalog().values()
               if d.backend.library == catalog.PUDL_LIBRARY]
    assert {"pjm-load-930", "pjm-eqr-da-prices"} <= {d.key for d in entries}
    for d in entries:
        _check_backend(getattr(pudl, d.backend.cls), d)
        assert d.access == "open" and not d.env, d.key
        assert d.learn and d.pitfalls and d.keys and "PUDL" in d.source_feed, d.key
