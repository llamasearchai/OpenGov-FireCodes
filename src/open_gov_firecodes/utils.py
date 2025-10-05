from __future__ import annotations

from dataclasses import dataclass

FT_PER_IN = 1.0 / 12.0
PSI_PER_FT_WATER = 0.433

def ceil_int(x: float) -> int:
    import math

    return int(math.ceil(x))
