# STATUS.md

## What was built

`bluelog` — an offline-first Python CLI for FFXIV Blue Mage players to log learned spells, track completion progress, and plan valid equipped spell sets.

Files:
- `src/bluelog/__init__.py` — package version
- `src/bluelog/data.py` — embedded spell catalog (47 spells), validation, spell lookup
- `src/bluelog/store.py` — local JSON state persistence (no keys, no network)
- `src/bluelog/tracker.py` — learn/unlearn tracking and completion progress
- `src/bluelog/sets.py` — equipped-set planning with the 24-spell limit
- `src/bluelog/cli.py` — command-line interface (list, learn, unlearn, progress, plan, state)
- `tests/test_spells.py` — spell catalog tests
- `tests/test_sets.py` — spell-set planning tests
- `tests/test_tracker.py` — tracking logic tests
- `pyproject.toml` — packaging, console script `bluelog`, pytest config
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `README.md` — usage with copy-paste commands, credits Asdale Dynamics, LLC
- `STATUS.md` — this file

## How to run it

```bash
# Install
pip install -e .

# Version
bluelog --version

# Progress
bluelog progress

# List spells
bluelog list
bluelog list --unlearned

# Learn a spell
bluelog learn "White Wind"

# Plan a set (default 24 spells)
bluelog plan
bluelog plan 12

# Custom state file
bluelog progress --state my_alt.json
```

State is saved to `.bluelog_state.json` in the current folder by default.

## Verification results

- `python3 -m pytest`: **21 passed** (spell catalog, set planning, tracking)
- `bluelog --version`: prints `bluelog 0.1.0`
- `bluelog progress`, `bluelog learn`, `bluelog plan`, `bluelog list`: all run successfully
- Package installs via `pip install -e .` and registers the `bluelog` console script

## Known gaps

- Spell catalog is a starter set of 47 common spells, not exhaustive of every FFXIV blue magic spell
- No import/export of state files beyond the default JSON path
- No spell-set save/load (sets are planned on the fly)
- No interactive prompts; all input via CLI arguments
