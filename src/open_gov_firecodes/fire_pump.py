from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .utils import PSI_PER_FT_WATER

PumpType = Literal["horizontal_split_case", "vertical_turbine", "vertical_inline"]

@dataclass(frozen=True)
class FirePumpInput:
    rated_flow_gpm: float
    rated_pressure_psi: float
    suction_pressure_psi: float
    pump_type: PumpType
    elevation_ft: float = 0.0

@dataclass(frozen=True)
class FirePumpResult:
    net_pressure_psi: float
    churn_pressure_psi: float
    max_flow_at_65pct_psi: float
    bhp_at_rated: float
    motor_hp_required: float

def calculate_fire_pump_performance(inp: FirePumpInput) -> FirePumpResult:
    """
    NFPA 20 fire pump performance calculations.
    Screening-level performance curve estimates.
    """
    # Elevation adjustment
    elevation_loss = inp.elevation_ft * PSI_PER_FT_WATER
    
    # Net pressure at rated conditions
    net_pressure = inp.rated_pressure_psi - elevation_loss
    
    # Churn pressure (shutoff): typically 120% of rated for centrifugal
    churn_pressure = inp.rated_pressure_psi * 1.20
    
    # Flow at 65% rated pressure (typically ~150% rated flow)
    flow_at_65pct = inp.rated_flow_gpm * 1.50
    
    # Brake horsepower calculation
    # BHP = (Q × H) / (3960 × efficiency)
    # Assume 85% efficiency for screening
    efficiency = 0.85
    bhp = (inp.rated_flow_gpm * inp.rated_pressure_psi * 2.31) / (3960.0 * efficiency)
    
    # Motor HP: typically 1.15 service factor
    motor_hp = bhp * 1.15
    
    return FirePumpResult(
        net_pressure_psi=net_pressure,
        churn_pressure_psi=churn_pressure,
        max_flow_at_65pct_psi=flow_at_65pct,
        bhp_at_rated=bhp,
        motor_hp_required=motor_hp
    )

@dataclass(frozen=True)
class JockeyPumpInput:
    """Jockey pump sizing for pressure maintenance."""
    fire_pump_flow_gpm: float
    system_pressure_psi: float
    leakage_gpm: float = 0.0

@dataclass(frozen=True)
class JockeyPumpResult:
    recommended_flow_gpm: float
    recommended_pressure_psi: float
    start_pressure_psi: float
    stop_pressure_psi: float

def size_jockey_pump(inp: JockeyPumpInput) -> JockeyPumpResult:
    """
    NFPA 20 jockey pump sizing.
    Typically 1% of fire pump flow or makeup leakage, whichever is greater.
    """
    min_flow = max(inp.fire_pump_flow_gpm * 0.01, inp.leakage_gpm)
    recommended_flow = min(min_flow, 50.0)  # Cap at 50 gpm typical
    
    # Pressure: 10-20 psi above system pressure
    recommended_pressure = inp.system_pressure_psi + 15.0
    
    # Pressure switch settings
    start_pressure = inp.system_pressure_psi - 5.0
    stop_pressure = inp.system_pressure_psi + 10.0
    
    return JockeyPumpResult(
        recommended_flow_gpm=recommended_flow,
        recommended_pressure_psi=recommended_pressure,
        start_pressure_psi=start_pressure,
        stop_pressure_psi=stop_pressure
    )
