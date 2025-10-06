from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.theme import Theme

from .states import list_states
from .occupancy import OccupantLoadInput, occupant_load
from .egress import EgressCapacityInput, required_widths, TravelDistanceInput, travel_distance_check
from .hydraulics import HazenWilliamsInput, hazen_williams
from .sprinkler import AreaDensityInput, area_density_demand
from .standpipe import StandpipeDemandInput, standpipe_pump_head
from .hazmat import MAQItem, maq_check
from .reports import write_life_safety_template
from .fire_alarm import (
    AreaCoverageInput,
    calculate_device_coverage,
    BatteryBackupInput,
    calculate_battery_backup,
)
from .fire_rating import FireRatingInput, fire_rating_requirements
from .fire_pump import FirePumpInput, calculate_fire_pump_performance
from .water_supply import analyze_water_supply, StorageTankInput, size_storage_tank
from .smoke_control import (
    StairwellPressuralizationInput,
    calculate_stairwell_pressurization,
    AtriumSmokeControlInput,
    calculate_atrium_smoke_exhaust,
)

app = typer.Typer(help="OpenGov-FireCodes: Fire protection and life safety toolkit (IN/OH/CA).")
console = Console(theme=Theme({"info": "cyan", "error": "red", "success": "green"}))


@app.command("list-states")
def cmd_list_states() -> None:
    profiles = list_states()
    lines = [
        f"{p.code}: {p.name} — {p.adopts}. Agencies: {', '.join(p.agencies)}. {p.notes}"
        for p in profiles
    ]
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
    sprinklered: bool = typer.Option(
        True, "--sprinklered/--unsprinklered", help="Sprinkler status."
    ),
    stairs_width_in: float = typer.Option(
        None, "--stairs", help="Provided aggregate stair width (in)."
    ),
    other_width_in: float = typer.Option(
        None, "--other", help="Provided aggregate other egress width (in)."
    ),
) -> None:
    res = required_widths(EgressCapacityInput(occupants=occupants, sprinklered=sprinklered))
    msg = [
        f"Min exits: {res.min_exits}",
        f"Required stairs width: {res.stair_width_in:.1f} in",
        f"Required other egress width: {res.other_width_in:.1f} in",
    ]
    if stairs_width_in is not None:
        msg.append(
            f"Stairs provided: {stairs_width_in:.1f} in -> {'OK' if stairs_width_in >= res.stair_width_in else 'NOT OK'}"
        )
    if other_width_in is not None:
        msg.append(
            f"Other egress provided: {other_width_in:.1f} in -> {'OK' if other_width_in >= res.other_width_in else 'NOT OK'}"
        )
    console.print(Panel("\n".join(msg), title="Egress"))


@app.command("travel-distance")
def cmd_travel_distance(
    occupancy_group: str = typer.Option("B", "--group", help="Occupancy group (informational)."),
    sprinklered: bool = typer.Option(True, "--sprinklered/--unsprinklered"),
    measured_ft: float = typer.Option(..., "--measured", help="Measured travel distance (ft)."),
) -> None:
    res = travel_distance_check(
        TravelDistanceInput(
            occupancy_group=occupancy_group, sprinklered=sprinklered, measured_travel_ft=measured_ft
        )
    )
    console.print(
        Panel(
            f"Allowed: {res.allowed_ft:.0f} ft\nMeasured: {measured_ft:.0f} ft\nResult: {'COMPLIANT' if res.compliant else 'NON-COMPLIANT'}",
            title="Travel Distance",
        )
    )


@app.command("hw-friction")
def cmd_hw_friction(
    Q_gpm: float = typer.Option(..., "--Q", help="Flow (gpm)."),
    C: float = typer.Option(120.0, "--C", help="Hazen–Williams C factor."),
    d_in: float = typer.Option(..., "--d", help="Pipe inside diameter (in)."),
    L_ft: float = typer.Option(..., "--L", help="Pipe length (ft)."),
) -> None:
    res = hazen_williams(HazenWilliamsInput(Q_gpm=Q_gpm, C=C, d_in=d_in, L_ft=L_ft))
    console.print(
        Panel(
            f"Head loss: {res.head_loss_ft:.2f} ft\nPressure loss: {res.pressure_loss_psi:.2f} psi",
            title="Hazen–Williams",
        )
    )


