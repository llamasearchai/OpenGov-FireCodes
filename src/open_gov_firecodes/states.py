from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Literal

StateCode = Literal["CA", "IN", "OH"]


@dataclass(frozen=True)
class StateProfile:
    code: StateCode
    name: str
    adopts: str
    agencies: List[str]
    notes: str


def _ca() -> StateProfile:
    return StateProfile(
        code="CA",
        name="California",
        adopts="CBC/CFC (IBC/IFC-based) with state amendments",
        agencies=["OSFM", "Local Fire Authority", "DSA/HCAI (as applicable)"],
        notes="Expect local amendments; wildland–urban interface (WUI) may apply.",
    )


def _in_() -> StateProfile:
    return StateProfile(
        code="IN",
        name="Indiana",
        adopts="Indiana Building/Fire Codes (IBC/IFC-based) with state amendments",
        agencies=["IDHS/State Fire Marshal", "Local AHJ"],
        notes="State amendments modify IBC/IFC provisions; verify current adoptions.",
    )


def _oh() -> StateProfile:
    return StateProfile(
        code="OH",
        name="Ohio",
        adopts="Ohio Building/Fire Codes (IBC/IFC-based) with state amendments",
        agencies=["Ohio Board of Building Standards", "Local AHJ"],
        notes="Ohio-specific modifications; coordinate with local fire officials.",
    )


_REGISTRY: Dict[StateCode, StateProfile] = {"CA": _ca(), "IN": _in_(), "OH": _oh()}


def list_states() -> list[StateProfile]:
    return [p for _, p in sorted(_REGISTRY.items(), key=lambda kv: kv[0])]


def get_state(code: StateCode) -> StateProfile:
    if code not in _REGISTRY:
        raise KeyError(f"Unsupported state '{code}'. Supported: {', '.join(_REGISTRY.keys())}")
    return _REGISTRY[code]
