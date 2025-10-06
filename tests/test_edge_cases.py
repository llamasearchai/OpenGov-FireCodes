from __future__ import annotations

from open_gov_firecodes.occupancy import OccupantLoadInput, occupant_load
from open_gov_firecodes.sprinkler import AreaDensityInput, area_density_demand
from open_gov_firecodes.hydraulics import HazenWilliamsInput, hazen_williams
from open_gov_firecodes.water_supply import (
    analyze_water_supply,
    StorageTankInput,
    size_storage_tank,
)
from open_gov_firecodes.fire_alarm import (
    AreaCoverageInput,
    calculate_device_coverage,
    BatteryBackupInput,
    calculate_battery_backup,
)


def test_occupant_load_large_area() -> None:
    """Test occupant load with large area."""
    inp = OccupantLoadInput(area_ft2=100000.0, load_factor_ft2_per_person=100.0)
    result = occupant_load(inp)
    assert result == 1000


def test_occupant_load_small_load_factor() -> None:
    """Test occupant load with small load factor (dense occupancy)."""
    inp = OccupantLoadInput(area_ft2=1000.0, load_factor_ft2_per_person=5.0)
    result = occupant_load(inp)
    assert result == 200


def test_occupant_load_fractional_result() -> None:
    """Test occupant load with fractional result (should round up)."""
    inp = OccupantLoadInput(area_ft2=1001.0, load_factor_ft2_per_person=100.0)
    result = occupant_load(inp)
    assert result == 11  # ceil(10.01)


def test_sprinkler_demand_zero_hose() -> None:
    """Test sprinkler demand with zero hose allowance."""
    inp = AreaDensityInput(density_gpm_per_ft2=0.10, area_ft2=1500.0, hose_allowance_gpm=0.0)
    result = area_density_demand(inp)
    assert result.demand_flow_gpm == 150.0


def test_sprinkler_demand_high_density() -> None:
    """Test sprinkler demand with high density."""
    inp = AreaDensityInput(density_gpm_per_ft2=0.40, area_ft2=2500.0, hose_allowance_gpm=500.0)
    result = area_density_demand(inp)
    assert result.demand_flow_gpm == 1500.0  # 1000 + 500


def test_sprinkler_demand_small_area() -> None:
    """Test sprinkler demand with small area."""
    inp = AreaDensityInput(density_gpm_per_ft2=0.10, area_ft2=500.0, hose_allowance_gpm=250.0)
    result = area_density_demand(inp)
    assert result.demand_flow_gpm == 300.0  # 50 + 250


def test_hazen_williams_high_c_factor() -> None:
    """Test Hazen-Williams with high C factor (smooth pipe)."""
    inp = HazenWilliamsInput(Q_gpm=1000.0, C=150.0, d_in=6.0, L_ft=100.0)
    result = hazen_williams(inp)
    # Higher C means lower friction loss
    assert result.head_loss_ft > 0
    assert result.pressure_loss_psi > 0


def test_hazen_williams_low_c_factor() -> None:
    """Test Hazen-Williams with low C factor (rough pipe)."""
    inp = HazenWilliamsInput(Q_gpm=500.0, C=80.0, d_in=4.0, L_ft=200.0)
    result = hazen_williams(inp)
    # Lower C means higher friction loss
    assert result.head_loss_ft > 0
    assert result.pressure_loss_psi > 0


def test_hazen_williams_large_diameter() -> None:
    """Test Hazen-Williams with large diameter pipe."""
    inp = HazenWilliamsInput(Q_gpm=2000.0, C=120.0, d_in=12.0, L_ft=500.0)
    result = hazen_williams(inp)
    # Large diameter means lower friction loss per foot
    assert result.head_loss_ft > 0
    assert result.pressure_loss_psi > 0


def test_hazen_williams_short_length() -> None:
    """Test Hazen-Williams with short pipe length."""
    inp = HazenWilliamsInput(Q_gpm=500.0, C=120.0, d_in=4.0, L_ft=10.0)
    result = hazen_williams(inp)
    assert result.head_loss_ft > 0
    assert result.pressure_loss_psi > 0


def test_water_supply_high_margin() -> None:
    """Test water supply with high margin."""
    result = analyze_water_supply(
        static_psi=100.0,
        residual_psi=80.0,
        residual_flow_gpm=2000.0,
        demand_flow_gpm=500.0,
        demand_pressure_psi=40.0,
    )
    assert result.adequate is True
    assert result.available_margin_psi > 0


def test_water_supply_barely_adequate() -> None:
    """Test water supply that is barely adequate."""
    result = analyze_water_supply(
        static_psi=70.0,
        residual_psi=60.0,
        residual_flow_gpm=1200.0,
        demand_flow_gpm=1000.0,
        demand_pressure_psi=50.0,
    )
    # Should be adequate or close
    assert result.operating_point_gpm == 1000.0


def test_water_supply_equal_pressures() -> None:
    """Test water supply with equal static and residual pressures."""
    result = analyze_water_supply(
        static_psi=80.0,
        residual_psi=80.0,
        residual_flow_gpm=1500.0,
        demand_flow_gpm=1000.0,
        demand_pressure_psi=60.0,
    )
    # K should be 0 in this case
    assert result.operating_point_gpm == 1000.0


def test_storage_tank_sprinkler_only() -> None:
    """Test storage tank sizing with sprinkler only."""
    inp = StorageTankInput(
        sprinkler_demand_gpm=750.0,
        sprinkler_duration_min=60.0,
        standpipe_demand_gpm=0.0,
        standpipe_duration_min=0.0,
    )
    result = size_storage_tank(inp)

    assert result.sprinkler_storage_gallons == 45000.0
    assert result.standpipe_storage_gallons == 0.0
    assert result.total_storage_gallons == 45000.0
    # Rounds up to standard tank size (45000 * 1.1 = 49500, rounds to 50000)
    assert result.recommended_tank_size_gallons == 50000.0


