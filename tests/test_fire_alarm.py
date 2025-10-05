from __future__ import annotations

from open_gov_firecodes.fire_alarm import (
    AreaCoverageInput, calculate_device_coverage,
    BatteryBackupInput, calculate_battery_backup
)

def test_smoke_detector_coverage() -> None:
    """Test smoke detector spacing and coverage."""
    inp = AreaCoverageInput(
        area_ft2=3000.0,
        ceiling_height_ft=12.0,
        device_type="smoke",
        smooth_ceiling=True
    )
    res = calculate_device_coverage(inp)
    
    # 30 ft spacing for smooth ceiling
    assert res.max_spacing_ft == 30.0
    # 900 ft² per device (30×30)
    assert abs(res.coverage_area_per_device_ft2 - 900.0) < 1e-6
    # Need ~4 devices for 3000 ft²
    assert res.min_devices >= 3

def test_heat_detector_coverage() -> None:
    """Test heat detector spacing."""
    inp = AreaCoverageInput(
        area_ft2=5000.0,
        ceiling_height_ft=15.0,
        device_type="heat",
        smooth_ceiling=True
    )
    res = calculate_device_coverage(inp)
    
    assert res.max_spacing_ft == 50.0
    assert res.coverage_area_per_device_ft2 == 2500.0

def test_battery_backup_calculation() -> None:
    """Test NFPA 72 battery backup calculation."""
    inp = BatteryBackupInput(
        total_standby_current_ma=500.0,  # 500 mA standby
        total_alarm_current_ma=2000.0,   # 2A alarm
        standby_hours=24.0,
        alarm_minutes=5.0
    )
    res = calculate_battery_backup(inp)
    
    # 24h standby: 0.5A × 24h = 12 Ah
    # 5min alarm: 2A × (5/60)h = 0.167 Ah
    # Total ≈ 12.167 Ah
    assert abs(res.required_amp_hours - 12.167) < 0.01
    # With 20% safety: ~14.6 Ah
    assert abs(res.recommended_amp_hours - 14.6) < 0.1
