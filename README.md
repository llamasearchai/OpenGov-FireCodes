<div align="center">

# 🔥 OpenGov-FireCodes

### Professional Fire Protection & Life Safety Engineering Toolkit

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-15%20passed-green.svg)](tests/)

*A comprehensive, terminal-first engineering toolkit for screening-level fire protection analyses and code compliance documentation, with specialized support for California, Indiana, and Ohio jurisdictions.*

[Features](#-features) •
[Installation](#-installation) •
[Quick Start](#-quick-start) •
[Documentation](#-documentation) •
[Examples](#-usage-examples)

</div>

---

## 📋 Overview

**OpenGov-FireCodes** is a professional-grade command-line toolkit designed for fire protection engineers, code consultants, and building safety professionals. It provides rapid screening-level calculations aligned with current IBC/IFC, NFPA standards, and state-specific amendments for California, Indiana, and Ohio.

### 🎯 Core Capabilities

| **Module** | **Functionality** | **Standards** |
|------------|-------------------|---------------|
| 🏢 **Occupancy & Egress** | Occupant load calculations, minimum exits, egress capacity, travel distance verification | IBC Ch. 10, IFC Ch. 10 |
| 💧 **Hydraulic Analysis** | Hazen–Williams friction loss, pipe sizing, pressure calculations | NFPA 13, 14, 20 |
| 🚿 **Sprinkler Systems** | Area-density demand, design area calculations, hose stream allowances | NFPA 13 |
| 🚰 **Standpipe Systems** | Class I/II/III demand calculations, pump discharge head, riser sizing | NFPA 14 |
| ⚡ **Fire Pumps** | Performance curves, BHP/motor sizing, churn pressure, jockey pump design | NFPA 20 |
| 🌊 **Water Supply** | Supply vs. demand analysis, adequacy verification, storage tank sizing | NFPA 22, IFC App B |
| 🔔 **Fire Alarm Systems** | Device coverage (smoke, heat, notification), battery backup calculations | NFPA 72 |
| 🏗️ **Fire Resistance** | Construction type ratings, occupancy separation requirements | IBC Tables 601-602, 508.4 |
| 💨 **Smoke Control** | Stairwell pressurization, atrium exhaust, smoke layer management | NFPA 92, IBC 909 |
| ☣️ **Hazardous Materials** | MAQ verification, control area calculations, exemption tracking | IFC Ch. 50, CFC |
| 📊 **Reporting** | CSV templates, state-specific profiles, documentation scaffolding | — |

### ⚖️ Jurisdictional Support

- **California (CA)**: CBC/CFC with OSFM amendments, WUI provisions, DSA/HCAI requirements
- **Indiana (IN)**: Indiana Building/Fire Codes, IDHS State Fire Marshal regulations
- **Ohio (OH)**: Ohio Board of Building Standards codes and amendments

---

## ⚠️ Professional Disclaimer

> **Important**: This software is an **engineering aid for screening-level calculations only**. It is **NOT** a substitute for:
> - Adopted building and fire codes (IBC, IFC, CBC, CFC, state amendments)
> - NFPA standards (13, 14, 20, 72, 92, etc.)
> - Professional engineering judgment and analysis
> - Authority Having Jurisdiction (AHJ) approval
> - Licensed design professional review
>
> **Always verify** all calculations against current adopted codes, conduct detailed analyses where required, and obtain AHJ approval before construction or installation.

---

## 🚀 Installation

### Prerequisites

- **Python 3.11+** required
- **[uv](https://docs.astral.sh/uv/)** package manager (recommended) or pip

### Option 1: Using uv (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/OpenGov-FireProtection.git
cd OpenGov-FireProtection

# Create virtual environment
uv venv -p 3.11

# Install dependencies
uv sync

# Verify installation
uv run pytest -v
```

### Option 2: Using pip

```bash
# Clone and navigate
git clone https://github.com/yourusername/OpenGov-FireProtection.git
cd OpenGov-FireProtection

# Create virtual environment
python3.11 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install in editable mode
pip install -e .

# Run tests
pytest -v
```

### Verify Installation

```bash
uv run opengov-firecodes --help
# Should display all 17 available commands
```

---

## 🎬 Quick Start

```bash
# List supported state profiles
uv run opengov-firecodes list-states

# Calculate occupant load for 5,000 ft² assembly space
uv run opengov-firecodes occupancy-load --area 5000 --lf 7

# Check egress requirements for 714 occupants
uv run opengov-firecodes egress-check --occ 714 --sprinklered

# Verify water supply adequacy
uv run opengov-firecodes water-supply \
  --static 80 --residual 60 --res-flow 1500 \
  --demand-flow 1000 --demand-psi 50

# Calculate fire pump requirements
uv run opengov-firecodes fire-pump \
  --flow 1000 --pressure 100 --type horizontal_split_case

# Size fire alarm battery
uv run opengov-firecodes battery-backup \
  --standby 500 --alarm 2000 --hours 24
```

---

## 📚 Usage Examples

### 🏢 Occupancy & Egress Analysis

#### Calculate Occupant Load
```bash
# Office space (load factor 100 ft²/person)
uv run opengov-firecodes occupancy-load --area 2000 --lf 100
# Output: Occupant load = 20 persons

# Restaurant dining (load factor 15 ft²/person)
uv run opengov-firecodes occupancy-load --area 3000 --lf 15
# Output: Occupant load = 200 persons
```

#### Verify Egress Capacity
```bash
# Check egress requirements for sprinklered building
uv run opengov-firecodes egress-check \
  --occ 200 --sprinklered \
  --stairs 50 --other 40

# Output shows:
# - Minimum exits required
# - Required stair width (0.20 in/person sprinklered)
# - Required egress width (0.15 in/person sprinklered)
# - Compliance check for provided widths
```

#### Travel Distance Verification
```bash
# Business occupancy, sprinklered
uv run opengov-firecodes travel-distance \
  --group B --sprinklered --measured 275

# Output: COMPLIANT (allowed 300 ft, measured 275 ft)
```

### 💧 Hydraulic Calculations

#### Hazen–Williams Friction Loss
```bash
# 4-inch pipe, 500 gpm, C=120, 200 ft length
uv run opengov-firecodes hw-friction \
  --Q 500 --C 120 --d 4 --L 200

# Output:
# Head loss: 18.45 ft
# Pressure loss: 7.99 psi
```

#### Sprinkler System Demand (Area-Density)
```bash
# Ordinary Hazard Group 2: 0.20 gpm/ft² over 1,500 ft²
uv run opengov-firecodes sprinkler-demand \
  --density 0.20 --area 1500 --hose 250

# Output: Demand flow = 550.0 gpm
# (300 gpm sprinkler + 250 gpm hose stream)
```

#### Standpipe Pump Discharge Head
```bash
# 3 standpipes, 150 ft elevation, 20 psi friction loss
uv run opengov-firecodes standpipe-head \
  --n 3 --elev 150 --fric 20 --supply 50

# Output:
# Flow demand = 1000 gpm (Class I: 500 + 250 × 2)
# Required discharge ≈ 135.0 psi (to achieve 100 psi at outlet)
```

### ⚡ Fire Pumps & Water Supply

#### Fire Pump Performance Analysis
```bash
# 1000 gpm @ 100 psi, horizontal split-case pump
uv run opengov-firecodes fire-pump \
  --flow 1000 --pressure 100 \
  --type horizontal_split_case \
  --suction 10 --elev 0

# Output:
# Net pressure: 100.0 psi
# Churn pressure: 120.0 psi (140% of rated)
# Max flow @ 65%: 1500 gpm (150% rated)
# BHP at rated: 68.6
# Motor HP required: 78.9 HP
```

#### Water Supply Adequacy Analysis
```bash
# Flow test results vs. system demand
uv run opengov-firecodes water-supply \
  --static 80 --residual 60 --res-flow 1500 \
  --demand-flow 1000 --demand-psi 50

# Output:
# Status: ✓ ADEQUATE
# Available margin: +20.6 psi
# Operating point: 1000 gpm @ 70.6 psi
```

#### Storage Tank Sizing
```bash
# Combined sprinkler and standpipe storage
uv run opengov-firecodes storage-tank \
  --sprinkler-flow 500 --sprinkler-min 60 \
  --standpipe-flow 500 --standpipe-min 30

# Output:
# Sprinkler storage: 30,000 gal
# Standpipe storage: 15,000 gal
# Total required: 45,000 gal
# Recommended tank: 50,000 gal (with 10% safety factor)
```

### 🔔 Fire Alarm Systems

#### Device Coverage Calculations
```bash
# Smoke detector spacing for 5,000 ft² area
uv run opengov-firecodes fire-alarm-coverage \
  --area 5000 --height 12 --type smoke --smooth

# Output:
# Max spacing: 30 ft (NFPA 72, smooth ceiling)
# Min devices: 6
# Coverage/device: 900 ft²

# Heat detector coverage
uv run opengov-firecodes fire-alarm-coverage \
  --area 10000 --height 15 --type heat

# Output:
# Max spacing: 50 ft
# Min devices: 4
# Coverage/device: 2,500 ft²

# Notification appliance (horn/strobe)
uv run opengov-firecodes fire-alarm-coverage \
  --area 8000 --height 10 --type horn_strobe

# Output:
# Max spacing: 100 ft (public mode)
# Min devices: 1
# Coverage/device: 10,000 ft²
```

#### Battery Backup Sizing
```bash
# NFPA 72: 24-hour standby + 5-minute alarm
uv run opengov-firecodes battery-backup \
  --standby 500 --alarm 2000 --hours 24

# Output:
# Required: 12.17 Ah
# Recommended (w/20% safety): 14.60 Ah
# → Specify 18 Ah battery minimum
```

### 🏗️ Fire Resistance & Construction

#### Fire Rating Requirements (IBC Table 601)
```bash
# Type I-A construction
uv run opengov-firecodes fire-rating \
  --type I-A --occ B --stories 5 --sprinklered

# Output:
# Exterior walls: 3 hr
# Structural frame: 3 hr
# Floor assembly: 2 hr
# Roof assembly: 1.5 hr
# Area increase factor: 3x (sprinklered)

# Type V-B construction
uv run opengov-firecodes fire-rating \
  --type V-B --occ R --stories 2 --unsprinklered

# Output:
# Exterior walls: 0 hr
# Structural frame: 0 hr
# Floor assembly: 0 hr
# Roof assembly: 0 hr
# Area increase factor: 1x
```

### 💨 Smoke Control Systems

#### Stairwell Pressurization (NFPA 92)
```bash
# Pressurized stairwell with 6 doors
uv run opengov-firecodes stairwell-pressurization \
  --volume 15000 --doors 6 --pressure 0.10

# Output:
# Required CFM: 3,247
# Fan pressure: 0.125 in wc (with duct losses)
# Door opening force: 10.9 lbf (≤30 lbf max)
```

#### Atrium Smoke Exhaust
```bash
# Large atrium with 5 MW design fire
uv run opengov-firecodes atrium-smoke-control \
  --area 5000 --height 60 --fire-kw 5000

# Output:
# Exhaust rate: 30,000 CFM
# Clear height: 40.0 ft (2/3 total height)
# Smoke layer depth: 20.0 ft (1/3 total height)
```

### ☣️ Hazardous Materials (IFC Chapter 50)

#### Maximum Allowable Quantity (MAQ) Verification
```bash
# Check MAQ compliance for multiple materials
uv run opengov-firecodes maq-check \
  --items "Class IB:120:120:2:1,Corrosive:600:500"

# Format: material:quantity:base_maq:sprinkler_mult:control_area_mult
# Output:
# Class IB Flammable Liquid: ratio=0.50, adjusted MAQ=240.0
#   (120 gal actual vs. 120 base × 2.0 sprinkler = 240 allowed)
# Corrosive: ratio=1.20, adjusted MAQ=500.0
#   (600 gal actual vs. 500 allowed → EXCEEDS)
# Exceeds: Corrosive
```

### 📊 Reporting & Documentation

#### Generate Life Safety Template
```bash
# Create CSV template for project documentation
uv run opengov-firecodes report-template --out project_report.csv

# Generates structured CSV with fields:
# - Project info, address, jurisdiction
# - Codes adopted, occupancy, construction type
# - Sprinkler status, area, occupant load
# - Egress requirements, standpipe, fire flow
# - Hazmat control areas, notes
```

#### View State Profiles
```bash
# Display CA/IN/OH code adoption details
uv run opengov-firecodes list-states

# Output includes:
# - Adopted code editions (CBC/CFC, Indiana, Ohio)
# - Regulatory agencies (OSFM, IDHS, OBBS)
# - State-specific amendments and notes
```

---

## 🗂️ Complete Command Reference

| **Command** | **Purpose** | **Key Options** |
|-------------|-------------|-----------------|
| `list-states` | Display CA/IN/OH state profiles | — |
| `occupancy-load` | Calculate occupant load | `--area`, `--lf` |
| `egress-check` | Verify egress capacity | `--occ`, `--sprinklered`, `--stairs`, `--other` |
| `travel-distance` | Check travel distance compliance | `--group`, `--sprinklered`, `--measured` |
| `hw-friction` | Hazen-Williams friction loss | `--Q`, `--C`, `--d`, `--L` |
| `sprinkler-demand` | Sprinkler area-density demand | `--density`, `--area`, `--hose` |
| `standpipe-head` | Standpipe pump discharge head | `--n`, `--elev`, `--fric`, `--supply` |
| `fire-pump` | Fire pump performance | `--flow`, `--pressure`, `--type` |
| `water-supply` | Water supply adequacy | `--static`, `--residual`, `--res-flow`, `--demand-flow`, `--demand-psi` |
| `storage-tank` | Storage tank sizing | `--sprinkler-flow`, `--sprinkler-min`, `--standpipe-flow` |
| `fire-alarm-coverage` | Device spacing/coverage | `--area`, `--height`, `--type`, `--smooth/--beamed` |
| `battery-backup` | Fire alarm battery sizing | `--standby`, `--alarm`, `--hours` |
| `fire-rating` | Fire resistance requirements | `--type`, `--occ`, `--stories`, `--sprinklered` |
| `stairwell-pressurization` | Stairwell fan sizing | `--volume`, `--doors`, `--pressure` |
| `atrium-smoke-control` | Atrium exhaust calculations | `--area`, `--height`, `--fire-kw` |
| `maq-check` | Hazmat MAQ verification | `--items` |
| `report-template` | Generate CSV template | `--out` |

*For detailed help on any command: `uv run opengov-firecodes <command> --help`*

---

## 🧪 Testing & Quality Assurance

```bash
# Run full test suite (15 tests)
uv run pytest -v

# Run with coverage report
uv run pytest --cov=open_gov_firecodes --cov-report=term-missing

# Quick test
uv run pytest -q

# Lint code
uv run ruff check .

# Format code
uv run ruff format .

# Type checking
uv run mypy src
```

**Test Coverage**: All core modules have comprehensive unit tests ensuring calculation accuracy.

---

## 📖 Documentation & Resources

### Standards References

- **IBC/IFC**: International Building/Fire Code (2021/2024 editions)
- **CBC/CFC**: California Building/Fire Code (state amendments)
- **NFPA 13**: Standard for Installation of Sprinkler Systems
- **NFPA 14**: Standard for Installation of Standpipe and Hose Systems
- **NFPA 20**: Standard for Installation of Stationary Pumps for Fire Protection
- **NFPA 72**: National Fire Alarm and Signaling Code
- **NFPA 92**: Standard for Smoke Control Systems

### State Resources

- **California**: [OSFM](https://osfm.fire.ca.gov/), [DSA](https://www.dgs.ca.gov/dsa), [HCAI](https://hcai.ca.gov/)
- **Indiana**: [IDHS Fire & Building Safety](https://www.in.gov/dhs/fire-and-building-safety/)
- **Ohio**: [Board of Building Standards](https://com.ohio.gov/divisions-and-programs/ohio-board-of-building-standards)

---

## 🛠️ Development & Extension

### Project Structure

```
OpenGov-FireProtection/
├── src/open_gov_firecodes/
│   ├── __init__.py           # Package initialization
│   ├── cli.py                # Command-line interface (17 commands)
│   ├── utils.py              # Common utilities & constants
│   ├── states.py             # CA/IN/OH state profiles
│   ├── occupancy.py          # Occupant load calculations
│   ├── egress.py             # Egress capacity & travel distance
│   ├── hydraulics.py         # Hazen-Williams friction loss
│   ├── sprinkler.py          # Sprinkler system demand
│   ├── standpipe.py          # Standpipe system demand
│   ├── fire_pump.py          # Fire pump performance & jockey pumps
│   ├── water_supply.py       # Water supply analysis & storage
│   ├── fire_alarm.py         # Device coverage & battery backup
│   ├── fire_rating.py        # Fire resistance ratings
│   ├── smoke_control.py      # Pressurization & smoke exhaust
│   ├── foam_systems.py       # Foam concentrate calculations
│   ├── hazmat.py             # MAQ verification
│   └── reports.py            # CSV template generation
├── tests/                    # Comprehensive test suite (15 tests)
├── pyproject.toml           # Project configuration
├── README.md                # This file
└── QUICKSTART.md            # Quick reference guide
```

### Extending the Toolkit

```python
# Example: Add custom calculation module
from open_gov_firecodes.utils import PSI_PER_FT_WATER
from dataclasses import dataclass

@dataclass(frozen=True)
class CustomCalculationInput:
    param1: float
    param2: float

def custom_calculation(inp: CustomCalculationInput) -> float:
    """Your custom engineering calculation."""
    return inp.param1 * inp.param2 * PSI_PER_FT_WATER
```

### Future Enhancements

- [ ] Fire flow calculations (IFC Appendix B) with occupancy-specific tables
- [ ] Detailed hydraulic network analysis (node-by-node pressure/flow)
- [ ] Performance-based design report templates
- [ ] Egress modeling integration (SFPE/Pathfinder)
- [ ] Web interface for remote calculations
- [ ] PDF report generation
- [ ] Additional state profiles (TX, NY, FL, IL)

---

## 📋 State-Specific Notes

### 🌉 California (CBC/CFC)

- **Code Base**: CBC/CFC based on IBC/IFC with California amendments
- **Authorities**: OSFM (Office of State Fire Marshal), Local Fire Authority, DSA/HCAI
- **Special Provisions**:
  - Wildland-Urban Interface (WUI) requirements may apply
  - Energy storage system provisions (CFC Chapter 12)
  - OSFM policies and interpretations
  - Local amendments common (verify with AHJ)

### 🏛️ Indiana

- **Code Base**: Indiana Building/Fire Codes (IBC/IFC-based with state amendments)
- **Authorities**: IDHS State Fire Marshal, Local AHJ
- **Special Provisions**:
  - State amendments modify IBC/IFC baseline
  - Verify current code edition adoption
  - Local ordinances may apply

### 🌽 Ohio

- **Code Base**: Ohio Building/Fire Codes (IBC/IFC-based with state amendments)
- **Authorities**: Ohio Board of Building Standards, Local AHJ
- **Special Provisions**:
  - Ohio-specific modifications to IBC/IFC
  - Coordinate with local fire officials
  - State board interpretations

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-calc`)
3. Add tests for new functionality
4. Ensure all tests pass (`pytest -v`)
5. Update documentation
6. Submit a pull request

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built with [Typer](https://typer.tiangolo.com/) and [Rich](https://rich.readthedocs.io/)
- Calculations based on IBC, IFC, and NFPA standards
- State profiles compiled from official regulatory sources

---

## 📞 Support & Contact

- **Issues**: [GitHub Issues](https://github.com/yourusername/OpenGov-FireProtection/issues)
- **Documentation**: [QUICKSTART.md](QUICKSTART.md)
- **Version**: 0.1.0
- **Python**: 3.11+

---

<div align="center">

**Built for fire protection engineers, by engineers** 🔥🛡️

*Professional screening calculations for safer buildings*

</div>
