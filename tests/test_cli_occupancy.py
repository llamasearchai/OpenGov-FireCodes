from __future__ import annotations

from typer.testing import CliRunner

from open_gov_firecodes.cli import app

runner = CliRunner()


def test_cli_occupancy_load() -> None:
    result = runner.invoke(app, ["occupancy-load", "--area", "2000", "--lf", "100"])
    assert result.exit_code == 0
    assert "Occupant load" in result.stdout
