from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Literal

ConstructionType = Literal["I-A", "I-B", "II-A", "II-B", "III-A", "III-B", "IV-HT", "V-A", "V-B"]
OccupancyGroup = Literal["A", "B", "E", "F", "H", "I", "M", "R", "S", "U"]

@dataclass(frozen=True)
class FireRatingInput:
    construction_type: ConstructionType
    occupancy_group: OccupancyGroup
    stories: int
    sprinklered: bool

@dataclass(frozen=True)
class FireRatingResult:
    exterior_walls_hours: float
    structural_frame_hours: float
    floor_hours: float
    roof_hours: float
    allowable_area_increase_factor: float

def get_base_fire_ratings(construction_type: ConstructionType) -> Dict[str, float]:
    """IBC Table 601 - Fire-resistance rating requirements (hours)."""
    ratings = {
        "I-A": {"frame": 3, "walls": 3, "floor": 2, "roof": 1.5},
        "I-B": {"frame": 2, "walls": 2, "floor": 2, "roof": 1},
        "II-A": {"frame": 1, "walls": 1, "floor": 1, "roof": 1},
        "II-B": {"frame": 0, "walls": 0, "floor": 0, "roof": 0},
        "III-A": {"frame": 1, "walls": 2, "floor": 1, "roof": 1},
        "III-B": {"frame": 0, "walls": 2, "floor": 0, "roof": 0},
        "IV-HT": {"frame": 1, "walls": 2, "floor": 1, "roof": 1},
        "V-A": {"frame": 1, "walls": 1, "floor": 1, "roof": 1},
        "V-B": {"frame": 0, "walls": 0, "floor": 0, "roof": 0},
    }
    return ratings.get(construction_type, ratings["V-B"])

def calculate_area_increase(sprinklered: bool) -> float:
    """IBC allowable area increase factors."""
    if sprinklered:
        return 3.0  # Typically 200% increase (3x multiplier)
    return 1.0

def fire_rating_requirements(inp: FireRatingInput) -> FireRatingResult:
    """Determine fire rating requirements based on construction type."""
    ratings = get_base_fire_ratings(inp.construction_type)
    area_factor = calculate_area_increase(inp.sprinklered)
    
    return FireRatingResult(
        exterior_walls_hours=ratings["walls"],
        structural_frame_hours=ratings["frame"],
        floor_hours=ratings["floor"],
        roof_hours=ratings["roof"],
        allowable_area_increase_factor=area_factor
    )

@dataclass(frozen=True)
class SeparationInput:
    """Fire separation requirements between occupancies."""
    occupancy_a: OccupancyGroup
    occupancy_b: OccupancyGroup
    sprinklered: bool

@dataclass(frozen=True)
class SeparationResult:
    required_hours: float
    requires_separation: bool

def occupancy_separation_hours(inp: SeparationInput) -> SeparationResult:
    """
    IBC Table 508.4 - Required separation between occupancies.
    Simplified screening values.
    """
    # Hazardous materials always require separation
    if "H" in [inp.occupancy_a, inp.occupancy_b]:
        hours = 3.0 if not inp.sprinklered else 2.0
        return SeparationResult(required_hours=hours, requires_separation=True)
    
    # Institutional from other uses
    if "I" in [inp.occupancy_a, inp.occupancy_b]:
        hours = 2.0 if not inp.sprinklered else 1.0
        return SeparationResult(required_hours=hours, requires_separation=True)
    
    # Similar uses may not require separation
    similar_groups = [
        ["B", "M", "S"],
        ["R", "E"],
        ["F", "S"]
    ]
    
    for group in similar_groups:
        if inp.occupancy_a in group and inp.occupancy_b in group:
            return SeparationResult(required_hours=0.0, requires_separation=False)
    
    # Default separation
    hours = 2.0 if not inp.sprinklered else 1.0
    return SeparationResult(required_hours=hours, requires_separation=True)
