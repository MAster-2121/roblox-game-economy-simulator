"""
Roblox Game Economy Simulator
A dependency-free toolkit for testing virtual economies in Roblox-style games.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Upgrade:
    name: str
    base_cost: int
    cost_multiplier: float
    power_per_level: float

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Upgrade name cannot be empty.")
        if self.base_cost < 0:
            raise ValueError("Base cost cannot be negative.")
        if self.cost_multiplier < 1:
            raise ValueError("Cost multiplier must be at least 1.")
        if self.power_per_level < 0:
            raise ValueError("Power per level cannot be negative.")

    def cost_at_level(self, level: int) -> int:
        if level < 0:
            raise ValueError("Level cannot be negative.")
        return round(self.base_cost * self.cost_multiplier ** level)


@dataclass
class Player:
    name: str
    currency: int = 0
    upgrade_levels: dict[str, int] | None = None

    def __post_init__(self) -> None:
        if self.currency < 0:
            raise ValueError("Currency cannot be negative.")
        if self.upgrade_levels is None:
            self.upgrade_levels = {}


def simulate_player(
    player: Player,
    upgrades: Iterable[Upgrade],
    reward_per_round: int,
    rounds: int,
) -> list[dict[str, int | str]]:
    """Simulate earning currency and buying each affordable upgrade."""
    if reward_per_round < 0:
        raise ValueError("Reward per round cannot be negative.")
    if rounds < 0:
        raise ValueError("Rounds cannot be negative.")

    upgrade_list = list(upgrades)
    history: list[dict[str, int | str]] = []

    for round_number in range(1, rounds + 1):
        player.currency += reward_per_round
        purchases = 0

        # Repeat passes so affordable low-cost upgrades are bought predictably.
        for upgrade in upgrade_list:
            level = player.upgrade_levels.get(upgrade.name, 0)
            cost = upgrade.cost_at_level(level)
            while player.currency >= cost:
                player.currency -= cost
                level += 1
                purchases += 1
                player.upgrade_levels[upgrade.name] = level
                cost = upgrade.cost_at_level(level)

        history.append({
            "player": player.name,
            "round": round_number,
            "earned": reward_per_round,
            "spent_upgrades": purchases,
            "balance": player.currency,
            "total_upgrade_levels": sum(player.upgrade_levels.values()),
        })

    return history


def export_history(history: list[dict[str, int | str]], output_path: str | Path) -> None:
    """Export simulation history to a CSV file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["player", "round", "earned", "spent_upgrades", "balance", "total_upgrade_levels"]
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(history)


def demo() -> None:
    upgrades = [
        Upgrade("Speed", base_cost=100, cost_multiplier=1.35, power_per_level=0.10),
        Upgrade("Capture Tool", base_cost=250, cost_multiplier=1.50, power_per_level=0.05),
        Upgrade("Coin Bonus", base_cost=400, cost_multiplier=1.60, power_per_level=0.08),
    ]
    player = Player("DemoPlayer")
    history = simulate_player(player, upgrades, reward_per_round=100, rounds=25)

    print("ROBLOX GAME ECONOMY SIMULATOR")
    print("=============================")
    for row in history:
        print(
            f"Round {row['round']:>2}: +{row['earned']} coins | "
            f"Balance: {row['balance']:>5} | "
            f"Upgrade levels: {row['total_upgrade_levels']}"
        )
    print("\nFinal upgrade levels:")
    for name, level in player.upgrade_levels.items():
        print(f"- {name}: level {level}")
    print(f"Final balance: {player.currency} coins")

    export_history(history, "simulation_results.csv")
    print("\nResults exported to simulation_results.csv")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulate a Roblox-style game economy.")
    parser.add_argument("--rounds", type=int, default=25, help="Number of rounds to simulate.")
    parser.add_argument("--reward", type=int, default=100, help="Currency earned per round.")
    parser.add_argument("--output", default="simulation_results.csv", help="CSV output path.")
    args = parser.parse_args()

    upgrades = [
        Upgrade("Speed", 100, 1.35, 0.10),
        Upgrade("Capture Tool", 250, 1.50, 0.05),
        Upgrade("Coin Bonus", 400, 1.60, 0.08),
    ]
    player = Player("DemoPlayer")
    history = simulate_player(player, upgrades, args.reward, args.rounds)
    export_history(history, args.output)
    print(f"Simulation complete: {args.rounds} rounds.")
    print(f"Final balance: {player.currency} coins.")
    print(f"Results saved to: {args.output}")


if __name__ == "__main__":
    main()
