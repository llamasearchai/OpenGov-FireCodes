from __future__ import annotations

from open_gov_firecodes.occupancy import OccupantLoadInput, occupant_load
from open_gov_firecodes.egress import required_widths, EgressCapacityInput


def test_occupant_load_and_widths() -> None:
    ol = occupant_load(OccupantLoadInput(area_ft2=2000.0, load_factor_ft2_per_person=100.0))
    assert ol == 20
    res = required_widths(EgressCapacityInput(occupants=ol, sprinklered=True))
    assert abs(res.stair_width_in - 4.0) < 1e-6  # 20 * 0.20
    assert abs(res.other_width_in - 3.0) < 1e-6  # 20 * 0.15
