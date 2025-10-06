from __future__ import annotations

from open_gov_firecodes.hazmat import MAQItem, maq_check


def test_maq_exceedance() -> None:
    items = [
        MAQItem(
            material="Class IB Flammable Liquid",
            quantity=120.0,
            maq_base=120.0,
            sprinkler_multiplier=2.0,
            control_area_multiplier=1.0,
        ),  # adjusted 240 -> ratio 0.5
        MAQItem(
            material="Corrosive",
            quantity=600.0,
            maq_base=500.0,
            sprinkler_multiplier=1.0,
            control_area_multiplier=1.0,
        ),  # ratio 1.2
    ]
    summary = maq_check(items)
    assert "Corrosive" in summary.exceeds
    assert "Class IB Flammable Liquid" not in summary.exceeds
