from __future__ import annotations

import pytest
from open_gov_firecodes.states import (
    list_states,
    get_state,
)


def test_list_states() -> None:
    """Test listing all state profiles."""
    states = list_states()

    # Should have exactly 3 states
    assert len(states) == 3

    # Check state codes are present
    codes = [s.code for s in states]
    assert "CA" in codes
    assert "IN" in codes
    assert "OH" in codes

    # Verify states are sorted by code
    assert codes == sorted(codes)


def test_list_states_completeness() -> None:
    """Test that each state profile has all required fields."""
    states = list_states()

    for state in states:
        assert state.code in ["CA", "IN", "OH"]
        assert isinstance(state.name, str)
        assert len(state.name) > 0
        assert isinstance(state.adopts, str)
        assert len(state.adopts) > 0
        assert isinstance(state.agencies, list)
        assert len(state.agencies) > 0
        assert isinstance(state.notes, str)
        assert len(state.notes) > 0


def test_get_state_california() -> None:
    """Test retrieving California state profile."""
    state = get_state("CA")

    assert state.code == "CA"
    assert state.name == "California"
    assert "CBC/CFC" in state.adopts
    assert "OSFM" in state.agencies
    assert "WUI" in state.notes or "wildland" in state.notes.lower()


def test_get_state_indiana() -> None:
    """Test retrieving Indiana state profile."""
    state = get_state("IN")

    assert state.code == "IN"
    assert state.name == "Indiana"
    assert "Indiana Building/Fire Codes" in state.adopts
    assert any("IDHS" in agency or "State Fire Marshal" in agency for agency in state.agencies)


def test_get_state_ohio() -> None:
    """Test retrieving Ohio state profile."""
    state = get_state("OH")

    assert state.code == "OH"
    assert state.name == "Ohio"
    assert "Ohio Building/Fire Codes" in state.adopts
    assert any("Ohio Board of Building Standards" in agency for agency in state.agencies)


def test_get_state_invalid() -> None:
    """Test that getting an invalid state raises KeyError."""
    with pytest.raises(KeyError) as exc_info:
        get_state("TX")  # type: ignore

    assert "Unsupported state" in str(exc_info.value)
    assert "TX" in str(exc_info.value)


def test_get_state_invalid_lowercase() -> None:
    """Test that lowercase state codes also raise errors."""
    with pytest.raises(KeyError):
        get_state("ca")  # type: ignore


def test_california_profile_details() -> None:
    """Test detailed California profile information."""
    state = get_state("CA")

    # Check for multiple agencies
    assert len(state.agencies) >= 2
    assert "Local Fire Authority" in state.agencies or any("Local" in a for a in state.agencies)

    # Verify IBC/IFC-based codes
    assert "IBC" in state.adopts or "IFC" in state.adopts


def test_indiana_profile_details() -> None:
    """Test detailed Indiana profile information."""
    state = get_state("IN")

    assert len(state.agencies) >= 1
    assert "amendments" in state.notes.lower()


def test_ohio_profile_details() -> None:
    """Test detailed Ohio profile information."""
    state = get_state("OH")

    assert len(state.agencies) >= 1
    assert "Ohio" in state.adopts


def test_state_profile_immutability() -> None:
    """Test that StateProfile is frozen (immutable)."""
    state = get_state("CA")

    # Attempting to modify should raise an error
    with pytest.raises(Exception):  # FrozenInstanceError or AttributeError
        state.name = "Modified Name"  # type: ignore


def test_all_states_have_local_ahj() -> None:
    """Test that all states reference local authorities."""
    states = list_states()

    for state in states:
        # Each state should mention local authorities either in agencies or notes
        agencies_str = " ".join(state.agencies).lower()
        notes_str = state.notes.lower()
        combined = agencies_str + " " + notes_str

        assert "local" in combined or "ahj" in combined, (
            f"State {state.code} should reference local authorities"
        )
