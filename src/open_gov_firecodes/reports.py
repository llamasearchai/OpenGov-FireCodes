from __future__ import annotations

from pathlib import Path
import pandas as pd


def write_life_safety_template(path: Path) -> None:
    cols = [
        "project",
        "address",
        "jurisdiction",
        "codes_adopted",
        "occupancy_group",
        "construction_type",
        "sprinklered",
        "area_ft2",
        "occupant_load",
        "min_exits",
        "egress_width_stairs_in",
        "egress_width_other_in",
        "standpipe_required",
        "fire_flow_notes",
        "hazmat_control_areas",
        "notes",
    ]
    pd.DataFrame(columns=cols).to_csv(path, index=False)
