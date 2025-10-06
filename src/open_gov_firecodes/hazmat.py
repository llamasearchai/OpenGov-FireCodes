from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class MAQItem:
    material: str
    quantity: float
    maq_base: float
    sprinkler_multiplier: float = 1.0
    control_area_multiplier: float = 1.0

    def adjusted_maq(self) -> float:
        return float(self.maq_base * self.sprinkler_multiplier * self.control_area_multiplier)

    def ratio(self) -> float:
        adj = self.adjusted_maq()
        return float(self.quantity / adj) if adj > 0 else float("inf")


@dataclass(frozen=True)
class MAQSummary:
    total_materials: int
    exceeds: List[str]


def maq_check(items: List[MAQItem]) -> MAQSummary:
    exceeds = [it.material for it in items if it.ratio() > 1.0]
    return MAQSummary(total_materials=len(items), exceeds=exceeds)
