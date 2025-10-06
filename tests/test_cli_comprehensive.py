from __future__ import annotations

from typer.testing import CliRunner
from pathlib import Path
from open_gov_firecodes.cli import app

runner = CliRunner()


def test_cli_list_states() -> None:
    """Test list-states command."""
    result = runner.invoke(app, ["list-states"])
    assert result.exit_code == 0
    assert "CA:" in result.stdout
    assert "IN:" in result.stdout
    assert "OH:" in result.stdout
    assert "California" in result.stdout


def test_cli_occupancy_load() -> None:
    """Test occupancy-load command."""
    result = runner.invoke(app, ["occupancy-load", "--area", "2000", "--lf", "100"])
    assert result.exit_code == 0
    assert "20 persons" in result.stdout or "20" in result.stdout


def test_cli_egress_check() -> None:
    """Test egress-check command."""
    result = runner.invoke(app, ["egress-check", "--occ", "200", "--sprinklered"])
    assert result.exit_code == 0
    assert "Min exits" in result.stdout or "min exits" in result.stdout.lower()


def test_cli_egress_check_with_widths() -> None:
    """Test egress-check command with provided widths."""
    result = runner.invoke(
        app, ["egress-check", "--occ", "200", "--sprinklered", "--stairs", "50", "--other", "40"]
    )
    assert result.exit_code == 0
    assert "OK" in result.stdout or "ok" in result.stdout.lower()


def test_cli_travel_distance() -> None:
    """Test travel-distance command."""
    result = runner.invoke(
        app, ["travel-distance", "--group", "B", "--sprinklered", "--measured", "275"]
    )
    assert result.exit_code == 0
    assert "COMPLIANT" in result.stdout or "compliant" in result.stdout.lower()


def test_cli_hw_friction() -> None:
    """Test hw-friction command."""
    result = runner.invoke(
        app, ["hw-friction", "--Q", "500", "--C", "120", "--d", "4", "--L", "200"]
    )
    assert result.exit_code == 0
    assert "Head loss" in result.stdout or "head" in result.stdout.lower()


def test_cli_sprinkler_demand() -> None:
    """Test sprinkler-demand command."""
    result = runner.invoke(
        app, ["sprinkler-demand", "--density", "0.15", "--area", "3000", "--hose", "250"]
    )
    assert result.exit_code == 0
    assert "gpm" in result.stdout.lower()


def test_cli_standpipe_head() -> None:
    """Test standpipe-head command."""
    result = runner.invoke(
        app, ["standpipe-head", "--n", "3", "--elev", "150", "--fric", "20", "--supply", "50"]
    )
    assert result.exit_code == 0
    assert "Flow demand" in result.stdout or "flow" in result.stdout.lower()


def test_cli_maq_check() -> None:
    """Test maq-check command."""
    result = runner.invoke(app, ["maq-check", "--items", "Class IB:120:120:2:1,Corrosive:600:500"])
    assert result.exit_code == 0
    assert "Class IB" in result.stdout
    assert "Corrosive" in result.stdout


def test_cli_maq_check_invalid_format() -> None:
    """Test maq-check with invalid format."""
    result = runner.invoke(app, ["maq-check", "--items", "InvalidFormat"])
    # Should fail with bad parameter
    assert result.exit_code != 0


def test_cli_report_template(tmp_path: Path) -> None:
    """Test report-template command."""
    output_file = tmp_path / "test_template.csv"
    result = runner.invoke(app, ["report-template", "--out", str(output_file)])
    assert result.exit_code == 0
    assert output_file.exists()


def test_cli_fire_alarm_coverage_smoke() -> None:
    """Test fire-alarm-coverage command for smoke detectors."""
    result = runner.invoke(
        app,
        ["fire-alarm-coverage", "--area", "5000", "--height", "12", "--type", "smoke", "--smooth"],
    )
    assert result.exit_code == 0
    assert "spacing" in result.stdout.lower() or "device" in result.stdout.lower()


def test_cli_fire_alarm_coverage_heat() -> None:
    """Test fire-alarm-coverage command for heat detectors."""
    result = runner.invoke(
        app, ["fire-alarm-coverage", "--area", "10000", "--height", "15", "--type", "heat"]
    )
    assert result.exit_code == 0
    assert "Min devices" in result.stdout or "device" in result.stdout.lower()


def test_cli_fire_alarm_coverage_beamed_ceiling() -> None:
    """Test fire-alarm-coverage with beamed ceiling."""
    result = runner.invoke(
        app,
        ["fire-alarm-coverage", "--area", "5000", "--height", "10", "--type", "smoke", "--beamed"],
    )
    assert result.exit_code == 0


def test_cli_battery_backup() -> None:
    """Test battery-backup command."""
    result = runner.invoke(
        app, ["battery-backup", "--standby", "500", "--alarm", "2000", "--hours", "24"]
    )
    assert result.exit_code == 0
    assert "Ah" in result.stdout or "amp" in result.stdout.lower()