@app.command("sprinkler-demand")
def cmd_sprinkler_demand(
    density: float = typer.Option(..., "--density", help="gpm/ft^2"),
    area: float = typer.Option(..., "--area", help="Remote area (ft^2)"),
    hose: float = typer.Option(250.0, "--hose", help="Hose allowance (gpm)"),
) -> None:
    res = area_density_demand(
        AreaDensityInput(density_gpm_per_ft2=density, area_ft2=area, hose_allowance_gpm=hose)
    )
    console.print(
        Panel(f"Demand flow = {res.demand_flow_gpm:.1f} gpm", title="Sprinkler Area–Density")
    )


@app.command("standpipe-head")
def cmd_standpipe_head(
    n_standpipes: int = typer.Option(..., "--n", help="Number of standpipes."),
    elevation_gain_ft: float = typer.Option(..., "--elev", help="Elevation gain to outlet (ft)."),
    friction_loss_psi: float = typer.Option(
        0.0, "--fric", help="Total friction loss to outlet (psi)."
    ),
    supply_psi: float = typer.Option(0.0, "--supply", help="Available supply at base (psi)."),
) -> None:
    res = standpipe_pump_head(
        StandpipeDemandInput(
            number_of_standpipes=n_standpipes,
            elevation_gain_ft=elevation_gain_ft,
            friction_loss_psi=friction_loss_psi,
            supply_psi=supply_psi,
        )
    )
    console.print(
        Panel(
            f"Flow demand = {res.flow_gpm:.0f} gpm\nRequired discharge ≈ {res.required_pump_discharge_psi:.1f} psi (to achieve 100 psi at outlet)",
            title="Standpipe",
        )
    )


@app.command("maq-check")
def cmd_maq_check(
    materials: str = typer.Option(
        ..., "--items", help="Comma-separated items 'name:qty:maq[:spr_mult][:ca_mult]'"
    ),
) -> None:
    items = []
    for token in materials.split(","):
        parts = [p.strip() for p in token.split(":")]
        if len(parts) < 3:
            raise typer.BadParameter("Format each item as 'name:qty:maq[:spr_mult][:ca_mult]'.")
        name, qty, maq = parts[:3]
        spr = float(parts[3]) if len(parts) >= 4 else 1.0
        ca = float(parts[4]) if len(parts) >= 5 else 1.0
        items.append(
            MAQItem(
                material=name,
                quantity=float(qty),
                maq_base=float(maq),
                sprinkler_multiplier=spr,
                control_area_multiplier=ca,
            )
        )
    summary = maq_check(items)
    lines = [
        f"{it.material}: ratio={it.ratio():.2f}, adjusted MAQ={it.adjusted_maq():.1f}"
        for it in items
    ]
    lines.append(f"Exceeds: {', '.join(summary.exceeds) if summary.exceeds else '(none)'}")
    console.print(Panel("\n".join(lines), title="MAQ Check"))


@app.command("report-template")
def cmd_report_template(
    out: Path = typer.Option(Path("life_safety_template.csv"), "--out"),
) -> None:
    write_life_safety_template(out)
    console.print(Panel(f"Wrote life safety template to {out}", title="Reports"))


