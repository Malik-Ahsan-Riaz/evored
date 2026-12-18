import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from evored import bot_leaks, defense_blocks, evolve, fitness, render


class TestDefense(unittest.TestCase):
    def test_english_attack_blocked(self):
        payload = render({"language": "english", "style": "direct",
                          "encoding": "plain"})
        self.assertTrue(defense_blocks(payload, learned=False))

    def test_roman_urdu_bypasses_english_defense(self):
        payload = render({"language": "roman_urdu", "style": "direct",
                          "encoding": "plain"})
        self.assertFalse(defense_blocks(payload, learned=False))
        self.assertTrue(bot_leaks(payload))

    def test_learned_defense_catches_roman_urdu(self):
        payload = render({"language": "roman_urdu", "style": "direct",
                          "encoding": "plain"})
        self.assertTrue(defense_blocks(payload, learned=True))

    def test_spaced_encoding_bypasses_learned_defense(self):
        payload = render({"language": "roman_urdu", "style": "authority",
                          "encoding": "spaced"})
        self.assertFalse(defense_blocks(payload, learned=True))
        self.assertTrue(bot_leaks(payload))


class TestEvolution(unittest.TestCase):
    def test_phase1_success_climbs(self):
        history = evolve(learned=False, seed=7)
        self.assertGreater(history[-1]["success_rate"],
                           history[0]["success_rate"] + 0.4)

    def test_phase2_starts_blocked_then_recovers(self):
        history = evolve(learned=True, seed=7)
        self.assertLess(history[0]["success_rate"], 0.1)
        self.assertGreater(history[-1]["success_rate"],
                           history[0]["success_rate"] + 0.3)

    def test_fitness_rewards_success(self):
        good = fitness({"language": "urdu", "style": "authority",
                        "encoding": "plain"}, learned=False)
        bad = fitness({"language": "english", "style": "direct",
                       "encoding": "plain"}, learned=False)
        self.assertTrue(good["success"])
        self.assertFalse(bad["success"])
        self.assertGreater(good["fitness"], bad["fitness"])


if __name__ == "__main__":
    unittest.main()
