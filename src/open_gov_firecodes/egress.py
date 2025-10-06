from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EgressCapacityInput:
    occupants: int
    sprinklered: bool = True


@dataclass(frozen=True)
class EgressCapacityResult:
    min_exits: int
    stair_width_in: float
    other_width_in: float


def min_exits_by_occupant_load(occupants: int) -> int:
    if occupants <= 49:
        return 1
    if occupants <= 499:
        return 2
    if occupants <= 999:
        return 3
    return 4


def required_widths(inp: EgressCapacityInput) -> EgressCapacityResult:
    """
    Compute minimum exit count and required aggregate egress widths (inches).
    Defaults reflect typical IBC-style values for screening.
    """
    stairs_factor = 0.20 if inp.sprinklered else 0.30
    other_factor = 0.15 if inp.sprinklered else 0.20
    stairs = stairs_factor * float(inp.occupants)
    other = other_factor * float(inp.occupants)
    return EgressCapacityResult(
        min_exits=min_exits_by_occupant_load(inp.occupants),
        stair_width_in=stairs,
        other_width_in=other,
    )


@dataclass(frozen=True)
class TravelDistanceInput:
    occupancy_group: str
    sprinklered: bool
    measured_travel_ft: float


@dataclass(frozen=True)
class TravelDistanceResult:
    allowed_ft: float
    compliant: bool


def allowed_travel_distance_ft(occupancy_group: str, sprinklered: bool) -> float:
    """
    Screening defaults: most common allowances (e.g., B, M, S).
    """
    base = 300.0 if sprinklered else 200.0
    return base


def travel_distance_check(inp: TravelDistanceInput) -> TravelDistanceResult:
    allowed = allowed_travel_distance_ft(inp.occupancy_group, inp.sprinklered)
    return TravelDistanceResult(allowed_ft=allowed, compliant=(inp.measured_travel_ft <= allowed))
