from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AreaDensityInput:
    density_gpm_per_ft2: float
    area_ft2: float
    hose_allowance_gpm: float = 250.0


@dataclass(frozen=True)
class AreaDensityResult:
    demand_flow_gpm: float


def area_density_demand(inp: AreaDensityInput) -> AreaDensityResult:
    if inp.density_gpm_per_ft2 <= 0 or inp.area_ft2 <= 0 or inp.hose_allowance_gpm < 0:
        raise ValueError("Invalid inputs.")
    q = inp.density_gpm_per_ft2 * inp.area_ft2 + inp.hose_allowance_gpm
    return AreaDensityResult(demand_flow_gpm=q)
