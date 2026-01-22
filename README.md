# Gem Cutting Simulator

A Python-based simulator for cutting and merging gems with probabilistic tier upgrades.

## Overview

This project simulates manarion's gem cutting system where gems have three independent qualities (Resonance, Luster, and Clarity), each with seven possible tiers (F, E, D, C, B, A, S). Gems are cut with a configurable upgrade chance, and identical gems can be merged together for additional upgrade opportunities.

## How It Works

### Cutting
1. Each gem starts at F/F/F (tier 0 for all qualities)
2. Repeatedly roll the upgrade chance to upgrade a random quality
3. Continue until a roll fails
4. Each quality can reach a maximum of S tier (tier 6)

### Merging
1. Find two gems with identical tier combinations
2. Create a new gem starting at those tiers
3. Roll upgrade chance independently for each of the three qualities
4. Repeat until no duplicate gems remain

## Installation
```bash
# Clone the repository
git clone 
cd gem-cutting-simulator

# No external dependencies required - uses Python standard library
```

## Usage
```bash
python main.py
```

### Configuration

Modify parameters in `main.py`:
- `upgrade_chance`: Probability of successful upgrade (default: 25%)
- `attempts`: Number of gems to generate (default: 1000)

## Project Structure
```
.
├── main.py          # Main simulation orchestration
├── gemcut.py        # Gem class and cutting logic
├── merge.py         # Merging logic and duplicate finding
├── log.py           # Statistics and output formatting
└── README.md
```

## Example Output
```
After cutting:
['F:2850', 'E:120', 'D:25', 'C:4', 'B:1', 'A:0', 'S:0']

After merging:
['F:1200', 'E:450', 'D:180', 'C:85', 'B:45', 'A:30', 'S:10']

Top 3 gems:
1. S/S/A (total: 17)
2. S/A/A (total: 16)
3. A/A/B (total: 14)
```