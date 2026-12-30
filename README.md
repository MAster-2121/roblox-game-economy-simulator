# Roblox Game Economy Simulator

A simple Python project for experimenting with progression and virtual economies in Roblox-style games.

## Features

- Simulates players earning in-game currency.
- Calculates upgrade prices using a configurable multiplier.
- Automatically purchases upgrades when the player can afford them.
- Displays progression round by round.
- Summarizes the player's final balance and upgrade level.

## Requirements

- Python 3.9 or newer
- No external libraries required

## Run

```bash
python economy_simulator.py
```

## Customization

Edit the values in `main()` to test different economy designs:

- `starting_currency`: player's initial balance.
- `reward_per_round`: currency earned each round.
- `rounds`: number of rounds to simulate.
- `base_cost`: starting upgrade price.
- `cost_multiplier`: how quickly upgrade prices increase.
- `power_per_level`: benefit gained from each upgrade.

## Purpose

This is an experimental balancing tool. It can help game developers explore whether rewards and upgrade prices create a progression curve that feels too slow or too fast.

## Status

Early prototype. More features and balancing options can be added.
