from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

FoamType = Literal["AFFF", "AR-AFFF", "FFFP", "protein", "class_a"]

@dataclass(frozen=True)
class FoamConcentrateInput:
    protected_area_ft2: float
    application_rate_gpm_per_ft2: float
    discharge_time_min: float
    foam_type: FoamType
    concentration_percent: float

@dataclass(frozen=True)
class FoamConcentrateResult:
    total_water_gallons: float
    total_solution_gallons: float
    foam_concentrate_gallons: float
    application_rate_gpm: float

def calculate_foam_concentrate(inp: FoamConcentrateInput) -> FoamConcentrateResult:
    """
    NFPA 11 foam system concentrate calculations.
    Calculate foam concentrate quantity for a given hazard.
    """
    # Total application rate (gpm)
    app_rate = inp.protected_area_ft2 * inp.application_rate_gpm_per_ft2
    
    # Total solution needed
    total_solution = app_rate * inp.discharge_time_min
    
    # Foam concentrate quantity
    concentrate_fraction = inp.concentration_percent / 100.0
    foam_concentrate = total_solution * concentrate_fraction
    
    # Water quantity
    water_quantity = total_solution - foam_concentrate
    
    return FoamConcentrateResult(
        total_water_gallons=water_quantity,
        total_solution_gallons=total_solution,
        foam_concentrate_gallons=foam_concentrate,
        application_rate_gpm=app_rate
    )

@dataclass(frozen=True)
class FoamProportioningInput:
    """Foam proportioner sizing."""
    water_flow_gpm: float
    concentration_percent: float
    water_pressure_psi: float

@dataclass(frozen=True)
class FoamProportioningResult:
    foam_flow_gpm: float
    foam_pressure_psi: float
    proportioner_type: str

def size_foam_proportioner(inp: FoamProportioningInput) -> FoamProportioningResult:
    """
    Determine foam proportioner requirements.
    Common types: pressure, balanced pressure, pump proportioner.
    """
    # Foam flow rate needed
    concentrate_fraction = inp.concentration_percent / 100.0
    foam_flow = inp.water_flow_gpm * concentrate_fraction
    
    # Pressure requirements (simplified)
    foam_pressure = inp.water_pressure_psi + 10.0  # Injection pressure
    
    # Select proportioner type based on flow
    if inp.water_flow_gpm < 100:
        prop_type = "Pressure Proportioner"
    elif inp.water_flow_gpm < 500:
        prop_type = "Balanced Pressure Proportioner"
    else:
        prop_type = "Pump Proportioner"
    
    return FoamProportioningResult(
        foam_flow_gpm=foam_flow,
        foam_pressure_psi=foam_pressure,
        proportioner_type=prop_type
    )
