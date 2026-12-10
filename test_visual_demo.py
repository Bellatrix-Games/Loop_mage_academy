import importlib.util
import os
import unittest
from unittest.mock import patch


@unittest.skipUnless(importlib.util.find_spec("pygame"), "Pygame is not installed")
class VisualDemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["SDL_VIDEODRIVER"] = "dummy"
        os.environ["SDL_AUDIODRIVER"] = "dummy"
        import visual_demo
        cls.visual_demo = visual_demo

    def setUp(self):
        self.demo = self.visual_demo.Demo()
        self.addCleanup(self.visual_demo.pygame.quit)

    def test_spark_uses_game_cost_and_damage_after_animation(self):
        game = self.visual_demo.game
        with patch.object(self.visual_demo.random, "randint", return_value=3) as damage:
            self.demo.cast()
            self.assertEqual(self.demo.mage.mana, 10 - game.SPELL_DATA["Spark"][3])
            self.assertEqual(self.demo.target_hp, 20)
            self.demo.update(self.visual_demo.PROJECTILE_SECONDS)
        damage.assert_called_once_with(*game.spell_damage_range("Spark"))
        self.assertEqual(self.demo.target_hp, 17)
        self.assertIsNone(self.demo.projectile)
        self.demo.draw()

    def test_no_mana_does_not_cast_and_reset_restores_demo(self):
        self.demo.mage.mana = 0
        self.demo.cast()
        self.assertIsNone(self.demo.projectile)
        self.assertIn("Not enough mana", self.demo.message)
        self.demo.target_hp = 0
        self.demo.reset()
        self.assertEqual(self.demo.mage.mana, self.demo.mage.max_mana)
        self.assertEqual(self.demo.target_hp, 20)
