from __future__ import annotations

import pandas as pd
from pathlib import Path
from open_gov_firecodes.reports import write_life_safety_template


def test_write_life_safety_template(tmp_path: Path) -> None:
    """Test writing life safety template CSV."""
    output_file = tmp_path / "test_template.csv"

    # Write the template
    write_life_safety_template(output_file)

    # Verify file was created
    assert output_file.exists()

    # Read the file and verify structure
    df = pd.read_csv(output_file)

    # Check that all expected columns exist
    expected_columns = [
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

    assert list(df.columns) == expected_columns

    # Verify the file is empty (no data rows)
    assert len(df) == 0


def test_write_life_safety_template_custom_path(tmp_path: Path) -> None:
    """Test writing life safety template to custom path."""
    custom_dir = tmp_path / "subdir"
    custom_dir.mkdir()
    output_file = custom_dir / "custom_template.csv"

    write_life_safety_template(output_file)

    assert output_file.exists()
    df = pd.read_csv(output_file)
    assert len(df.columns) == 16  # Total number of columns


def test_write_life_safety_template_column_order(tmp_path: Path) -> None:
    """Test that columns are in the correct order."""
    output_file = tmp_path / "order_test.csv"

    write_life_safety_template(output_file)

    df = pd.read_csv(output_file)
    columns = list(df.columns)

    # Verify first few columns are in expected order
    assert columns[0] == "project"
    assert columns[1] == "address"
    assert columns[2] == "jurisdiction"
    assert columns[3] == "codes_adopted"
    assert columns[-1] == "notes"  # Last column should be notes
