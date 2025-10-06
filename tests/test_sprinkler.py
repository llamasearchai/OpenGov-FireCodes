from __future__ import annotations

from open_gov_firecodes.sprinkler import area_density_demand, AreaDensityInput


def test_area_density_calc() -> None:
    # 0.15 gpm/ft^2 over 3000 ft^2 + 250 hose = 700 gpm
    res = area_density_demand(
        AreaDensityInput(density_gpm_per_ft2=0.15, area_ft2=3000.0, hose_allowance_gpm=250.0)
    )
    assert abs(res.demand_flow_gpm - 700.0) < 1e-6
