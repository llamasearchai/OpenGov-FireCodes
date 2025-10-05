# OpenGov-FireCodes

A terminal-first Fire Protection and Life Safety toolkit for screening-level analyses and report scaffolding, focused on Indiana (IN), Ohio (OH), and California (CA).

It supports:
- **Occupancy & Egress**: Occupant load, minimum exits, egress capacity, travel distance screening
- **Hydraulic Calculations**: Hazen–Williams friction loss for sprinkler/standpipe piping
- **Sprinkler Systems**: Area–density demand method, hose allowance summaries
- **Standpipe Systems**: Class I demand and pump discharge head screening
- **Fire Pumps**: Performance calculations, BHP, motor sizing, jockey pump sizing
- **Water Supply**: Supply vs. demand analysis, storage tank sizing
- **Fire Alarm**: Device coverage (smoke, heat, notification), battery backup calculations
- **Fire Rating**: Construction type requirements, occupancy separation
- **Smoke Control**: Stairwell pressurization, atrium smoke exhaust
- **Hazmat**: MAQ control-area checks
- **Report Templates**: State profiles (CA/IN/OH), CSV templates

## Safety and compliance
- This software is not a substitute for adopted codes/standards or AHJ approval. It provides screening calculations only.
- Verify all outputs against IBC/IFC/CBC, NFPA 13/14/20/72, and current state/local amendments (IN/OH/CA).

## Install and test (uv)
- Install uv: https://docs.astral.sh/uv/
- Create environment and sync:

    ```bash
    uv venv -p 3.11
    uv sync
    ```

- Run tests:

    ```bash
    uv run pytest -q
    ```

## CLI usage examples

### Basic Commands

- **List supported states:**
    ```bash
    uv run opengov-firecodes list-states
    ```

- **Occupant load and egress capacity:**
    ```bash
    uv run opengov-firecodes occupancy-load --area 2000 --lf 100
    uv run opengov-firecodes egress-check --occ 200 --sprinklered --stairs 50 --other 40
    ```

- **Travel distance screening:**
    ```bash
    uv run opengov-firecodes travel-distance --group B --sprinklered --measured 275
    ```

### Hydraulic Calculations

- **Hazen–Williams friction:**
    ```bash
    uv run opengov-firecodes hw-friction --Q 500 --C 120 --d 4 --L 200
    ```

- **Sprinkler area–density demand:**
    ```bash
    uv run opengov-firecodes sprinkler-demand --density 0.15 --area 3000 --hose 250
    ```

- **Standpipe discharge head:**
    ```bash
    uv run opengov-firecodes standpipe-head --n 3 --elev 150 --fric 20 --supply 50
    ```

### Fire Pumps & Water Supply

- **Fire pump performance:**
    ```bash
    uv run opengov-firecodes fire-pump --flow 1000 --pressure 100 --type horizontal_split_case
    ```

- **Water supply analysis:**
    ```bash
    uv run opengov-firecodes water-supply --static 80 --residual 60 --res-flow 1500 --demand-flow 1000 --demand-psi 50
    ```

- **Storage tank sizing:**
    ```bash
    uv run opengov-firecodes storage-tank --sprinkler-flow 500 --sprinkler-min 60 --standpipe-flow 500 --standpipe-min 30
    ```

### Fire Alarm Systems

- **Device coverage:**
    ```bash
    uv run opengov-firecodes fire-alarm-coverage --area 5000 --height 12 --type smoke
    ```

- **Battery backup:**
    ```bash
    uv run opengov-firecodes battery-backup --standby 500 --alarm 2000 --hours 24
    ```

### Fire Rating & Construction

- **Fire rating requirements:**
    ```bash
    uv run opengov-firecodes fire-rating --type I-A --occ B --stories 5 --sprinklered
    ```

### Smoke Control

- **Stairwell pressurization:**
    ```bash
    uv run opengov-firecodes stairwell-pressurization --volume 15000 --doors 6 --pressure 0.10
    ```

- **Atrium smoke control:**
    ```bash
    uv run opengov-firecodes atrium-smoke-control --area 5000 --height 60 --fire-kw 5000
    ```

### Hazmat & Reports

- **MAQ check:**
    ```bash
    uv run opengov-firecodes maq-check --items "Class IB:120:120:2:1,Corrosive:600:500"
    ```

- **Report template:**
    ```bash
    uv run opengov-firecodes report-template --out life_safety_template.csv
    ```

## Notes for IN/OH/CA
- California (CBC/CFC): local amendments and OSFM policies often apply; WUI and energy storage provisions may be stricter.
- Indiana/Ohio: state-administered IBC/IFC-based codes with amendments; always reference current state publications and the local AHJ.

## Extend
- Add fire flow (IFC App B) calculators per adopted tables for your jurisdiction.
- Add detailed hydraulic tree analysis with node-by-node flows and pressures.
- Integrate preformatted report sections for performance-based design narratives and egress models.
