from __future__ import annotations

from open_gov_firecodes.water_supply import analyze_water_supply, StorageTankInput, size_storage_tank

def test_water_supply_adequate() -> None:
    """Test water supply adequacy check - adequate case."""
    res = analyze_water_supply(
        static_psi=80.0,
        residual_psi=60.0,
        residual_flow_gpm=1500.0,
        demand_flow_gpm=1000.0,
        demand_pressure_psi=50.0
    )
    
    # Should be adequate (demand < available)
    assert res.adequate is True
    assert res.available_margin_psi > 0

def test_water_supply_inadequate() -> None:
    """Test water supply adequacy check - inadequate case."""
    res = analyze_water_supply(
        static_psi=60.0,
        residual_psi=40.0,
        residual_flow_gpm=1000.0,
        demand_flow_gpm=1500.0,
        demand_pressure_psi=50.0
    )
    
    # Should be inadequate
    assert res.adequate is False
    assert res.available_margin_psi < 0

def test_storage_tank_sizing() -> None:
    """Test fire protection storage tank sizing."""
    inp = StorageTankInput(
        sprinkler_demand_gpm=500.0,
        sprinkler_duration_min=60.0,
        standpipe_demand_gpm=500.0,
        standpipe_duration_min=30.0,
        foam_demand_gal=0.0
    )
    res = size_storage_tank(inp)
    
    # Sprinkler: 500 × 60 = 30,000 gal
    assert abs(res.sprinkler_storage_gallons - 30000.0) < 1.0
    
    # Standpipe: 500 × 30 = 15,000 gal
    assert abs(res.standpipe_storage_gallons - 15000.0) < 1.0
    
    # Total: 45,000 gal
    assert abs(res.total_storage_gallons - 45000.0) < 1.0
    
    # Recommended should round up to standard size with 10% safety
    # 45,000 × 1.1 = 49,500 → rounds to 50,000
    assert res.recommended_tank_size_gallons == 50000.0
