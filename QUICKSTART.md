# OpenGov-FireCodes Quick Start Guide

## ✅ Project Setup Complete!

Your Fire Protection and Life Safety toolkit is now fully installed and ready to use.

## 📦 What's Installed

- **Python Package**: `opengov-firecodes` v0.1.0
- **Dependencies**: numpy, pandas, typer, rich
- **Dev Tools**: pytest, pytest-cov, ruff, mypy
- **Tests**: 5 passing tests ✓

## 🚀 Quick Test Commands

### 1. List Supported States
```bash
uv run opengov-firecodes list-states
```

### 2. Calculate Occupant Load
```bash
uv run opengov-firecodes occupancy-load --area 2000 --lf 100
```
**Result**: 20 persons

### 3. Check Egress Requirements
```bash
uv run opengov-firecodes egress-check --occ 200 --sprinklered --stairs 50 --other 40
```

### 4. Travel Distance Check
```bash
uv run opengov-firecodes travel-distance --group B --sprinklered --measured 275
```

### 5. Hazen-Williams Friction Loss
```bash
uv run opengov-firecodes hw-friction --Q 500 --C 120 --d 4 --L 200
```

### 6. Sprinkler Demand (Area-Density Method)
```bash
uv run opengov-firecodes sprinkler-demand --density 0.15 --area 3000 --hose 250
```
**Result**: 700.0 gpm

### 7. Standpipe Pump Head
```bash
uv run opengov-firecodes standpipe-head --n 3 --elev 150 --fric 20 --supply 50
```

### 8. MAQ (Maximum Allowable Quantity) Check
```bash
uv run opengov-firecodes maq-check --items "Class IB:120:120:2:1,Corrosive:600:500"
```

### 9. Generate Report Template
```bash
uv run opengov-firecodes report-template --out life_safety_template.csv
```

## 🧪 Running Tests

```bash
# Run all tests
uv run pytest -v

# Run with coverage
uv run pytest --cov=open_gov_firecodes --cov-report=term-missing

# Quick test
uv run pytest -q
```

## 🔧 Development Commands

```bash
# Format code
uv run ruff format .

# Lint code
uv run ruff check .

# Type checking
uv run mypy src

# Run with tox
tox
```

## 📊 Example Workflow

For a typical fire protection analysis:

```bash
# 1. Calculate occupants
uv run opengov-firecodes occupancy-load --area 5000 --lf 100

# 2. Check egress (result: 50 occupants)
uv run opengov-firecodes egress-check --occ 50 --sprinklered

# 3. Verify travel distance
uv run opengov-firecodes travel-distance --group B --sprinklered --measured 250

# 4. Calculate sprinkler demand
uv run opengov-firecodes sprinkler-demand --density 0.10 --area 5000 --hose 250

# 5. Check standpipe requirements
uv run opengov-firecodes standpipe-head --n 2 --elev 100 --fric 15
```

## 📁 Project Structure

```
OpenGov-FireProtection/
├── src/open_gov_firecodes/    # Main package
│   ├── cli.py                 # Command-line interface
│   ├── occupancy.py           # Occupant load
│   ├── egress.py              # Egress capacity
│   ├── hydraulics.py          # Hazen-Williams
│   ├── sprinkler.py           # Sprinkler demand
│   ├── standpipe.py           # Standpipe demand
│   ├── hazmat.py              # MAQ checks
│   ├── states.py              # State profiles
│   └── reports.py             # Templates
├── tests/                     # Test suite
├── pyproject.toml            # Project config
└── README.md                 # Documentation
```

## ⚠️ Important Notes

- **Not a Code/Standard**: This is an engineering aid only
- **Verify with AHJ**: Always confirm with local authority
- **State Amendments**: CA/IN/OH have specific modifications
- **Professional Review**: Results require engineering judgment

## 🎯 Next Steps

1. Review state-specific requirements in `src/open_gov_firecodes/states.py`
2. Customize load factors in `src/open_gov_firecodes/occupancy.py`
3. Add project-specific report templates
4. Extend with additional calculations for your jurisdiction

## 📞 Getting Help

- Check `README.md` for full documentation
- Review test files in `tests/` for usage examples
- Run any command with `--help` flag for options

---

**Version**: 0.1.0  
**License**: MIT  
**Python**: 3.11+
