# OpenGov-FireCodes

A terminal-first Fire Protection and Life Safety toolkit for screening-level analyses and report scaffolding, focused on Indiana (IN), Ohio (OH), and California (CA).

It supports:
- Occupancy and egress screening (occupant load, minimum exits, egress capacity, travel distance)
- Hazen–Williams friction loss for sprinkler/standpipe piping
- Sprinkler area–density demand and hose allowance
- Standpipe (Class I) demand and pump discharge head
- Hazardous materials MAQ control-area checks
- Report templates and state profiles (CA/IN/OH)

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

- List supported states:

    ```bash
    uv run opengov-firecodes list-states
    ```

- Occupant load and egress capacity:

    ```bash
    uv run opengov-firecodes occupancy-load --area 2000 --lf 100
    uv run opengov-firecodes egress-check --occ 200 --sprinklered --stairs 50 --other 40
    ```

- Travel distance screening:

    ```bash
    uv run opengov-firecodes travel-distance --group B --sprinklered --measured 275
    ```

- Hazen–Williams friction:

    ```bash
    uv run opengov-firecodes hw-friction --Q 500 --C 120 --d 4 --L 200
    ```

- Sprinkler area–density demand:

    ```bash
    uv run opengov-firecodes sprinkler-demand --density 0.15 --area 3000 --hose 250
    ```

- Standpipe discharge head:

    ```bash
    uv run opengov-firecodes standpipe-head --n 3 --elev 150 --fric 20 --supply 50
    ```

- MAQ check:

    ```bash
    uv run opengov-firecodes maq-check --items "Class IB:120:120:2:1,Corrosive:600:500"
    ```

- Report template:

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
