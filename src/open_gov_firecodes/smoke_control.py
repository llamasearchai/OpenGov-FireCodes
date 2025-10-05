from __future__ import annotations

from dataclasses import dataclass
from typing import Literal
import math

SmokeControlMethod = Literal["pressurization", "exhaust", "airflow"]

@dataclass(frozen=True)
class StairwellPressuralizationInput:
    """Calculate stairwell pressurization requirements."""
    stairwell_volume_ft3: float
    number_of_doors: int
    door_area_ft2: float = 21.0  # Typical 3' × 7' door
    target_pressure_diff_inwc: float = 0.10  # Inches water column

@dataclass(frozen=True)
class PressuralizationResult:
    required_cfm: float
    fan_pressure_inwc: float
    door_opening_force_lbf: float

def calculate_stairwell_pressurization(inp: StairwellPressuralizationInput) -> PressuralizationResult:
    """
    IBC/NFPA 92 stairwell pressurization.
    Calculate fan CFM needed to maintain pressure differential.
    """
    # Air leakage through doors (simplified)
    # Q = C × A × sqrt(ΔP)
    # Where C ≈ 0.65 for door gaps
    leakage_coefficient = 0.65
    total_door_area = inp.number_of_doors * inp.door_area_ft2
    
    # Leakage area (assume 1% of door area for gaps)
    leakage_area_ft2 = total_door_area * 0.01
    
    # CFM calculation
    required_cfm = (leakage_coefficient * leakage_area_ft2 * 
                   math.sqrt(inp.target_pressure_diff_inwc) * 4005)
    
    # Fan pressure (add 25% for duct losses)
    fan_pressure = inp.target_pressure_diff_inwc * 1.25
    
    # Door opening force (simplified)
    # F = ΔP × Area × conversion factor
    door_force = (inp.target_pressure_diff_inwc * inp.door_area_ft2 * 5.2)
    
    return PressuralizationResult(
        required_cfm=required_cfm,
        fan_pressure_inwc=fan_pressure,
        door_opening_force_lbf=door_force
    )

@dataclass(frozen=True)
class AtriumSmokeControlInput:
    """Atrium smoke exhaust requirements."""
    atrium_area_ft2: float
    atrium_height_ft: float
    plume_fire_size_kw: float = 5000.0

@dataclass(frozen=True)
class AtriumSmokeControlResult:
    exhaust_cfm: float
    clear_height_ft: float
    smoke_layer_depth_ft: float

def calculate_atrium_smoke_exhaust(inp: AtriumSmokeControlInput) -> AtriumSmokeControlResult:
    """
    NFPA 92 atrium smoke control.
    Calculate exhaust rate for smoke layer management.
    """
    # Plume mass flow rate (Heskestad correlation)
    # m_dot = 0.071 Q_c^(1/3) z^(5/3)
    # For screening: assume clear height is 2/3 of total height
    clear_height = inp.atrium_height_ft * (2.0 / 3.0)
    smoke_layer_depth = inp.atrium_height_ft - clear_height
    
    # Convert fire size to BTU/s (1 kW = 0.9478 BTU/s)
    q_btu_s = inp.plume_fire_size_kw * 0.9478
    
    # Volumetric flow rate (simplified for screening)
    # Typically 4-6 air changes per hour for the smoke layer volume
    smoke_volume = inp.atrium_area_ft2 * smoke_layer_depth
    exhaust_cfm = (smoke_volume * 6.0) / 60.0  # 6 ACH
    
    # Ensure minimum based on plume
    min_exhaust = 20000.0  # Minimum 20,000 CFM typical
    exhaust_cfm = max(exhaust_cfm, min_exhaust)
    
    return AtriumSmokeControlResult(
        exhaust_cfm=exhaust_cfm,
        clear_height_ft=clear_height,
        smoke_layer_depth_ft=smoke_layer_depth
    )
