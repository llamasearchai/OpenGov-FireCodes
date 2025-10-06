from __future__ import annotations

import pytest
from open_gov_firecodes.occupancy import OccupantLoadInput, occupant_load
from open_gov_firecodes.sprinkler import AreaDensityInput, area_density_demand
from open_gov_firecodes.hydraulics import HazenWilliamsInput, hazen_williams
from open_gov_firecodes.fire_alarm import (
    smoke_detector_spacing,
    heat_detector_spacing,
    notification_appliance_spacing,
)
from open_gov_firecodes.water_supply import analyze_water_supply


def test_occupant_load_zero_area() -> None:
    """Test occupant load validation with zero area."""
    inp = OccupantLoadInput(area_ft2=0.0, load_factor_ft2_per_person=100.0)
    with pytest.raises(ValueError, match="area and load factor must be > 0"):
        occupant_load(inp)


def test_occupant_load_negative_area() -> None:
    """Test occupant load validation with negative area."""
    inp = OccupantLoadInput(area_ft2=-1000.0, load_factor_ft2_per_person=100.0)
    with pytest.raises(ValueError, match="area and load factor must be > 0"):
        occupant_load(inp)


def test_occupant_load_zero_load_factor() -> None:
    """Test occupant load validation with zero load factor."""
    inp = OccupantLoadInput(area_ft2=1000.0, load_factor_ft2_per_person=0.0)
    with pytest.raises(ValueError, match="area and load factor must be > 0"):
        occupant_load(inp)


def test_occupant_load_negative_load_factor() -> None:
    """Test occupant load validation with negative load factor."""
    inp = OccupantLoadInput(area_ft2=1000.0, load_factor_ft2_per_person=-100.0)
    with pytest.raises(ValueError, match="area and load factor must be > 0"):
        occupant_load(inp)


def test_sprinkler_demand_zero_density() -> None:
    """Test sprinkler demand validation with zero density."""
    inp = AreaDensityInput(density_gpm_per_ft2=0.0, area_ft2=1500.0, hose_allowance_gpm=250.0)
    with pytest.raises(ValueError, match="Invalid inputs"):
        area_density_demand(inp)


def test_sprinkler_demand_negative_density() -> None:
    """Test sprinkler demand validation with negative density."""
    inp = AreaDensityInput(density_gpm_per_ft2=-0.10, area_ft2=1500.0, hose_allowance_gpm=250.0)
    with pytest.raises(ValueError, match="Invalid inputs"):
        area_density_demand(inp)


def test_sprinkler_demand_zero_area() -> None:
    """Test sprinkler demand validation with zero area."""
    inp = AreaDensityInput(density_gpm_per_ft2=0.10, area_ft2=0.0, hose_allowance_gpm=250.0)
    with pytest.raises(ValueError, match="Invalid inputs"):
        area_density_demand(inp)


def test_sprinkler_demand_negative_hose() -> None:
    """Test sprinkler demand validation with negative hose allowance."""
    inp = AreaDensityInput(density_gpm_per_ft2=0.10, area_ft2=1500.0, hose_allowance_gpm=-250.0)
    with pytest.raises(ValueError, match="Invalid inputs"):
        area_density_demand(inp)


def test_hazen_williams_negative_flow() -> None:
    """Test Hazen-Williams validation with negative flow."""
    inp = HazenWilliamsInput(Q_gpm=-500.0, C=120.0, d_in=4.0, L_ft=200.0)
    with pytest.raises(ValueError, match="Invalid input values"):
        hazen_williams(inp)


def test_hazen_williams_zero_c_factor() -> None:
    """Test Hazen-Williams validation with zero C factor."""
    inp = HazenWilliamsInput(Q_gpm=500.0, C=0.0, d_in=4.0, L_ft=200.0)
    with pytest.raises(ValueError, match="Invalid input values"):
        hazen_williams(inp)


def test_hazen_williams_negative_c_factor() -> None:
    """Test Hazen-Williams validation with negative C factor."""
    inp = HazenWilliamsInput(Q_gpm=500.0, C=-120.0, d_in=4.0, L_ft=200.0)
    with pytest.raises(ValueError, match="Invalid input values"):
        hazen_williams(inp)


def test_hazen_williams_zero_diameter() -> None:
    """Test Hazen-Williams validation with zero diameter."""
    inp = HazenWilliamsInput(Q_gpm=500.0, C=120.0, d_in=0.0, L_ft=200.0)
    with pytest.raises(ValueError, match="Invalid input values"):
        hazen_williams(inp)


def test_hazen_williams_negative_length() -> None:
    """Test Hazen-Williams validation with negative length."""
    inp = HazenWilliamsInput(Q_gpm=500.0, C=120.0, d_in=4.0, L_ft=-200.0)
    with pytest.raises(ValueError, match="Invalid input values"):
        hazen_williams(inp)


def test_smoke_detector_very_high_ceiling_smooth() -> None:
    """Test smoke detector spacing with very high ceiling (>30 ft) smooth."""
    spacing = smoke_detector_spacing(ceiling_height_ft=35.0, smooth_ceiling=True)
    assert spacing == 20.0


def test_smoke_detector_very_high_ceiling_beamed() -> None:
    """Test smoke detector spacing with very high ceiling (>30 ft) beamed."""
    spacing = smoke_detector_spacing(ceiling_height_ft=40.0, smooth_ceiling=False)
    assert spacing == 15.0


def test_heat_detector_very_high_ceiling() -> None:
    """Test heat detector spacing with very high ceiling (>30 ft)."""
    spacing = heat_detector_spacing(ceiling_height_ft=35.0)
    assert spacing == 25.0


def test_notification_appliance_horn_only() -> None:
    """Test notification appliance spacing for horn only."""
    spacing = notification_appliance_spacing("horn_strobe")  # type: ignore
    assert spacing == 100.0


def test_notification_appliance_other_type() -> None:
    """Test notification appliance spacing for other types (not strobe/horn_strobe)."""
    spacing = notification_appliance_spacing("smoke")  # type: ignore
    assert spacing == 200.0


def test_water_supply_zero_residual_flow() -> None:
    """Test water supply with zero residual flow."""
    result = analyze_water_supply(
        static_psi=100.0,
        residual_psi=80.0,
        residual_flow_gpm=0.0,
        demand_flow_gpm=1000.0,
        demand_pressure_psi=50.0,
    )
    # Should use static pressure directly
    assert result.operating_point_psi == 100.0
    assert result.adequate is True


def test_water_supply_negative_residual_flow() -> None:
    """Test water supply with negative residual flow (edge case)."""
    result = analyze_water_supply(
        static_psi=100.0,
        residual_psi=80.0,
        residual_flow_gpm=-100.0,
        demand_flow_gpm=1000.0,
        demand_pressure_psi=50.0,
    )
    # Should use static pressure directly for invalid flow
    assert result.operating_point_psi == 100.0