def test_storage_tank_standpipe_only() -> None:
    """Test storage tank sizing with standpipe only."""
    inp = StorageTankInput(
        sprinkler_demand_gpm=0.0,
        sprinkler_duration_min=0.0,
        standpipe_demand_gpm=1000.0,
        standpipe_duration_min=30.0,
    )
    result = size_storage_tank(inp)

    assert result.sprinkler_storage_gallons == 0.0
    assert result.standpipe_storage_gallons == 30000.0
    assert result.total_storage_gallons == 30000.0
    # Rounds up to standard tank size (30000 * 1.1 = 33000, rounds to 40000)
    assert result.recommended_tank_size_gallons == 40000.0


def test_storage_tank_large_combined() -> None:
    """Test storage tank with large combined demand."""
    inp = StorageTankInput(
        sprinkler_demand_gpm=1000.0,
        sprinkler_duration_min=90.0,
        standpipe_demand_gpm=1000.0,
        standpipe_duration_min=60.0,
    )
    result = size_storage_tank(inp)

    assert result.sprinkler_storage_gallons == 90000.0
    assert result.standpipe_storage_gallons == 60000.0
    assert result.total_storage_gallons == 150000.0


def test_storage_tank_short_duration() -> None:
    """Test storage tank with short duration."""
    inp = StorageTankInput(
        sprinkler_demand_gpm=500.0,
        sprinkler_duration_min=10.0,
        standpipe_demand_gpm=500.0,
        standpipe_duration_min=5.0,
    )
    result = size_storage_tank(inp)

    assert result.sprinkler_storage_gallons == 5000.0
    assert result.standpipe_storage_gallons == 2500.0
    assert result.total_storage_gallons == 7500.0


def test_fire_alarm_coverage_strobe() -> None:
    """Test fire alarm coverage for strobe only."""
    inp = AreaCoverageInput(
        area_ft2=8000.0, ceiling_height_ft=12.0, device_type="strobe", smooth_ceiling=True
    )
    result = calculate_device_coverage(inp)

    assert result.max_spacing_ft > 0
    assert result.min_devices >= 1
    assert result.coverage_area_per_device_ft2 > 0


def test_fire_alarm_coverage_horn_strobe() -> None:
    """Test fire alarm coverage for combined horn/strobe."""
    inp = AreaCoverageInput(
        area_ft2=10000.0, ceiling_height_ft=15.0, device_type="horn_strobe", smooth_ceiling=True
    )
    result = calculate_device_coverage(inp)

    assert result.max_spacing_ft == 100.0  # Per NFPA 72
    assert result.min_devices >= 1


def test_fire_alarm_coverage_beamed_ceiling() -> None:
    """Test fire alarm coverage with beamed ceiling (reduces spacing)."""
    inp = AreaCoverageInput(
        area_ft2=5000.0, ceiling_height_ft=10.0, device_type="smoke", smooth_ceiling=False
    )
    result = calculate_device_coverage(inp)

    # Beamed ceiling should reduce spacing
    assert result.max_spacing_ft > 0
    assert result.min_devices >= 1


def test_fire_alarm_coverage_high_ceiling_smoke() -> None:
    """Test smoke detector coverage with high ceiling."""
    inp = AreaCoverageInput(
        area_ft2=15000.0, ceiling_height_ft=25.0, device_type="smoke", smooth_ceiling=True
    )
    result = calculate_device_coverage(inp)

    # High ceiling affects spacing
    assert result.max_spacing_ft > 0
    assert result.min_devices > 1


def test_fire_alarm_coverage_low_ceiling_heat() -> None:
    """Test heat detector coverage with low ceiling."""
    inp = AreaCoverageInput(
        area_ft2=8000.0, ceiling_height_ft=8.0, device_type="heat", smooth_ceiling=True
    )
    result = calculate_device_coverage(inp)

    assert result.max_spacing_ft == 50.0  # Per NFPA 72
    assert result.min_devices >= 1


def test_battery_backup_long_standby() -> None:
    """Test battery backup with long standby time."""
    inp = BatteryBackupInput(
        total_standby_current_ma=300.0, total_alarm_current_ma=1500.0, standby_hours=60.0
    )
    result = calculate_battery_backup(inp)

    # Long standby requires larger battery
    assert result.required_amp_hours > 10.0
    assert result.recommended_amp_hours == result.required_amp_hours * 1.2


def test_battery_backup_high_alarm_current() -> None:
    """Test battery backup with high alarm current."""
    inp = BatteryBackupInput(
        total_standby_current_ma=200.0, total_alarm_current_ma=5000.0, standby_hours=24.0
    )
    result = calculate_battery_backup(inp)

    assert result.required_amp_hours > 0
    assert result.recommended_amp_hours > result.required_amp_hours


def test_battery_backup_minimal_current() -> None:
    """Test battery backup with minimal current."""
    inp = BatteryBackupInput(
        total_standby_current_ma=100.0, total_alarm_current_ma=500.0, standby_hours=24.0
    )
    result = calculate_battery_backup(inp)

    assert result.required_amp_hours > 0
    assert result.recommended_amp_hours == result.required_amp_hours * 1.2


def test_battery_backup_short_standby() -> None:
    """Test battery backup with short standby time."""
    inp = BatteryBackupInput(
        total_standby_current_ma=500.0, total_alarm_current_ma=2000.0, standby_hours=12.0
    )
    result = calculate_battery_backup(inp)

    # Shorter standby time
    assert result.required_amp_hours > 0
    assert result.recommended_amp_hours == result.required_amp_hours * 1.2
