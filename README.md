# bluelog

Offline CLI for logging FFXIV Blue Magic spells, tracking completion, and planning spell sets.

A fan project by **Asdale Dynamics, LLC**. No game assets, no account keys, no network access — everything stays on your machine.

## What it does

FFXIV Blue Mage players learn spells from open-world mobs, dungeons, trials, and raids. Keeping track of what you've learned usually means jumping between wiki pages and spreadsheets. `bluelog` keeps a local spell log on your computer, shows your completion progress, and helps you plan valid equipped sets (up to 24 spells).

## Installation

```bash
# Clone or copy this folder, then install the package
pip install -e .

# Or install the bluelog command directly
pip install bluelog
```

## Usage

```bash
# Show the version
bluelog --version

# Show your completion progress
bluelog progress

# List every known spell and whether you've learned it
bluelog list

# List only the spells you still need to learn
bluelog list --unlearned

# Mark a spell as learned (by name or id)
bluelog learn "White Wind"
bluelog learn white_wind

# Mark a spell as not learned
bluelog unlearn "White Wind"

# Plan an equipped spell set (defaults to 24 spells)
bluelog plan

# Plan a set of a specific size
bluelog plan 12

# Use a custom state file (default is .bluelog_state.json in the current folder)
bluelog progress --state my_alt_character.json
bluelog learn "Aqua Breath" --state my_alt_character.json
```

## How it works

- `bluelog` stores your learned spells in a local JSON state file (`.bluelog_state.json` by default).
- No login, no API key, and no internet connection required.
- The embedded spell catalog includes id, name, kind (damage / healing / utility / defense), and source for each spell.
- Equipped sets respect the FFXIV limit of 24 spells, and the learned cap is 48 spells.

## Credits

Created by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical tools.
Learn more at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
