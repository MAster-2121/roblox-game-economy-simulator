# Roblox Game Economy Simulator

A Python toolkit for experimenting with virtual economies and player progression in Roblox-style games.

The simulator lets developers model currency rewards, upgrade prices, player balances and progression over a number of rounds. It can export results to CSV for further analysis.

## Features

- Simulate a player's currency earnings over multiple rounds.
- Configure multiple upgrades with independent price curves.
- Automatically purchase upgrades when the player can afford them.
- Track balances, purchases and total upgrade levels after every round.
- Export simulation history to a CSV file.
- Run automated tests using Python's built-in `unittest` framework.
- No third-party Python packages required.

## Requirements

- Python 3.9 or newer
- No external dependencies

## Quick start

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/roblox-game-economy-simulator.git
cd roblox-game-economy-simulator
```

Run the default simulation:

```bash
python economy_simulator.py
```

Customize the simulation:

```bash
python economy_simulator.py --rounds 40 --reward 150 --output results.csv
```

## How upgrades work

Each upgrade has four settings:

| Setting | Meaning |
|---|---|
| `name` | Upgrade name |
| `base_cost` | Cost of the first level |
| `cost_multiplier` | Multiplier applied to the cost after each level |
| `power_per_level` | Descriptive gameplay benefit per level |

For example:

```python
from economy_simulator import Upgrade

speed = Upgrade(
    name="Speed",
    base_cost=100,
    cost_multiplier=1.35,
    power_per_level=0.10,
)

print(speed.cost_at_level(0))  # 100
print(speed.cost_at_level(1))  # 135
```

## Run the tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
roblox-game-economy-simulator/
├── economy_simulator.py
├── tests/
│   └── test_economy_simulator.py
├── docs/
│   └── example-output.md
├── LICENSE
├── README.md
└── .gitignore
```

## Scope and limitations

This is an experimental balancing tool, not a Roblox integration. It does not connect to Roblox servers, access player data or publish changes to a Roblox experience. The `power_per_level` setting is descriptive and is not used to modify rewards automatically.

## Contributing

Bug reports, suggestions and pull requests are welcome. Please explain the change and include or update tests when appropriate.

## License

This project is released under the MIT License. See `LICENSE` for details.
