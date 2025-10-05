from __future__ import annotations

from open_gov_firecodes.fire_pump import (
    FirePumpInput, calculate_fire_pump_performance,
    JockeyPumpInput, size_jockey_pump
)

def test_fire_pump_performance() -> None:
    """Test fire pump performance calculations."""
    inp = FirePumpInput(
        rated_flow_gpm=1000.0,
        rated_pressure_psi=100.0,
        suction_pressure_psi=10.0,
        pump_type="horizontal_split_case",
        elevation_ft=0.0
    )
    res = calculate_fire_pump_performance(inp)
    
    # Check churn is ~120% of rated
    assert abs(res.churn_pressure_psi - 120.0) < 1.0
    
    # Max flow at 65% should be ~150% rated flow
    assert abs(res.max_flow_at_65pct_psi - 1500.0) < 1.0
    
    # BHP should be reasonable (check it's calculated)
    assert res.bhp_at_rated > 0
    assert res.motor_hp_required > res.bhp_at_rated

def test_jockey_pump_sizing() -> None:
    """Test jockey pump sizing."""
    inp = JockeyPumpInput(
        fire_pump_flow_gpm=1000.0,
        system_pressure_psi=100.0,
        leakage_gpm=5.0
    )
    res = size_jockey_pump(inp)
    
    # 1% of fire pump or leakage, whichever is greater
    # 1% × 1000 = 10 gpm > 5 gpm
    assert abs(res.recommended_flow_gpm - 10.0) < 1.0
    
    # Pressure ~15 psi above system
    assert abs(res.recommended_pressure_psi - 115.0) < 1.0
    
    # Start/stop pressures
    assert res.start_pressure_psi < inp.system_pressure_psi
    assert res.stop_pressure_psi > inp.system_pressure_psi
