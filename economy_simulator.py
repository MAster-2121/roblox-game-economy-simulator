"""
Roblox Game Economy Simulator
A small Python tool for testing progression, rewards, and upgrade costs
for Roblox-style games.
"""

from dataclasses import dataclass


@dataclass
class Upgrade:
    name: str
    base_cost: int
    cost_multiplier: float
    power_per_level: float


def upgrade_cost(upgrade: Upgrade, current_level: int) -> int:
    """Calculate the cost of the next upgrade level."""
    return round(upgrade.base_cost * (upgrade.cost_multiplier ** current_level))


def simulate_progression(
    starting_currency: int,
    reward_per_round: int,
    rounds: int,
    upgrade: Upgrade,
) -> None:
    """Simulate a player earning currency and buying upgrades."""
    currency = starting_currency
    level = 0
    total_earned = 0

    print("\n=== PLAYER PROGRESSION SIMULATION ===")
    print(f"Starting currency: {currency}")
    print(f"Reward per round: {reward_per_round}")
    print(f"Rounds: {rounds}\n")

    for round_number in range(1, rounds + 1):
        currency += reward_per_round
        total_earned += reward_per_round

        cost = upgrade_cost(upgrade, level)
        bought = False

        while currency >= cost:
            currency -= cost
            level += 1
            bought = True
            cost = upgrade_cost(upgrade, level)

        status = f"Upgrade level: {level}"
        if bought:
            status += " (upgrade purchased)"

        print(
            f"Round {round_number:>2}: "
            f"+{reward_per_round} coins | "
            f"Balance: {currency:>6} | {status}"
        )

    print("\n=== SUMMARY ===")
    print(f"Total currency earned: {total_earned}")
    print(f"Final balance: {currency}")
    print(f"Final upgrade level: {level}")
    print(f"Final upgrade power: {1 + level * upgrade.power_per_level:.2f}x")


def main():
    print("ROBLOX GAME ECONOMY SIMULATOR")
    print("-----------------------------")

    upgrade = Upgrade(
        name="Speed Upgrade",
        base_cost=100,
        cost_multiplier=1.35,
        power_per_level=0.10,
    )

    print(f"Upgrade being tested: {upgrade.name}")
    simulate_progression(
        starting_currency=0,
        reward_per_round=50,
        rounds=25,
        upgrade=upgrade,
    )


if __name__ == "__main__":
    main()
