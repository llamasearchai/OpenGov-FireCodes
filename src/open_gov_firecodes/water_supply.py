from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class WaterSupplyPoint:
    """Single point on water supply curve."""

    flow_gpm: float
    pressure_psi: float


@dataclass(frozen=True)
class SystemDemandPoint:
    """Single point on system demand curve."""

    flow_gpm: float
    pressure_psi: float


@dataclass(frozen=True)
class WaterSupplyAnalysis:
    """Water supply vs. demand analysis."""

    supply_curve: List[WaterSupplyPoint]
    demand_curve: List[SystemDemandPoint]


@dataclass(frozen=True)
class WaterSupplyResult:
    adequate: bool
    available_margin_psi: float
    operating_point_gpm: float
    operating_point_psi: float


def analyze_water_supply(
    static_psi: float,
    residual_psi: float,
    residual_flow_gpm: float,
    demand_flow_gpm: float,
    demand_pressure_psi: float,
) -> WaterSupplyResult:
    """
    Water supply adequacy check using flow test data.
    Compare available supply to system demand.
    """
    # Calculate supply curve using Hazen-Williams approximation
    # P1/P2 = (Q1/Q2)^1.85
    # Available pressure at demand flow
    if residual_flow_gpm > 0:
        flow_ratio = demand_flow_gpm / residual_flow_gpm
        pressure_ratio = flow_ratio**1.85
        available_at_demand = static_psi - (static_psi - residual_psi) * pressure_ratio
    else:
        available_at_demand = static_psi

    # Check adequacy
    margin = available_at_demand - demand_pressure_psi
    adequate = margin >= 0

    return WaterSupplyResult(
        adequate=adequate,
        available_margin_psi=margin,
        operating_point_gpm=demand_flow_gpm,
        operating_point_psi=available_at_demand,
    )


@dataclass(frozen=True)
class StorageTankInput:
    """Fire protection water storage tank sizing."""

    sprinkler_demand_gpm: float
    sprinkler_duration_min: float
    standpipe_demand_gpm: float
    standpipe_duration_min: float
    foam_demand_gal: float = 0.0


@dataclass(frozen=True)
class StorageTankResult:
    total_storage_gallons: float
    sprinkler_storage_gallons: float
    standpipe_storage_gallons: float
    recommended_tank_size_gallons: float


def size_storage_tank(inp: StorageTankInput) -> StorageTankResult:
    """
    Calculate required fire protection water storage.
    Per NFPA 22 and applicable standards.
    """
    sprinkler_storage = inp.sprinkler_demand_gpm * inp.sprinkler_duration_min
    standpipe_storage = inp.standpipe_demand_gpm * inp.standpipe_duration_min

    # Total required
    total_required = sprinkler_storage + standpipe_storage + inp.foam_demand_gal

    # Add 10% for losses and safety
    recommended = total_required * 1.10

    # Round up to standard tank sizes
    standard_sizes = [
        5000,
        10000,
        15000,
        20000,
        25000,
        30000,
        40000,
        50000,
        75000,
        100000,
        150000,
        200000,
    ]

    tank_size = recommended
    for size in standard_sizes:
        if size >= recommended:
            tank_size = size
            break

    return StorageTankResult(
        total_storage_gallons=total_required,
        sprinkler_storage_gallons=sprinkler_storage,
        standpipe_storage_gallons=standpipe_storage,
        recommended_tank_size_gallons=tank_size,
    )
