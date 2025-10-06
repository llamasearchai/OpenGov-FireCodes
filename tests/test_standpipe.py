from __future__ import annotations

import pytest
from open_gov_firecodes.standpipe import (
    StandpipeDemandInput,
    standpipe_pump_head,
    class_i_flow_gpm,
)


def test_class_i_flow_single_standpipe() -> None:
    """Test Class I flow for single standpipe."""
    assert class_i_flow_gpm(1) == 500.0


def test_class_i_flow_zero_standpipes() -> None:
    """Test Class I flow for zero or negative standpipes."""
    assert class_i_flow_gpm(0) == 500.0
    assert class_i_flow_gpm(-1) == 500.0


def test_class_i_flow_two_standpipes() -> None:
    """Test Class I flow for two standpipes."""
    # 500 + 250 * (2-1) = 750 gpm
    assert class_i_flow_gpm(2) == 750.0


def test_class_i_flow_three_standpipes() -> None:
    """Test Class I flow for three standpipes."""
    # 500 + 250 * (3-1) = 1000 gpm (capped at max)
    assert class_i_flow_gpm(3) == 1000.0


def test_class_i_flow_four_standpipes() -> None:
    """Test Class I flow for four standpipes (should cap at 1000)."""
    # 500 + 250 * (4-1) = 1250, but capped at 1000 gpm
    assert class_i_flow_gpm(4) == 1000.0


def test_class_i_flow_many_standpipes() -> None:
    """Test Class I flow for many standpipes (should cap at 1000)."""
    # Should always cap at 1000 gpm regardless of count
    assert class_i_flow_gpm(10) == 1000.0
    assert class_i_flow_gpm(100) == 1000.0


def test_standpipe_pump_head_single() -> None:
    """Test standpipe pump head calculation for single standpipe."""
    inp = StandpipeDemandInput(
        number_of_standpipes=1, elevation_gain_ft=100.0, friction_loss_psi=10.0, supply_psi=20.0
    )
    result = standpipe_pump_head(inp)

    # Flow should be 500 gpm for 1 standpipe
    assert result.flow_gpm == 500.0

    # Residual at outlet should be 100 psi
    assert result.residual_at_outlet_psi == 100.0

    # Elevation pressure: 100 ft * 0.433 psi/ft = 43.3 psi
    # Required at base: 100 + 43.3 + 10 = 153.3 psi
    # Pump discharge: 153.3 - 20 = 133.3 psi
    assert result.required_pump_discharge_psi == pytest.approx(133.3, abs=0.1)


def test_standpipe_pump_head_two_standpipes() -> None:
    """Test standpipe pump head calculation for two standpipes."""
    inp = StandpipeDemandInput(
        number_of_standpipes=2, elevation_gain_ft=150.0, friction_loss_psi=15.0, supply_psi=30.0
    )
    result = standpipe_pump_head(inp)

    # Flow should be 750 gpm for 2 standpipes
    assert result.flow_gpm == 750.0

    assert result.residual_at_outlet_psi == 100.0

    # Elevation pressure: 150 * 0.433 = 64.95 psi
    # Required at base: 100 + 64.95 + 15 = 179.95 psi
    # Pump discharge: 179.95 - 30 = 149.95 psi
    assert result.required_pump_discharge_psi == pytest.approx(149.95, abs=0.1)


def test_standpipe_pump_head_three_standpipes() -> None:
    """Test standpipe pump head calculation for three standpipes (max flow)."""
    inp = StandpipeDemandInput(
        number_of_standpipes=3, elevation_gain_ft=200.0, friction_loss_psi=25.0, supply_psi=40.0
    )
    result = standpipe_pump_head(inp)

    # Flow should be 1000 gpm for 3 standpipes (max)
    assert result.flow_gpm == 1000.0

    assert result.residual_at_outlet_psi == 100.0

    # Elevation pressure: 200 * 0.433 = 86.6 psi
    # Required at base: 100 + 86.6 + 25 = 211.6 psi
    # Pump discharge: 211.6 - 40 = 171.6 psi
    assert result.required_pump_discharge_psi == pytest.approx(171.6, abs=0.1)


def test_standpipe_pump_head_no_supply() -> None:
    """Test standpipe pump head with zero supply pressure."""
    inp = StandpipeDemandInput(
        number_of_standpipes=2, elevation_gain_ft=100.0, friction_loss_psi=10.0, supply_psi=0.0
    )
    result = standpipe_pump_head(inp)

    assert result.flow_gpm == 750.0

    # Elevation pressure: 100 * 0.433 = 43.3 psi
    # Required at base: 100 + 43.3 + 10 = 153.3 psi
    # Pump discharge: 153.3 - 0 = 153.3 psi
    assert result.required_pump_discharge_psi == pytest.approx(153.3, abs=0.1)


def test_standpipe_pump_head_no_friction_loss() -> None:
    """Test standpipe pump head with zero friction loss."""
    inp = StandpipeDemandInput(
        number_of_standpipes=1, elevation_gain_ft=50.0, friction_loss_psi=0.0, supply_psi=10.0
    )
    result = standpipe_pump_head(inp)

    assert result.flow_gpm == 500.0

    # Elevation pressure: 50 * 0.433 = 21.65 psi
    # Required at base: 100 + 21.65 + 0 = 121.65 psi
    # Pump discharge: 121.65 - 10 = 111.65 psi
    assert result.required_pump_discharge_psi == pytest.approx(111.65, abs=0.1)


def test_standpipe_pump_head_no_elevation() -> None:
    """Test standpipe pump head with zero elevation gain."""
    inp = StandpipeDemandInput(
        number_of_standpipes=2, elevation_gain_ft=0.0, friction_loss_psi=5.0, supply_psi=0.0
    )
    result = standpipe_pump_head(inp)

    assert result.flow_gpm == 750.0

    # Required at base: 100 + 0 + 5 = 105 psi
    # Pump discharge: 105 - 0 = 105 psi
    assert result.required_pump_discharge_psi == 105.0


def test_standpipe_pump_head_high_supply() -> None:
    """Test standpipe pump head with high supply pressure."""
    inp = StandpipeDemandInput(
        number_of_standpipes=1, elevation_gain_ft=50.0, friction_loss_psi=5.0, supply_psi=150.0
    )
    result = standpipe_pump_head(inp)

    assert result.flow_gpm == 500.0

    # Elevation pressure: 50 * 0.433 = 21.65 psi
    # Required at base: 100 + 21.65 + 5 = 126.65 psi
    # Pump discharge: max(0, 126.65 - 150) = 0 psi (supply exceeds requirement)
    assert result.required_pump_discharge_psi == 0.0


def test_standpipe_pump_head_supply_exactly_meets_demand() -> None:
    """Test standpipe pump head when supply exactly meets demand."""
    inp = StandpipeDemandInput(
        number_of_standpipes=1, elevation_gain_ft=0.0, friction_loss_psi=0.0, supply_psi=100.0
    )
    result = standpipe_pump_head(inp)

    assert result.flow_gpm == 500.0

    # Required at base: 100 + 0 + 0 = 100 psi
    # Pump discharge: 100 - 100 = 0 psi (no pump needed)
    assert result.required_pump_discharge_psi == 0.0
