from __future__ import annotations

from open_gov_firecodes.smoke_control import (
    StairwellPressuralizationInput, calculate_stairwell_pressurization,
    AtriumSmokeControlInput, calculate_atrium_smoke_exhaust
)

def test_stairwell_pressurization() -> None:
    """Test stairwell pressurization calculation."""
    inp = StairwellPressuralizationInput(
        stairwell_volume_ft3=10000.0,
        number_of_doors=5,
        door_area_ft2=21.0,
        target_pressure_diff_inwc=0.10
    )
    res = calculate_stairwell_pressurization(inp)
    
    # Should have positive CFM requirement
    assert res.required_cfm > 0
    
    # Fan pressure should be slightly higher than target (with losses)
    assert res.fan_pressure_inwc > inp.target_pressure_diff_inwc
    
    # Door opening force should be reasonable
    assert res.door_opening_force_lbf > 0
    assert res.door_opening_force_lbf < 30.0  # Should be openable

def test_atrium_smoke_control() -> None:
    """Test atrium smoke exhaust calculation."""
    inp = AtriumSmokeControlInput(
        atrium_area_ft2=5000.0,
        atrium_height_ft=60.0,
        plume_fire_size_kw=5000.0
    )
    res = calculate_atrium_smoke_exhaust(inp)
    
    # Clear height should be 2/3 of total
    assert abs(res.clear_height_ft - 40.0) < 1.0
    
    # Smoke layer depth should be 1/3
    assert abs(res.smoke_layer_depth_ft - 20.0) < 1.0
    
    # Exhaust should be at least minimum (20,000 CFM)
    assert res.exhaust_cfm >= 20000.0
