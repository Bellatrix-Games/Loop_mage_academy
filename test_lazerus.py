import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import lazerus_the_academy_trials as game


class BaseGameTest(unittest.TestCase):
    def setUp(self):
        game.reset_game()
        game.player["name"] = "Apprentice"
        game.enable_compact_mode()
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__, None, None, None)


class GameplayTests(BaseGameTest):
    def test_searing_rune_burn_stays_at_one_damage(self):
        game.mage.max_hp = game.mage.hp = 100
        game.mage.spells = ["Searing Rune"]
        with patch.object(game, "ask", side_effect=["1", "1", "2", "4"]), \
             patch.object(game.random, "randint", side_effect=lambda low, high: low):
            self.assertEqual(game.battle({"name": "Target", "hp": 50, "atk": 1, "reward": 1}), "fled")
        self.assertEqual(self.output.getvalue().count("Burning deals 1 damage"), 2)
        self.assertNotIn("Burning deals 2 damage", self.output.getvalue())

    def test_chill_survives_invalid_or_cancelled_actions(self):
        game.mage.max_hp = game.mage.hp = 100
        with patch.object(game, "ask", side_effect=["2", "invalid", "1", "2", "2", "4"]), \
             patch.object(game.random, "random", return_value=0), \
             patch.object(game.random, "randint", side_effect=lambda low, high: high):
            game.battle({"name": "Target", "hp": 100, "atk": 4, "reward": 1, "special": "freeze"})
        output = self.output.getvalue()
        self.assertIn("You strike for 2 damage!", output)
        self.assertIn("You strike for 1 damage!", output)

    def test_chilled_spell_and_scroll_report_actual_damage(self):
        game.player["inventory"]["scrolls"] = ["Scroll of Flames"]
        with patch.object(game.random, "randint", side_effect=lambda low, high: high):
            self.assertEqual(game.cast_spell("Spark", chilled=True)[1], 2)
            with patch.object(game, "ask", side_effect=["2", "1"]):
                self.assertEqual(game.use_item(chilled=True)[1], 5)
        self.assertIn("It deals 2 damage", self.output.getvalue())
        self.assertIn("It deals 5 damage", " ".join(self.output.getvalue().split()))

    def test_spell_upgrades_transfer_to_replacement(self):
        game.player["gems"] = 100
        game.spell_upgrades["Spark"] = {"low": 3, "high": 3}
        with patch.object(game, "ask", side_effect=["5", "8"]):
            game.lessons()
        self.assertIn("Advanced Spark", game.mage.spells)
        self.assertEqual(game.spell_upgrades["Advanced Spark"], {"low": 3, "high": 3})
        self.assertEqual(game.spell_upgrades["Spark"], {"low": 0, "high": 0})

        game.mage.spells = ["Spark", "Fireball"]
        game.spell_upgrades["Fireball"] = {"low": 2, "high": 2}
        with patch.object(game, "ask", side_effect=["1", "10"]):
            game.lessons()
        self.assertIn("Fireball II", game.mage.spells)
        self.assertEqual(game.spell_upgrades["Fireball II"], {"low": 2, "high": 2})
        self.assertEqual(game.spell_upgrades["Fireball"], {"low": 0, "high": 0})

    def test_special_spell_descriptions_include_upgrades(self):
        for spell, expected in (("Searing Rune", "6-8"), ("Mana Leech", "5-7")):
            game.spell_upgrades[spell] = {"low": 3, "high": 3}
            self.assertIn(expected, game.describe_spell(spell))

    def test_endless_prompt_retries_invalid_answer(self):
        with patch.object(game, "ask", side_effect=["maybe", "yes"]):
            self.assertTrue(game.offer_endless_mode())
        self.assertTrue(game.endless_mode)
        self.assertIn("Please answer yes or no", self.output.getvalue())


