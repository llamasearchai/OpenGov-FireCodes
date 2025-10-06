from __future__ import annotations

from open_gov_firecodes.fire_rating import (
    FireRatingInput,
    fire_rating_requirements,
    get_base_fire_ratings,
    calculate_area_increase,
    SeparationInput,
    occupancy_separation_hours,
)


def test_fire_rating_type_i_a() -> None:
    """Test Type I-A construction fire ratings."""
    ratings = get_base_fire_ratings("I-A")
    assert ratings["frame"] == 3
    assert ratings["walls"] == 3
    assert ratings["floor"] == 2
    assert ratings["roof"] == 1.5


def test_fire_rating_type_i_b() -> None:
    """Test Type I-B construction fire ratings."""
    ratings = get_base_fire_ratings("I-B")
    assert ratings["frame"] == 2
    assert ratings["walls"] == 2
    assert ratings["floor"] == 2
    assert ratings["roof"] == 1


def test_fire_rating_type_ii_a() -> None:
    """Test Type II-A construction fire ratings."""
    ratings = get_base_fire_ratings("II-A")
    assert ratings["frame"] == 1
    assert ratings["walls"] == 1
    assert ratings["floor"] == 1
    assert ratings["roof"] == 1


def test_fire_rating_type_ii_b() -> None:
    """Test Type II-B construction fire ratings."""
    ratings = get_base_fire_ratings("II-B")
    assert ratings["frame"] == 0
    assert ratings["walls"] == 0
    assert ratings["floor"] == 0
    assert ratings["roof"] == 0


def test_fire_rating_type_iii_a() -> None:
    """Test Type III-A construction fire ratings."""
    ratings = get_base_fire_ratings("III-A")
    assert ratings["frame"] == 1
    assert ratings["walls"] == 2
    assert ratings["floor"] == 1
    assert ratings["roof"] == 1


def test_fire_rating_type_iii_b() -> None:
    """Test Type III-B construction fire ratings."""
    ratings = get_base_fire_ratings("III-B")
    assert ratings["frame"] == 0
    assert ratings["walls"] == 2
    assert ratings["floor"] == 0
    assert ratings["roof"] == 0


def test_fire_rating_type_iv_ht() -> None:
    """Test Type IV-HT (Heavy Timber) construction fire ratings."""
    ratings = get_base_fire_ratings("IV-HT")
    assert ratings["frame"] == 1
    assert ratings["walls"] == 2
    assert ratings["floor"] == 1
    assert ratings["roof"] == 1


def test_fire_rating_type_v_a() -> None:
    """Test Type V-A construction fire ratings."""
    ratings = get_base_fire_ratings("V-A")
    assert ratings["frame"] == 1
    assert ratings["walls"] == 1
    assert ratings["floor"] == 1
    assert ratings["roof"] == 1


def test_fire_rating_type_v_b() -> None:
    """Test Type V-B construction fire ratings."""
    ratings = get_base_fire_ratings("V-B")
    assert ratings["frame"] == 0
    assert ratings["walls"] == 0
    assert ratings["floor"] == 0
    assert ratings["roof"] == 0


def test_calculate_area_increase_sprinklered() -> None:
    """Test area increase factor for sprinklered building."""
    factor = calculate_area_increase(sprinklered=True)
    assert factor == 3.0


def test_calculate_area_increase_unsprinklered() -> None:
    """Test area increase factor for unsprinklered building."""
    factor = calculate_area_increase(sprinklered=False)
    assert factor == 1.0


def test_fire_rating_requirements_type_i_a_sprinklered() -> None:
    """Test complete fire rating requirements for Type I-A sprinklered."""
    inp = FireRatingInput(
        construction_type="I-A", occupancy_group="B", stories=10, sprinklered=True
    )
    result = fire_rating_requirements(inp)

    assert result.exterior_walls_hours == 3.0
    assert result.structural_frame_hours == 3.0
    assert result.floor_hours == 2.0
    assert result.roof_hours == 1.5
    assert result.allowable_area_increase_factor == 3.0


def test_fire_rating_requirements_type_v_b_unsprinklered() -> None:
    """Test complete fire rating requirements for Type V-B unsprinklered."""
    inp = FireRatingInput(
        construction_type="V-B", occupancy_group="R", stories=2, sprinklered=False
    )
    result = fire_rating_requirements(inp)

    assert result.exterior_walls_hours == 0.0
    assert result.structural_frame_hours == 0.0
    assert result.floor_hours == 0.0
    assert result.roof_hours == 0.0
    assert result.allowable_area_increase_factor == 1.0


def test_fire_rating_requirements_type_ii_a_sprinklered() -> None:
    """Test fire rating requirements for Type II-A sprinklered."""
    inp = FireRatingInput(
        construction_type="II-A", occupancy_group="M", stories=3, sprinklered=True
    )
    result = fire_rating_requirements(inp)

    assert result.exterior_walls_hours == 1.0
    assert result.structural_frame_hours == 1.0
    assert result.floor_hours == 1.0
    assert result.roof_hours == 1.0
    assert result.allowable_area_increase_factor == 3.0


def test_occupancy_separation_hazardous_unsprinklered() -> None:
    """Test separation requirements for hazardous occupancy unsprinklered."""
    inp = SeparationInput(occupancy_a="H", occupancy_b="B", sprinklered=False)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 3.0
    assert result.requires_separation is True


def test_occupancy_separation_hazardous_sprinklered() -> None:
    """Test separation requirements for hazardous occupancy sprinklered."""
    inp = SeparationInput(occupancy_a="B", occupancy_b="H", sprinklered=True)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 2.0
    assert result.requires_separation is True


def test_occupancy_separation_institutional_unsprinklered() -> None:
    """Test separation requirements for institutional occupancy unsprinklered."""
    inp = SeparationInput(occupancy_a="I", occupancy_b="B", sprinklered=False)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 2.0
    assert result.requires_separation is True


def test_occupancy_separation_institutional_sprinklered() -> None:
    """Test separation requirements for institutional occupancy sprinklered."""
    inp = SeparationInput(occupancy_a="I", occupancy_b="M", sprinklered=True)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 1.0
    assert result.requires_separation is True


def test_occupancy_separation_similar_b_m_s() -> None:
    """Test no separation required for similar occupancies B/M/S."""
    inp = SeparationInput(occupancy_a="B", occupancy_b="M", sprinklered=False)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 0.0
    assert result.requires_separation is False


def test_occupancy_separation_similar_r_e() -> None:
    """Test no separation required for similar occupancies R/E."""
    inp = SeparationInput(occupancy_a="R", occupancy_b="E", sprinklered=True)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 0.0
    assert result.requires_separation is False


def test_occupancy_separation_similar_f_s() -> None:
    """Test no separation required for similar occupancies F/S."""
    inp = SeparationInput(occupancy_a="F", occupancy_b="S", sprinklered=False)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 0.0
    assert result.requires_separation is False


def test_occupancy_separation_default_unsprinklered() -> None:
    """Test default separation for dissimilar occupancies unsprinklered."""
    inp = SeparationInput(occupancy_a="A", occupancy_b="B", sprinklered=False)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 2.0
    assert result.requires_separation is True


def test_occupancy_separation_default_sprinklered() -> None:
    """Test default separation for dissimilar occupancies sprinklered."""
    inp = SeparationInput(occupancy_a="A", occupancy_b="U", sprinklered=True)
    result = occupancy_separation_hours(inp)

    assert result.required_hours == 1.0
    assert result.requires_separation is True
