from typer.testing import CliRunner

from usgrid.cli import app

runner = CliRunner()


def test_discovery_commands():
    assert "isone-da-lmp" in runner.invoke(app, ["list", "--operator", "isone"]).output
    assert "pjm-da-lmp" in runner.invoke(app, ["search", "--eptr2", "mcp"]).output
    out = runner.invoke(app, ["describe", "miso-da-lmp"]).output
    assert "ex-post" in out


def test_tour_and_calculators():
    assert "One price, three parts" in runner.invoke(app, ["tour"]).output
    assert "usgrid call isone-da-lmp" in runner.invoke(app, ["tour", "2"]).output
    out = runner.invoke(app, ["settle", "--q-da", "100", "--p-da", "50",
                              "--q-rt", "125", "--p-rt", "48"]).output
    assert "$6,200.00" in out
    out = runner.invoke(app, ["capacity", "--price", "325", "--fpr", "0.9401",
                              "--load-factor", "0.6"]).output
    assert "$21.22/MWh" in out
