from __future__ import annotations

from open_gov_firecodes.hydraulics import hazen_williams, HazenWilliamsInput


def test_hazen_williams_reasonable() -> None:
    # 500 gpm, C=120, d=4 in, L=200 ft
    res = hazen_williams(HazenWilliamsInput(Q_gpm=500.0, C=120.0, d_in=4.0, L_ft=200.0))
    assert res.head_loss_ft > 0
    assert res.pressure_loss_psi > 0
