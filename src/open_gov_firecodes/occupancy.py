from __future__ import annotations

from dataclasses import dataclass

from .utils import ceil_int


@dataclass(frozen=True)
class OccupantLoadInput:
    area_ft2: float
    load_factor_ft2_per_person: float


def occupant_load(inp: OccupantLoadInput) -> int:
    """
    Return occupant load as a ceiling of area/load factor.
    """
    if inp.area_ft2 <= 0 or inp.load_factor_ft2_per_person <= 0:
        raise ValueError("area and load factor must be > 0")
    return ceil_int(inp.area_ft2 / inp.load_factor_ft2_per_person)