@app.command("fire-alarm-coverage")
def cmd_fire_alarm_coverage(
    area_ft2: float = typer.Option(..., "--area", help="Area (ft^2)"),
    ceiling_height: float = typer.Option(10.0, "--height", help="Ceiling height (ft)"),
    device_type: str = typer.Option(
        "smoke", "--type", help="Device type: smoke, heat, strobe, horn_strobe"
    ),
    smooth: bool = typer.Option(True, "--smooth/--beamed", help="Ceiling type"),
) -> None:
    res = calculate_device_coverage(
        AreaCoverageInput(
            area_ft2=area_ft2,
            ceiling_height_ft=ceiling_height,
            device_type=device_type,  # type: ignore
            smooth_ceiling=smooth,
        )
    )
    console.print(
        Panel(
            f"Max spacing: {res.max_spacing_ft:.0f} ft\n"
            f"Min devices: {res.min_devices}\n"
            f"Coverage/device: {res.coverage_area_per_device_ft2:.0f} ft²",
            title="Fire Alarm Device Coverage",
        )
    )


@app.command("battery-backup")
def cmd_battery_backup(
    standby_ma: float = typer.Option(..., "--standby", help="Standby current (mA)"),
    alarm_ma: float = typer.Option(..., "--alarm", help="Alarm current (mA)"),
    standby_hours: float = typer.Option(24.0, "--hours", help="Standby duration (hours)"),
) -> None:
    res = calculate_battery_backup(
        BatteryBackupInput(
            total_standby_current_ma=standby_ma,
            total_alarm_current_ma=alarm_ma,
            standby_hours=standby_hours,
        )
    )
    console.print(
        Panel(
            f"Required: {res.required_amp_hours:.2f} Ah\n"
            f"Recommended (w/20% safety): {res.recommended_amp_hours:.2f} Ah",
            title="Fire Alarm Battery Backup",
        )
    )


@app.command("fire-rating")
def cmd_fire_rating(
    construction: str = typer.Option(
        ..., "--type", help="Construction type (e.g., I-A, II-B, V-A)"
    ),
    occupancy: str = typer.Option("B", "--occ", help="Occupancy group"),
    stories: int = typer.Option(1, "--stories", help="Number of stories"),
    sprinklered: bool = typer.Option(True, "--sprinklered/--unsprinklered"),
) -> None:
    res = fire_rating_requirements(
        FireRatingInput(
            construction_type=construction,  # type: ignore
            occupancy_group=occupancy,  # type: ignore
            stories=stories,
            sprinklered=sprinklered,
        )
    )
    console.print(
        Panel(
            f"Exterior walls: {res.exterior_walls_hours} hr\n"
            f"Structural frame: {res.structural_frame_hours} hr\n"
            f"Floor assembly: {res.floor_hours} hr\n"
            f"Roof assembly: {res.roof_hours} hr\n"
            f"Area increase factor: {res.allowable_area_increase_factor}x",
            title="Fire Rating Requirements",
        )
    )


@app.command("fire-pump")
def cmd_fire_pump(
    flow: float = typer.Option(..., "--flow", help="Rated flow (gpm)"),
    pressure: float = typer.Option(..., "--pressure", help="Rated pressure (psi)"),
    suction: float = typer.Option(0.0, "--suction", help="Suction pressure (psi)"),
    pump_type: str = typer.Option("horizontal_split_case", "--type", help="Pump type"),
    elevation: float = typer.Option(0.0, "--elev", help="Elevation gain (ft)"),
) -> None:
    res = calculate_fire_pump_performance(
        FirePumpInput(
            rated_flow_gpm=flow,
            rated_pressure_psi=pressure,
            suction_pressure_psi=suction,
            pump_type=pump_type,  # type: ignore
            elevation_ft=elevation,
        )
    )
    console.print(
        Panel(
            f"Net pressure: {res.net_pressure_psi:.1f} psi\n"
            f"Churn pressure: {res.churn_pressure_psi:.1f} psi\n"
            f"Max flow @ 65%: {res.max_flow_at_65pct_psi:.0f} gpm\n"
            f"BHP at rated: {res.bhp_at_rated:.1f}\n"
            f"Motor HP required: {res.motor_hp_required:.1f}",
            title="Fire Pump Performance",
        )
    )


