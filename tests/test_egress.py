from __future__ import annotations

from open_gov_firecodes.egress import (
    EgressCapacityInput,
    required_widths,
    min_exits_by_occupant_load,
    TravelDistanceInput,
    travel_distance_check,
    allowed_travel_distance_ft,
)


def test_min_exits_1_for_low_occupancy() -> None:
    """Test minimum exits for 49 or fewer occupants."""
    assert min_exits_by_occupant_load(1) == 1
    assert min_exits_by_occupant_load(25) == 1
    assert min_exits_by_occupant_load(49) == 1


def test_min_exits_2_for_medium_occupancy() -> None:
    """Test minimum exits for 50-499 occupants."""
    assert min_exits_by_occupant_load(50) == 2
    assert min_exits_by_occupant_load(250) == 2
    assert min_exits_by_occupant_load(499) == 2


def test_min_exits_3_for_high_occupancy() -> None:
    """Test minimum exits for 500-999 occupants."""
    assert min_exits_by_occupant_load(500) == 3
    assert min_exits_by_occupant_load(750) == 3
    assert min_exits_by_occupant_load(999) == 3


def test_min_exits_4_for_very_high_occupancy() -> None:
    """Test minimum exits for 1000+ occupants."""
    assert min_exits_by_occupant_load(1000) == 4
    assert min_exits_by_occupant_load(1500) == 4
    assert min_exits_by_occupant_load(5000) == 4


def test_required_widths_sprinklered() -> None:
    """Test egress width calculations for sprinklered building."""
    inp = EgressCapacityInput(occupants=200, sprinklered=True)
    result = required_widths(inp)

    assert result.min_exits == 2
    # Stairs: 0.20 * 200 = 40 inches
    assert result.stair_width_in == 40.0
    # Other egress: 0.15 * 200 = 30 inches
    assert result.other_width_in == 30.0


def test_required_widths_unsprinklered() -> None:
    """Test egress width calculations for unsprinklered building."""
    inp = EgressCapacityInput(occupants=200, sprinklered=False)
    result = required_widths(inp)

    assert result.min_exits == 2
    # Stairs: 0.30 * 200 = 60 inches
    assert result.stair_width_in == 60.0
    # Other egress: 0.20 * 200 = 40 inches
    assert result.other_width_in == 40.0


def test_required_widths_low_occupancy_sprinklered() -> None:
    """Test egress widths for low occupancy sprinklered."""
    inp = EgressCapacityInput(occupants=30, sprinklered=True)
    result = required_widths(inp)

    assert result.min_exits == 1
    # Stairs: 0.20 * 30 = 6 inches
    assert result.stair_width_in == 6.0
    # Other: 0.15 * 30 = 4.5 inches
    assert result.other_width_in == 4.5


def test_required_widths_high_occupancy_unsprinklered() -> None:
    """Test egress widths for high occupancy unsprinklered."""
    inp = EgressCapacityInput(occupants=600, sprinklered=False)
    result = required_widths(inp)

    assert result.min_exits == 3
    # Stairs: 0.30 * 600 = 180 inches
    assert result.stair_width_in == 180.0
    # Other: 0.20 * 600 = 120 inches
    assert result.other_width_in == 120.0


def test_required_widths_boundary_50_occupants() -> None:
    """Test egress requirements at 50 occupant boundary."""
    inp = EgressCapacityInput(occupants=50, sprinklered=True)
    result = required_widths(inp)

    assert result.min_exits == 2
    assert result.stair_width_in == 10.0
    assert result.other_width_in == 7.5


def test_required_widths_boundary_500_occupants() -> None:
    """Test egress requirements at 500 occupant boundary."""
    inp = EgressCapacityInput(occupants=500, sprinklered=True)
    result = required_widths(inp)

    assert result.min_exits == 3
    assert result.stair_width_in == 100.0
    assert result.other_width_in == 75.0


def test_required_widths_boundary_1000_occupants() -> None:
    """Test egress requirements at 1000 occupant boundary."""
    inp = EgressCapacityInput(occupants=1000, sprinklered=False)
    result = required_widths(inp)

    assert result.min_exits == 4
    assert result.stair_width_in == 300.0
    assert result.other_width_in == 200.0


def test_allowed_travel_distance_sprinklered() -> None:
    """Test allowed travel distance for sprinklered building."""
    distance = allowed_travel_distance_ft("B", sprinklered=True)
    assert distance == 300.0


def test_allowed_travel_distance_unsprinklered() -> None:
    """Test allowed travel distance for unsprinklered building."""
    distance = allowed_travel_distance_ft("M", sprinklered=False)
    assert distance == 200.0


def test_allowed_travel_distance_any_occupancy() -> None:
    """Test that travel distance is occupancy-agnostic in screening mode."""
    # All occupancy groups should return same values in screening mode
    assert allowed_travel_distance_ft("A", True) == 300.0
    assert allowed_travel_distance_ft("E", True) == 300.0
    assert allowed_travel_distance_ft("R", True) == 300.0
    assert allowed_travel_distance_ft("S", False) == 200.0


def test_travel_distance_check_compliant() -> None:
    """Test travel distance check for compliant condition."""
    inp = TravelDistanceInput(occupancy_group="B", sprinklered=True, measured_travel_ft=275.0)
    result = travel_distance_check(inp)

    assert result.allowed_ft == 300.0
    assert result.compliant is True


def test_travel_distance_check_non_compliant() -> None:
    """Test travel distance check for non-compliant condition."""
    inp = TravelDistanceInput(occupancy_group="M", sprinklered=False, measured_travel_ft=250.0)
    result = travel_distance_check(inp)

    assert result.allowed_ft == 200.0
    assert result.compliant is False


def test_travel_distance_check_exact_limit() -> None:
    """Test travel distance check at exact limit."""
    inp = TravelDistanceInput(occupancy_group="B", sprinklered=True, measured_travel_ft=300.0)
    result = travel_distance_check(inp)

    assert result.allowed_ft == 300.0
    assert result.compliant is True


def test_travel_distance_check_just_over_limit() -> None:
    """Test travel distance check just over limit."""
    inp = TravelDistanceInput(occupancy_group="B", sprinklered=True, measured_travel_ft=300.1)
    result = travel_distance_check(inp)

    assert result.allowed_ft == 300.0
    assert result.compliant is False
