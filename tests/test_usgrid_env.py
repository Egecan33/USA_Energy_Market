"""API keys: the environment wins, .env fills gaps, and a missing key is named."""

import os

import pandas as pd
import pytest

from usgrid.client import MissingCredentials, USGrid
from usgrid.env import load_keys, read_env_file


@pytest.fixture
def folder(tmp_path, monkeypatch):
    """An empty working directory with no EIA key set. delenv also restores it afterwards."""
    monkeypatch.setenv("EIA_API_KEY", "placeholder")
    monkeypatch.delenv("EIA_API_KEY")
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_env_file_parsing(tmp_path):
    path = tmp_path / ".env"
    path.write_text("# EIA_API_KEY=old\n\nexport A = 'one two'\nB=\"x=y\"\nC=\nnot a line\n")
    assert read_env_file(path) == {"A": "one two", "B": "x=y", "C": ""}
    path.write_text("A=1\n", encoding="utf-16")  # what PowerShell 5.1 writes
    assert read_env_file(path) == {"A": "1"}
    path.write_text("A=1\n", encoding="utf-8-sig")
    assert read_env_file(path) == {"A": "1"}


def test_env_file_fills_only_what_is_asked_for(folder, monkeypatch):
    monkeypatch.delenv("USGRID_TEST_OTHER", raising=False)
    (folder / ".env").write_text("EIA_API_KEY=from-file\nUSGRID_TEST_OTHER=secret\n")
    assert load_keys(["EIA_API_KEY"]) == []
    assert os.environ["EIA_API_KEY"] == "from-file"
    assert "USGRID_TEST_OTHER" not in os.environ


def test_environment_wins_over_the_file(folder, monkeypatch):
    monkeypatch.setenv("EIA_API_KEY", "from-shell")
    (folder / ".env").write_text("EIA_API_KEY=from-file\n")
    assert load_keys(["EIA_API_KEY"]) == []
    assert os.environ["EIA_API_KEY"] == "from-shell"


@pytest.mark.parametrize("content", [None, "", "EIA_API_KEY=\n", "# EIA_API_KEY=x\n"])
def test_missing_key_is_named_before_the_backend_is_built(folder, content):
    """gridstatus' EIA() raises its own ValueError without a key, so the check comes first."""
    if content is not None:
        (folder / ".env").write_text(content)

    def factory(dataset):
        raise AssertionError("backend built without a key")

    with pytest.raises(MissingCredentials, match=r"EIA_API_KEY .*\.env"):
        USGrid(factory=factory).call("eia-henry-hub", "2026-10-01")


def test_key_from_the_file_reaches_the_backend(folder):
    (folder / ".env").write_text("EIA_API_KEY=from-file\n")
    seen = []

    class FakeEIA:
        def __init__(self):
            seen.append(os.environ["EIA_API_KEY"])  # as gridstatus does

        def get_henry_hub_natural_gas_spot_prices(self, date, end=None, verbose=False):
            return pd.DataFrame({"price": [3.0]})

    USGrid(factory=lambda d: FakeEIA()).call("eia-henry-hub", "2026-10-01")
    assert seen == ["from-file"]
