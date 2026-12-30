# Example output

Run:

```bash
python economy_simulator.py --rounds 5 --reward 100
```

The program creates `simulation_results.csv` and prints a short summary similar to:

```text
Simulation complete: 5 rounds.
Final balance: 0 coins.
Results saved to: simulation_results.csv
```

The exact final balance and upgrade levels depend on the configured upgrade prices and rewards.

## CSV columns

- `player`: simulated player name
- `round`: round number
- `earned`: currency earned during the round
- `spent_upgrades`: number of upgrade levels purchased during the round
- `balance`: currency remaining after purchases
- `total_upgrade_levels`: sum of the player's upgrade levels
