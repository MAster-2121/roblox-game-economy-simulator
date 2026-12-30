import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from economy_simulator import Player, Upgrade, export_history, simulate_player


class UpgradeTests(unittest.TestCase):
    def test_cost_increases_by_multiplier(self):
        upgrade = Upgrade("Speed", 100, 2.0, 0.1)
        self.assertEqual(upgrade.cost_at_level(0), 100)
        self.assertEqual(upgrade.cost_at_level(1), 200)
        self.assertEqual(upgrade.cost_at_level(2), 400)

    def test_invalid_multiplier_is_rejected(self):
        with self.assertRaises(ValueError):
            Upgrade("Speed", 100, 0.9, 0.1)

    def test_negative_level_is_rejected(self):
        with self.assertRaises(ValueError):
            Upgrade("Speed", 100, 1.2, 0.1).cost_at_level(-1)


class SimulationTests(unittest.TestCase):
    def test_player_earns_currency(self):
        player = Player("Tester")
        history = simulate_player(player, [], reward_per_round=25, rounds=4)
        self.assertEqual(player.currency, 100)
        self.assertEqual(len(history), 4)

    def test_player_can_buy_upgrade(self):
        player = Player("Tester")
        upgrade = Upgrade("Speed", 50, 2.0, 0.1)
        simulate_player(player, [upgrade], reward_per_round=50, rounds=1)
        self.assertEqual(player.upgrade_levels["Speed"], 1)
        self.assertEqual(player.currency, 0)

    def test_negative_rounds_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate_player(Player("Tester"), [], 10, -1)

    def test_csv_export_creates_file(self):
        history = simulate_player(Player("Tester"), [], 10, 2)
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "results.csv"
            export_history(history, output)
            self.assertTrue(output.exists())
            self.assertIn("round", output.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
