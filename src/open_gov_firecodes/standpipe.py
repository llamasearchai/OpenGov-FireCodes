from __future__ import annotations

from dataclasses import dataclass

from .utils import PSI_PER_FT_WATER


@dataclass(frozen=True)
class StandpipeDemandInput:
    number_of_standpipes: int
    elevation_gain_ft: float
    friction_loss_psi: float
    supply_psi: float = 0.0


@dataclass(frozen=True)
class StandpipeDemandResult:
    flow_gpm: float
    residual_at_outlet_psi: float
    required_pump_discharge_psi: float


def class_i_flow_gpm(n: int) -> float:
    if n <= 1:
        return 500.0
    return min(1000.0, 500.0 + 250.0 * (n - 1))


def standpipe_pump_head(inp: StandpipeDemandInput) -> StandpipeDemandResult:
    flow = class_i_flow_gpm(inp.number_of_standpipes)
    residual_outlet = 100.0
    elevation_psi = inp.elevation_gain_ft * PSI_PER_FT_WATER
    required_at_base = residual_outlet + elevation_psi + inp.friction_loss_psi
    pump_discharge = max(0.0, required_at_base - inp.supply_psi)
    return StandpipeDemandResult(
        flow_gpm=flow,
        residual_at_outlet_psi=residual_outlet,
        required_pump_discharge_psi=pump_discharge,
    )