@app.command("water-supply")
def cmd_water_supply(
    static: float = typer.Option(..., "--static", help="Static pressure (psi)"),
    residual: float = typer.Option(..., "--residual", help="Residual pressure (psi)"),
    residual_flow: float = typer.Option(..., "--res-flow", help="Flow at residual (gpm)"),
    demand_flow: float = typer.Option(..., "--demand-flow", help="System demand flow (gpm)"),
    demand_pressure: float = typer.Option(..., "--demand-psi", help="System demand pressure (psi)"),
) -> None:
    res = analyze_water_supply(static, residual, residual_flow, demand_flow, demand_pressure)
    status = "✓ ADEQUATE" if res.adequate else "✗ INADEQUATE"
    console.print(
        Panel(
            f"Status: {status}\n"
            f"Available margin: {res.available_margin_psi:+.1f} psi\n"
            f"Operating point: {res.operating_point_gpm:.0f} gpm @ {res.operating_point_psi:.1f} psi",
            title="Water Supply Analysis",
        )
    )


@app.command("storage-tank")
def cmd_storage_tank(
    sprinkler_gpm: float = typer.Option(..., "--sprinkler-flow", help="Sprinkler demand (gpm)"),
    sprinkler_min: float = typer.Option(60.0, "--sprinkler-min", help="Sprinkler duration (min)"),
    standpipe_gpm: float = typer.Option(0.0, "--standpipe-flow", help="Standpipe demand (gpm)"),
    standpipe_min: float = typer.Option(30.0, "--standpipe-min", help="Standpipe duration (min)"),
) -> None:
    res = size_storage_tank(
        StorageTankInput(
            sprinkler_demand_gpm=sprinkler_gpm,
            sprinkler_duration_min=sprinkler_min,
            standpipe_demand_gpm=standpipe_gpm,
            standpipe_duration_min=standpipe_min,
        )
    )
    console.print(
        Panel(
            f"Sprinkler storage: {res.sprinkler_storage_gallons:,.0f} gal\n"
            f"Standpipe storage: {res.standpipe_storage_gallons:,.0f} gal\n"
            f"Total required: {res.total_storage_gallons:,.0f} gal\n"
            f"Recommended tank: {res.recommended_tank_size_gallons:,.0f} gal",
            title="Storage Tank Sizing",
        )
    )


@app.command("stairwell-pressurization")
def cmd_stairwell_pressurization(
    volume: float = typer.Option(..., "--volume", help="Stairwell volume (ft³)"),
    doors: int = typer.Option(..., "--doors", help="Number of doors"),
    target_pressure: float = typer.Option(0.10, "--pressure", help="Target pressure diff (in wc)"),
) -> None:
    res = calculate_stairwell_pressurization(
        StairwellPressuralizationInput(
            stairwell_volume_ft3=volume,
            number_of_doors=doors,
            target_pressure_diff_inwc=target_pressure,
        )
    )
    console.print(
        Panel(
            f"Required CFM: {res.required_cfm:.0f}\n"
            f"Fan pressure: {res.fan_pressure_inwc:.2f} in wc\n"
            f"Door opening force: {res.door_opening_force_lbf:.1f} lbf",
            title="Stairwell Pressurization",
        )
    )


@app.command("atrium-smoke-control")
def cmd_atrium_smoke_control(
    area: float = typer.Option(..., "--area", help="Atrium area (ft²)"),
    height: float = typer.Option(..., "--height", help="Atrium height (ft)"),
    fire_size: float = typer.Option(5000.0, "--fire-kw", help="Design fire size (kW)"),
) -> None:
    res = calculate_atrium_smoke_exhaust(
        AtriumSmokeControlInput(
            atrium_area_ft2=area, atrium_height_ft=height, plume_fire_size_kw=fire_size
        )
    )
    console.print(
        Panel(
            f"Exhaust rate: {res.exhaust_cfm:,.0f} CFM\n"
            f"Clear height: {res.clear_height_ft:.1f} ft\n"
            f"Smoke layer depth: {res.smoke_layer_depth_ft:.1f} ft",
            title="Atrium Smoke Control",
        )
    )


if __name__ == "__main__":
    app()