class SaveTests(BaseGameTest):
    def setUp(self):
        super().setUp()
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.save_path = os.path.join(self.directory.name, "save.json")
        self.path_patch = patch.object(game, "SAVE_FILE", self.save_path)
        self.path_patch.start()
        self.addCleanup(self.path_patch.stop)

    def test_round_trip_restores_campaign_and_endless_progress(self):
        for endless, bosses in ((False, 4), (True, 16)):
            game.reset_game()
            game.player.update(name="Luna", gems=42, inventory={"potions": 2, "scrolls": ["Scroll of Frost"]})
            game.mage.level, game.mage.exp, game.mage.exp_to_next_level = 3, 5, 30
            game.mage.max_hp, game.mage.hp = 30, 17
            game.mage.max_mana, game.mage.mana = 20, 9
            game.mage.spells = ["Spark", "Fireball"]
            game.spell_upgrades["Fireball"] = {"low": 2, "high": 2}
            game.spell_training["Fireball"] = 3
            game.bosses_defeated, game.endless_mode = bosses, endless
            with patch.object(game, "ask", return_value="yes"):
                game.save_game()
                game.reset_game()
                game.player["name"] = "Other"
                game.load_game()
            self.assertEqual(game.player, {"name": "Luna", "gems": 42, "inventory": {"potions": 2, "scrolls": ["Scroll of Frost"]}})
            self.assertEqual((game.mage.level, game.mage.exp, game.mage.exp_to_next_level), (3, 5, 30))
            self.assertEqual((game.mage.hp, game.mage.max_hp, game.mage.mana, game.mage.max_mana), (17, 30, 9, 20))
            self.assertEqual(game.mage.spells, ["Spark", "Fireball"])
            self.assertEqual(game.spell_upgrades["Fireball"], {"low": 2, "high": 2})
            self.assertEqual(game.spell_training["Fireball"], 3)
            self.assertEqual((game.bosses_defeated, game.endless_mode), (bosses, endless))

    def test_invalid_or_missing_save_does_not_change_progress(self):
        with patch.object(game, "ask", return_value="yes"):
            game.load_game()
            self.assertIn("Could not load game", self.output.getvalue())
            game.save_game()
            with open(self.save_path, encoding="utf-8") as save:
                data = json.load(save)
            data["mage"]["spells"] = ["Unknown spell"]
            with open(self.save_path, "w", encoding="utf-8") as save:
                json.dump(data, save)
            game.player["name"] = "Keep current progress"
            game.load_game()
            with open(self.save_path, "w", encoding="utf-8") as save:
                save.write("{")
            game.load_game()
        self.assertEqual(game.player["name"], "Keep current progress")
        self.assertIn("Invalid spells", self.output.getvalue())
        self.assertIn("Expecting property name", " ".join(self.output.getvalue().split()))

    def test_declined_overwrite_and_load_keep_progress(self):
        game.save_game()
        game.player["name"] = "New progress"
        with patch.object(game, "ask", return_value="no"):
            game.save_game()
            game.load_game()
        self.assertEqual(game.player["name"], "New progress")
        with open(self.save_path, encoding="utf-8") as save:
            self.assertEqual(json.load(save)["player"]["name"], "Apprentice")

    def test_failed_save_preserves_previous_slot(self):
        game.save_game()
        with open(self.save_path, encoding="utf-8") as save:
            original = save.read()
        game.player["name"] = "New progress"
        with patch.object(game, "ask", return_value="yes"), \
             patch.object(game.os, "replace", side_effect=OSError("disk error")):
            game.save_game()
        with open(self.save_path, encoding="utf-8") as save:
            self.assertEqual(save.read(), original)
        self.assertIn("Could not save game", self.output.getvalue())
        self.assertEqual(os.listdir(self.directory.name), ["save.json"])

    def test_save_and_load_from_game_menus(self):
        script = os.path.abspath(game.__file__)
        def run_game(inputs):
            return subprocess.run(
                [sys.executable, "-B", script], input=inputs, text=True,
                cwd=self.directory.name, capture_output=True, timeout=10, check=True,
            ).stdout

        self.assertIn("Game saved", run_game("2\nSaved Apprentice\n8\n7\n"))
        output = run_game("2\nNew Apprentice\n9\nyes\n6\n7\n")
        self.assertIn("Game loaded", output)
        self.assertIn("Name: Saved Apprentice", output)

    def test_load_after_defeat_and_restart(self):
        game.player["gems"] = 20
        game.save_game()
        with patch.object(game, "ask", side_effect=["1", "yes", "9", "yes", "7"]), \
             patch.object(game, "random_encounter", return_value="defeat"):
            game.main_hall()
        self.assertEqual(game.player["gems"], 20)
        self.assertIn("Game loaded", self.output.getvalue())


if __name__ == "__main__":
    unittest.main()
