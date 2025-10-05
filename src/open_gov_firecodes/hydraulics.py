from __future__ import annotations

from dataclasses import dataclass

from .utils import PSI_PER_FT_WATER

@dataclass(frozen=True)
class HazenWilliamsInput:
    Q_gpm: float
    C: float
    d_in: float
    L_ft: float

@dataclass(frozen=True)
class HazenWilliamsResult:
    head_loss_ft: float
    pressure_loss_psi: float

def hazen_williams(inp: HazenWilliamsInput) -> HazenWilliamsResult:
    """
    Hazen–Williams head loss in feet and psi. Units: Q gpm, d inches, L feet.
    """
    if inp.Q_gpm < 0 or inp.C <= 0 or inp.d_in <= 0 or inp.L_ft < 0:
        raise ValueError("Invalid input values.")
    # h_f in feet using standard US customary formula
    hf_per_100ft = 4.52 * (inp.Q_gpm ** 1.85) / (inp.C ** 1.85 * inp.d_in ** 4.87)
    hf = hf_per_100ft * (inp.L_ft / 100.0)
    dpsi = hf * PSI_PER_FT_WATER
    return HazenWilliamsResult(head_loss_ft=hf, pressure_loss_psi=dpsi)