def test_cli_fire_rating() -> None:
    """Test fire-rating command."""
    result = runner.invoke(
        app, ["fire-rating", "--type", "I-A", "--occ", "B", "--stories", "5", "--sprinklered"]
    )
    assert result.exit_code == 0
    assert "Exterior walls" in result.stdout or "walls" in result.stdout.lower()


def test_cli_fire_rating_unsprinklered() -> None:
    """Test fire-rating command unsprinklered."""
    result = runner.invoke(
        app, ["fire-rating", "--type", "V-B", "--occ", "R", "--stories", "2", "--unsprinklered"]
    )
    assert result.exit_code == 0


def test_cli_fire_pump() -> None:
    """Test fire-pump command."""
    result = runner.invoke(
        app,
        [
            "fire-pump",
            "--flow",
            "1000",
            "--pressure",
            "100",
            "--suction",
            "10",
            "--type",
            "horizontal_split_case",
            "--elev",
            "0",
        ],
    )
    assert result.exit_code == 0
    assert "BHP" in result.stdout or "horsepower" in result.stdout.lower()


def test_cli_fire_pump_minimal() -> None:
    """Test fire-pump command with minimal parameters."""
    result = runner.invoke(app, ["fire-pump", "--flow", "500", "--pressure", "80"])
    assert result.exit_code == 0


def test_cli_water_supply_adequate() -> None:
    """Test water-supply command with adequate supply."""
    result = runner.invoke(
        app,
        [
            "water-supply",
            "--static",
            "80",
            "--residual",
            "60",
            "--res-flow",
            "1500",
            "--demand-flow",
            "1000",
            "--demand-psi",
            "50",
        ],
    )
    assert result.exit_code == 0
    assert "ADEQUATE" in result.stdout or "adequate" in result.stdout.lower()


def test_cli_water_supply_inadequate() -> None:
    """Test water-supply command with inadequate supply."""
    result = runner.invoke(
        app,
        [
            "water-supply",
            "--static",
            "50",
            "--residual",
            "30",
            "--res-flow",
            "500",
            "--demand-flow",
            "1000",
            "--demand-psi",
            "80",
        ],
    )
    assert result.exit_code == 0
    # Should show inadequate status


def test_cli_storage_tank() -> None:
    """Test storage-tank command."""
    result = runner.invoke(
        app,
        [
            "storage-tank",
            "--sprinkler-flow",
            "500",
            "--sprinkler-min",
            "60",
            "--standpipe-flow",
            "500",
            "--standpipe-min",
            "30",
        ],
    )
    assert result.exit_code == 0
    assert "gal" in result.stdout.lower() or "storage" in result.stdout.lower()


def test_cli_storage_tank_sprinkler_only() -> None:
    """Test storage-tank with sprinkler only."""
    result = runner.invoke(
        app, ["storage-tank", "--sprinkler-flow", "750", "--sprinkler-min", "90"]
    )
    assert result.exit_code == 0


def test_cli_stairwell_pressurization() -> None:
    """Test stairwell-pressurization command."""
    result = runner.invoke(
        app, ["stairwell-pressurization", "--volume", "15000", "--doors", "6", "--pressure", "0.10"]
    )
    assert result.exit_code == 0
    assert "CFM" in result.stdout or "cfm" in result.stdout.lower()


def test_cli_stairwell_pressurization_minimal() -> None:
    """Test stairwell-pressurization with default pressure."""
    result = runner.invoke(app, ["stairwell-pressurization", "--volume", "10000", "--doors", "4"])
    assert result.exit_code == 0


def test_cli_atrium_smoke_control() -> None:
    """Test atrium-smoke-control command."""
    result = runner.invoke(
        app, ["atrium-smoke-control", "--area", "5000", "--height", "60", "--fire-kw", "5000"]
    )
    assert result.exit_code == 0
    assert "Exhaust" in result.stdout or "exhaust" in result.stdout.lower()


def test_cli_atrium_smoke_control_default_fire() -> None:
    """Test atrium-smoke-control with default fire size."""
    result = runner.invoke(app, ["atrium-smoke-control", "--area", "3000", "--height", "40"])
    assert result.exit_code == 0


def test_cli_help() -> None:
    """Test main help command."""
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "OpenGov-FireCodes" in result.stdout


def test_cli_command_help() -> None:
    """Test individual command help."""
    result = runner.invoke(app, ["occupancy-load", "--help"])
    assert result.exit_code == 0
    assert "area" in result.stdout.lower() or "floor" in result.stdout.lower()


def test_cli_invalid_command() -> None:
    """Test invalid command."""
    result = runner.invoke(app, ["nonexistent-command"])
    assert result.exit_code != 0


def test_cli_missing_required_param() -> None:
    """Test command with missing required parameter."""
    result = runner.invoke(app, ["occupancy-load", "--area", "2000"])
    # Missing --lf parameter
    assert result.exit_code != 0
