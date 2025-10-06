from __future__ import annotations

from open_gov_firecodes.foam_systems import (
    FoamConcentrateInput,
    calculate_foam_concentrate,
    FoamProportioningInput,
    size_foam_proportioner,
)


def test_foam_concentrate_afff() -> None:
    """Test AFFF foam concentrate calculation."""
    inp = FoamConcentrateInput(
        protected_area_ft2=1000.0,
        application_rate_gpm_per_ft2=0.10,
        discharge_time_min=10.0,
        foam_type="AFFF",
        concentration_percent=3.0,
    )
    result = calculate_foam_concentrate(inp)

    # Application rate = 1000 * 0.10 = 100 gpm
    assert result.application_rate_gpm == 100.0

    # Total solution = 100 gpm * 10 min = 1000 gallons
    assert result.total_solution_gallons == 1000.0

    # Foam concentrate = 1000 * 0.03 = 30 gallons
    assert result.foam_concentrate_gallons == 30.0

    # Water = 1000 - 30 = 970 gallons
    assert result.total_water_gallons == 970.0


def test_foam_concentrate_ar_afff() -> None:
    """Test AR-AFFF foam concentrate calculation with 6% concentration."""
    inp = FoamConcentrateInput(
        protected_area_ft2=500.0,
        application_rate_gpm_per_ft2=0.20,
        discharge_time_min=15.0,
        foam_type="AR-AFFF",
        concentration_percent=6.0,
    )
    result = calculate_foam_concentrate(inp)

    # Application rate = 500 * 0.20 = 100 gpm
    assert result.application_rate_gpm == 100.0

    # Total solution = 100 * 15 = 1500 gallons
    assert result.total_solution_gallons == 1500.0

    # Foam concentrate = 1500 * 0.06 = 90 gallons
    assert result.foam_concentrate_gallons == 90.0

    # Water = 1500 - 90 = 1410 gallons
    assert result.total_water_gallons == 1410.0


def test_foam_concentrate_fffp() -> None:
    """Test FFFP foam concentrate calculation."""
    inp = FoamConcentrateInput(
        protected_area_ft2=2000.0,
        application_rate_gpm_per_ft2=0.15,
        discharge_time_min=20.0,
        foam_type="FFFP",
        concentration_percent=3.0,
    )
    result = calculate_foam_concentrate(inp)

    # Application rate = 2000 * 0.15 = 300 gpm
    assert result.application_rate_gpm == 300.0

    # Total solution = 300 * 20 = 6000 gallons
    assert result.total_solution_gallons == 6000.0

    # Foam concentrate = 6000 * 0.03 = 180 gallons
    assert result.foam_concentrate_gallons == 180.0


def test_foam_concentrate_protein() -> None:
    """Test protein foam concentrate calculation."""
    inp = FoamConcentrateInput(
        protected_area_ft2=750.0,
        application_rate_gpm_per_ft2=0.16,
        discharge_time_min=30.0,
        foam_type="protein",
        concentration_percent=6.0,
    )
    result = calculate_foam_concentrate(inp)

    # Application rate = 750 * 0.16 = 120 gpm
    assert result.application_rate_gpm == 120.0

    # Total solution = 120 * 30 = 3600 gallons
    assert result.total_solution_gallons == 3600.0

    # Foam concentrate = 3600 * 0.06 = 216 gallons
    assert result.foam_concentrate_gallons == 216.0


def test_foam_concentrate_class_a() -> None:
    """Test Class A foam concentrate calculation."""
    inp = FoamConcentrateInput(
        protected_area_ft2=10000.0,
        application_rate_gpm_per_ft2=0.05,
        discharge_time_min=60.0,
        foam_type="class_a",
        concentration_percent=0.5,
    )
    result = calculate_foam_concentrate(inp)

    # Application rate = 10000 * 0.05 = 500 gpm
    assert result.application_rate_gpm == 500.0

    # Total solution = 500 * 60 = 30000 gallons
    assert result.total_solution_gallons == 30000.0

    # Foam concentrate = 30000 * 0.005 = 150 gallons
    assert result.foam_concentrate_gallons == 150.0


def test_foam_proportioner_pressure() -> None:
    """Test pressure proportioner sizing for low flow."""
    inp = FoamProportioningInput(
        water_flow_gpm=50.0, concentration_percent=3.0, water_pressure_psi=100.0
    )
    result = size_foam_proportioner(inp)

    # Foam flow = 50 * 0.03 = 1.5 gpm
    assert result.foam_flow_gpm == 1.5

    # Foam pressure = 100 + 10 = 110 psi
    assert result.foam_pressure_psi == 110.0

    # Type should be Pressure Proportioner for < 100 gpm
    assert result.proportioner_type == "Pressure Proportioner"


def test_foam_proportioner_balanced_pressure() -> None:
    """Test balanced pressure proportioner sizing for medium flow."""
    inp = FoamProportioningInput(
        water_flow_gpm=250.0, concentration_percent=6.0, water_pressure_psi=80.0
    )
    result = size_foam_proportioner(inp)

    # Foam flow = 250 * 0.06 = 15 gpm
    assert result.foam_flow_gpm == 15.0

    # Foam pressure = 80 + 10 = 90 psi
    assert result.foam_pressure_psi == 90.0

    # Type should be Balanced Pressure Proportioner for 100-500 gpm
    assert result.proportioner_type == "Balanced Pressure Proportioner"


def test_foam_proportioner_pump() -> None:
    """Test pump proportioner sizing for high flow."""
    inp = FoamProportioningInput(
        water_flow_gpm=1000.0, concentration_percent=3.0, water_pressure_psi=120.0
    )
    result = size_foam_proportioner(inp)

    # Foam flow = 1000 * 0.03 = 30 gpm
    assert result.foam_flow_gpm == 30.0

    # Foam pressure = 120 + 10 = 130 psi
    assert result.foam_pressure_psi == 130.0

    # Type should be Pump Proportioner for >= 500 gpm
    assert result.proportioner_type == "Pump Proportioner"


def test_foam_proportioner_boundary_100gpm() -> None:
    """Test proportioner selection at 100 gpm boundary."""
    inp = FoamProportioningInput(
        water_flow_gpm=100.0, concentration_percent=3.0, water_pressure_psi=100.0
    )
    result = size_foam_proportioner(inp)

    # At 100 gpm, should select Balanced Pressure Proportioner
    assert result.proportioner_type == "Balanced Pressure Proportioner"


def test_foam_proportioner_boundary_500gpm() -> None:
    """Test proportioner selection at 500 gpm boundary."""
    inp = FoamProportioningInput(
        water_flow_gpm=500.0, concentration_percent=3.0, water_pressure_psi=100.0
    )
    result = size_foam_proportioner(inp)

    # At 500 gpm, should select Pump Proportioner
    assert result.proportioner_type == "Pump Proportioner"
