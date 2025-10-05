from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.theme import Theme

from .states import list_states, get_state
from .occupancy import OccupantLoadInput, occupant_load
from .egress import EgressCapacityInput, required_widths, TravelDistanceInput, travel_distance_check
from .hydraulics import HazenWilliamsInput, hazen_williams
from .sprinkler import AreaDensityInput, area_density_demand
from .standpipe import StandpipeDemandInput, standpipe_pump_head
from .hazmat import MAQItem, maq_check
from .reports import write_life_safety_template

app = typer.Typer(help="OpenGov-FireCodes: Fire protection and life safety toolkit (IN/OH/CA).")
console = Console(theme=Theme({"info": "cyan", "error": "red", "success": "green"}))


@app.command("list-states")
def cmd_list_states() -> None:
    profiles = list_states()
    lines = [f"{p.code}: {p.name} — {p.adopts}. Agencies: {', '.join(p.agencies)}. {p.notes}" for p in profiles]
    console.print(Panel("\n".join(lines), title="Supported States"))


@app.command("occupancy-load")
def cmd_occupancy_load(
    area_ft2: float = typer.Option(..., "--area", help="Floor area (ft^2)."),
    load_factor: float = typer.Option(..., "--lf", help="Load factor (ft^2/person)."),
) -> None:
    ol = occupant_load(OccupantLoadInput(area_ft2=area_ft2, load_factor_ft2_per_person=load_factor))
    console.print(Panel(f"Occupant load = {ol} persons", title="Occupancy"))


@app.command("egress-check")
def cmd_egress_check(
    occupants: int = typer.Option(..., "--occ", help="Occupant load (persons)."),
    sprinklered: bool = typer.Option(True, "--sprinklered/--unsprinklered", help="Sprinkler status."),
    stairs_width_in: float = typer.Option(None, "--stairs", help="Provided aggregate stair width (in)."),
    other_width_in: float = typer.Option(None, "--other", help="Provided aggregate other egress width (in)."),
) -> None:
    res = required_widths(EgressCapacityInput(occupants=occupants, sprinklered=sprinklered))
    msg = [
        f"Min exits: {res.min_exits}",
        f"Required stairs width: {res.stair_width_in:.1f} in",
        f"Required other egress width: {res.other_width_in:.1f} in",
    ]
    if stairs_width_in is not None:
        msg.append(f"Stairs provided: {stairs_width_in:.1f} in -> {'OK' if stairs_width_in >= res.stair_width_in else 'NOT OK'}")
    if other_width_in is not None:
        msg.append(f"Other egress provided: {other_width_in:.1f} in -> {'OK' if other_width_in >= res.other_width_in else 'NOT OK'}")
    console.print(Panel("\n".join(msg), title="Egress"))


@app.command("travel-distance")
def cmd_travel_distance(
    occupancy_group: str = typer.Option("B", "--group", help="Occupancy group (informational)."),
    sprinklered: bool = typer.Option(True, "--sprinklered/--unsprinklered"),
    measured_ft: float = typer.Option(..., "--measured", help="Measured travel distance (ft)."),
) -> None:
    res = travel_distance_check(TravelDistanceInput(occupancy_group=occupancy_group, sprinklered=sprinklered, measured_travel_ft=measured_ft))
    console.print(Panel(f"Allowed: {res.allowed_ft:.0f} ft\nMeasured: {measured_ft:.0f} ft\nResult: {'COMPLIANT' if res.compliant else 'NON-COMPLIANT'}", title="Travel Distance"))


@app.command("hw-friction")
def cmd_hw_friction(
    Q_gpm: float = typer.Option(..., "--Q", help="Flow (gpm)."),
    C: float = typer.Option(120.0, "--C", help="Hazen–Williams C factor."),
    d_in: float = typer.Option(..., "--d", help="Pipe inside diameter (in)."),
    L_ft: float = typer.Option(..., "--L", help="Pipe length (ft)."),
) -> None:
    res = hazen_williams(HazenWilliamsInput(Q_gpm=Q_gpm, C=C, d_in=d_in, L_ft=L_ft))
    console.print(Panel(f"Head loss: {res.head_loss_ft:.2f} ft\nPressure loss: {res.pressure_loss_psi:.2f} psi", title="Hazen–Williams"))


@app.command("sprinkler-demand")
def cmd_sprinkler_demand(
    density: float = typer.Option(..., "--density", help="gpm/ft^2"),
    area: float = typer.Option(..., "--area", help="Remote area (ft^2)"),
    hose: float = typer.Option(250.0, "--hose", help="Hose allowance (gpm)"),
) -> None:
    res = area_density_demand(AreaDensityInput(density_gpm_per_ft2=density, area_ft2=area, hose_allowance_gpm=hose))
    console.print(Panel(f"Demand flow = {res.demand_flow_gpm:.1f} gpm", title="Sprinkler Area–Density"))


@app.command("standpipe-head")
def cmd_standpipe_head(
    n_standpipes: int = typer.Option(..., "--n", help="Number of standpipes."),
    elevation_gain_ft: float = typer.Option(..., "--elev", help="Elevation gain to outlet (ft)."),
    friction_loss_psi: float = typer.Option(0.0, "--fric", help="Total friction loss to outlet (psi)."),
    supply_psi: float = typer.Option(0.0, "--supply", help="Available supply at base (psi)."),
) -> None:
    res = standpipe_pump_head(StandpipeDemandInput(number_of_standpipes=n_standpipes, elevation_gain_ft=elevation_gain_ft, friction_loss_psi=friction_loss_psi, supply_psi=supply_psi))
    console.print(Panel(f"Flow demand = {res.flow_gpm:.0f} gpm\nRequired discharge ≈ {res.required_pump_discharge_psi:.1f} psi (to achieve 100 psi at outlet)", title="Standpipe"))


@app.command("maq-check")
def cmd_maq_check(
    materials: str = typer.Option(..., "--items", help="Comma-separated items 'name:qty:maq[:spr_mult][:ca_mult]'"),
) -> None:
    items = []
    for token in materials.split(","):
        parts = [p.strip() for p in token.split(":")]
        if len(parts) < 3:
            raise typer.BadParameter("Format each item as 'name:qty:maq[:spr_mult][:ca_mult]'.")
        name, qty, maq = parts[:3]
        spr = float(parts[3]) if len(parts) >= 4 else 1.0
        ca = float(parts[4]) if len(parts) >= 5 else 1.0
        items.append(MAQItem(material=name, quantity=float(qty), maq_base=float(maq), sprinkler_multiplier=spr, control_area_multiplier=ca))
    summary = maq_check(items)
    lines = [f"{it.material}: ratio={it.ratio():.2f}, adjusted MAQ={it.adjusted_maq():.1f}" for it in items]
    lines.append(f"Exceeds: {', '.join(summary.exceeds) if summary.exceeds else '(none)'}")
    console.print(Panel("\n".join(lines), title="MAQ Check"))


@app.command("report-template")
def cmd_report_template(out: Path = typer.Option(Path("life_safety_template.csv"), "--out")) -> None:
    write_life_safety_template(out)
    console.print(Panel(f"Wrote life safety template to {out}", title="Reports"))


if __name__ == "__main__":
    app()
