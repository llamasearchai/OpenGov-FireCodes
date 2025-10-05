from __future__ import annotations

from dataclasses import dataclass
from typing import List, Literal

DeviceType = Literal["smoke", "heat", "manual", "speaker", "strobe", "horn_strobe"]

@dataclass(frozen=True)
class AreaCoverageInput:
    """Calculate device coverage based on NFPA 72 spacing requirements."""
    area_ft2: float
    ceiling_height_ft: float
    device_type: DeviceType
    smooth_ceiling: bool = True

@dataclass(frozen=True)
class AreaCoverageResult:
    max_spacing_ft: float
    min_devices: int
    coverage_area_per_device_ft2: float

def smoke_detector_spacing(ceiling_height_ft: float, smooth_ceiling: bool) -> float:
    """
    NFPA 72 smoke detector spacing (screening defaults).
    Smooth ceiling: 30 ft spacing, Beamed: 25 ft spacing.
    """
    if ceiling_height_ft > 30:
        # High ceiling reduction applies
        return 20.0 if smooth_ceiling else 15.0
    return 30.0 if smooth_ceiling else 25.0

def heat_detector_spacing(ceiling_height_ft: float) -> float:
    """NFPA 72 heat detector spacing (typical)."""
    if ceiling_height_ft > 30:
        return 25.0
    return 50.0  # Common for standard height

def notification_appliance_spacing(device_type: DeviceType) -> float:
    """Visual/audible notification appliance spacing."""
    if device_type in ["strobe", "horn_strobe"]:
        return 100.0  # Typical for public mode
    return 200.0  # Speaker/horn coverage

def calculate_device_coverage(inp: AreaCoverageInput) -> AreaCoverageResult:
    """Calculate minimum devices needed for area coverage."""
    if inp.device_type == "smoke":
        spacing = smoke_detector_spacing(inp.ceiling_height_ft, inp.smooth_ceiling)
    elif inp.device_type == "heat":
        spacing = heat_detector_spacing(inp.ceiling_height_ft)
    else:
        spacing = notification_appliance_spacing(inp.device_type)
    
    coverage_per_device = spacing * spacing
    min_devices = max(1, int((inp.area_ft2 / coverage_per_device) + 0.5))
    
    return AreaCoverageResult(
        max_spacing_ft=spacing,
        min_devices=min_devices,
        coverage_area_per_device_ft2=coverage_per_device
    )

@dataclass(frozen=True)
class BatteryBackupInput:
    """Calculate fire alarm battery backup requirements."""
    total_standby_current_ma: float
    total_alarm_current_ma: float
    standby_hours: float = 24.0
    alarm_minutes: float = 5.0

@dataclass(frozen=True)
class BatteryBackupResult:
    required_amp_hours: float
    recommended_amp_hours: float

def calculate_battery_backup(inp: BatteryBackupInput) -> BatteryBackupResult:
    """
    NFPA 72 battery calculation: 24hr standby + 5min alarm.
    Result in amp-hours with 20% safety factor.
    """
    standby_ah = (inp.total_standby_current_ma / 1000.0) * inp.standby_hours
    alarm_ah = (inp.total_alarm_current_ma / 1000.0) * (inp.alarm_minutes / 60.0)
    required = standby_ah + alarm_ah
    recommended = required * 1.20  # 20% safety factor
    
    return BatteryBackupResult(
        required_amp_hours=required,
        recommended_amp_hours=recommended
    )
