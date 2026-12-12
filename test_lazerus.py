import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import lazerus_the_academy_trials as game

STANDARD_SPELL_EFFECT = game.spell_cast_effect
STANDARD_BOSS_WARNING = game.boss_warning
STANDARD_PRINT = game.slow_print
STANDARD_RESOURCE = game.animate_resource


class BaseGameTest(unittest.TestCase):
    def setUp(self):
        game.reset_game()
        game.player["name"] = "Apprentice"
        game.enable_compact_mode()
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__, None, None, None)


class AnimationTests(BaseGameTest):
    @staticmethod
    def defeated_battle(enemy, **kwargs):
        kwargs["recap"].update(result="defeat", damage=0, reward=enemy["reward"],
                               achievements_before=set())
        return "defeat"

    def test_standard_damage_spells_animate_before_damage(self):
        for spell, icon in (("Fireball", "🔥"), ("Ice Shard", "❄️"), ("Advanced Spark", "⚡")):
            with self.subTest(spell=spell):
                self.output.seek(0)
                self.output.truncate()
                game.mage.mana = game.mage.max_mana
                with patch.object(game, "spell_cast_effect", STANDARD_SPELL_EFFECT), \
                     patch.object(game.time, "sleep") as sleep, \
                     patch.object(game.random, "randint", side_effect=lambda low, high: low):
                    result = game.cast_spell(spell)
                output = self.output.getvalue()
                self.assertEqual(result[0], "damage")
                self.assertIn(f"✨ → {icon} → 💥", output)
                self.assertLess(output.index("💥"), output.index(f"You cast {spell}"))
                self.assertEqual(sleep.call_count, 3)

    def test_failed_cast_has_no_animation(self):
        game.mage.mana = 0
        with patch.object(game, "spell_cast_effect", STANDARD_SPELL_EFFECT), \
             patch.object(game.time, "sleep") as sleep:
            self.assertIsNone(game.cast_spell("Spark"))
        self.assertIn("Not enough mana", self.output.getvalue())
        sleep.assert_not_called()

    def test_boss_warning_and_name_appear_before_battle(self):
        with patch.object(game, "boss_warning", STANDARD_BOSS_WARNING), \
             patch.object(game, "slow_print", STANDARD_PRINT), \
             patch.object(game.time, "sleep") as sleep, \
             patch.object(game, "battle", side_effect=self.defeated_battle) as battle:
            self.assertEqual(game.boss_battle(), "defeat")
        output = self.output.getvalue()
        self.assertLess(output.index("BOSS APPROACHING"), output.index("Shadow Lord emerges!"))
        self.assertGreater(sleep.call_count, 2)
        battle.assert_called_once()

    def test_compact_mode_skips_new_animations(self):
        with patch.object(game.time, "sleep") as sleep, \
             patch.object(game, "battle", side_effect=self.defeated_battle):
            game.cast_spell("Spark")
            game.boss_battle()
        output = self.output.getvalue()
        self.assertIn("You cast Spark!", output)
        self.assertIn("Shadow Lord emerges!", output)
        self.assertNotIn("BOSS APPROACHING", output)
        self.assertNotIn("→ 💥", output)
        sleep.assert_not_called()

    def test_animation_speed_choices_and_instant_output(self):
        with patch.object(game, "animation_speed", 1.0), \
             patch("builtins.input", side_effect=["invalid", "2"]):
            game.choose_animation_speed()
            self.assertEqual(game.animation_speed, 0.5)
        with patch.object(game, "animation_speed", 1.0), \
             patch("builtins.input", return_value="3"), \
             patch.object(game.time, "sleep") as sleep:
            game.choose_animation_speed()
            STANDARD_PRINT("Instant text")
            STANDARD_SPELL_EFFECT("Spark")
            STANDARD_BOSS_WARNING()
            sleep.assert_not_called()
        self.assertIn("Instant text", self.output.getvalue())

    def test_tutorial_can_be_viewed_or_skipped(self):
        for answer, displayed in (("yes", True), ("no", False)):
            self.output.seek(0)
            self.output.truncate()
            with patch("builtins.input", return_value=""), \
                 patch.object(game.time, "sleep"), \
                 patch.object(game, "ask", side_effect=["Apprentice", answer]), \
                 patch.object(game, "main_hall"):
                game.start_game()
            self.assertEqual("Choose numbered options" in self.output.getvalue(), displayed)


class GameplayTests(BaseGameTest):
    def test_compact_opening_pauses_between_animated_story_beats(self):
        snapshots = []
        answers = iter(["", "", "", "", "Apprentice", "", "no"])

        def respond(prompt):
            snapshots.append((prompt, self.output.getvalue()))
            return next(answers)

        with patch("builtins.input", side_effect=respond), \
             patch.object(game.time, "sleep") as sleep, \
             patch.object(game, "main_hall") as main_hall:
            game.start_game()

        self.assertEqual([prompt for prompt, _ in snapshots], [
            "\nPress Enter to continue...", "\nPress Enter to continue...",
            "\nPress Enter to continue...", "\nPress Enter to continue...",
            " > ", "\nPress Enter to continue...", " > ",
        ])
        self.assertIn("I died once", " ".join(snapshots[0][1].split()))
        self.assertIn('🧙 Lazerus:\n"', snapshots[0][1])
        self.assertNotIn("Tripped over", snapshots[0][1])
        self.assertIn("Tripped over", snapshots[1][1])
        self.assertNotIn("making soup", snapshots[1][1])
        self.assertIn("making soup", snapshots[2][1])
        self.assertNotIn("what's your name?", snapshots[3][1])
        self.assertIn("Apprentice, is it?", snapshots[5][1])
        sleep.assert_any_call(0.015)
        main_hall.assert_called_once()

    def test_standard_opening_does_not_add_compact_pauses(self):
        with patch.object(game, "slow_print", STANDARD_PRINT), \
             patch.object(game.time, "sleep"), \
             patch("builtins.input", side_effect=["Apprentice", "no"]) as user_input, \
             patch.object(game, "main_hall") as main_hall:
            game.start_game()
        self.assertEqual([call.args[0] for call in user_input.call_args_list], [" > ", " > "])
        main_hall.assert_called_once()

    def test_resource_animation_clears_stale_digit_when_value_shrinks(self):
        with patch.object(self.output, "isatty", return_value=False), \
             patch.object(game.time, "sleep"):
            STANDARD_RESOURCE("Mana", 12, 7, 12)
        lines = self.output.getvalue().splitlines()
        self.assertIn("7/12 ", lines[-1])
        self.assertNotIn("7/122", self.output.getvalue())

    def test_combat_recap_counts_actual_damage_rewards_and_new_achievements(self):
        enemy = {"name": "Target", "hp": 1, "atk": 1, "reward": 4}
        with patch.object(game, "ask", return_value="2"), \
             patch.object(game.random, "randint", return_value=2), \
             patch.object(game.random, "random", return_value=0.5):
            self.assertEqual(game.battle(enemy), "victory")
        output = " ".join(self.output.getvalue().split())
        self.assertIn("Victory: 1 damage dealt; 4 EXP and 4 gems earned", output)
        self.assertIn("Achievements earned: First Monster Defeated", output)

    def test_recap_for_flee_and_defeat_has_no_rewards(self):
        enemy = {"name": "Target", "hp": 5, "atk": 20, "reward": 4}
        with patch.object(game, "ask", return_value="4"):
            self.assertEqual(game.battle(enemy), "fled")
        self.assertIn("Fled: 0 damage dealt; 0", " ".join(self.output.getvalue().split()))
        with patch.object(game, "ask", return_value="2"), \
             patch.object(game.random, "randint", return_value=1), \
             patch.object(game.random, "random", return_value=0.5):
            self.assertEqual(game.battle(enemy), "defeat")
        self.assertIn("Defeat: 1 damage dealt; 0", " ".join(self.output.getvalue().split()))

    def test_critical_hit_awards_achievement_and_reports_it(self):
        enemy = {"name": "Target", "hp": 1, "atk": 1, "reward": 4}
        with patch.object(game, "ask", return_value="2"), \
             patch.object(game.random, "randint", return_value=1), \
             patch.object(game.random, "random", return_value=0), \
             patch.object(game.random, "uniform", return_value=1.5):
            self.assertEqual(game.battle(enemy), "victory")
        self.assertTrue(game.achievements["first_critical"])
        self.assertIn("A Critical First", " ".join(self.output.getvalue().split()))

    def test_battle_resource_bars_identify_owners_and_values(self):
        game.mage.hp = 7
        game.mage.mana = 4
        with patch.object(game, "ask", return_value="4"):
            self.assertEqual(
                game.battle({"name": "Shadow Lord", "hp": 40, "atk": 7, "reward": 1}),
                "fled",
            )
        output = self.output.getvalue()
        self.assertIn(f"Player HP: [{game.make_bar(7, game.mage.max_hp)}] 7/{game.mage.max_hp}", output)
        self.assertIn(f"Player Mana: [{game.make_bar(4, game.mage.max_mana)}] 4/{game.mage.max_mana}", output)
        self.assertIn("Shadow Lord HP: [", output)
        self.assertIn("] 40/40", output)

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
             patch.object(game.random, "random", side_effect=[0.5, 0, 0.5, 0]), \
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

    def test_classroom_previews_carried_bonuses_and_cost(self):
        game.mage.spells = ["Spark", "Fireball"]
        game.spell_upgrades["Fireball"] = {"low": 2, "high": 2}
        game.spell_training["Fireball"] = 1
        game.player["gems"] = 14
        with patch.object(game, "ask", side_effect=["1", "10"]), \
             patch.object(game, "slow_print", print):
            game.lessons()
        output = self.output.getvalue()
        self.assertIn("Fireball II (14 gems) — Deal 10-14 damage (Level 2) — costs 5 mana", output)
        self.assertIn("replaces Fireball; carries shop bonus +2/+2 and family training +1", output)
        self.assertIn("Deal 10-14 damage", game.describe_spell("Fireball II"))
        with patch.object(game.random, "randint", side_effect=lambda low, high: low):
            self.assertEqual(game.cast_spell("Fireball II")[1], 10)

    def test_spellbook_drops_only_on_hallway_victory_at_one_percent(self):
        game.mage.spells = ["Spark"]
        for roll, expected in ((0.01, "unfound"), (0.0099, "held")):
            with patch.object(game, "ask", side_effect=["1", "1", "1", "1"]), \
                 patch.object(game.random, "randint", return_value=4), \
                 patch.object(game.random, "random", side_effect=[0, roll]), \
                 patch.object(game.random, "choice", side_effect=lambda items: items[0]):
                self.assertEqual(game.random_encounter(), "victory")
            self.assertEqual(game.spellbook_state, expected)
        with patch.object(game.random, "random") as roll:
            game.award_victory(game.MONSTERS[0], spellbook_drop=True)
            roll.assert_not_called()
        self.assertEqual(game.spellbook_state, "held")
        with patch.object(game, "ask", side_effect=["1", "1"]), \
             patch.object(game.random, "randint", return_value=4), \
             patch.object(game.random, "random", return_value=0) as roll:
            self.assertEqual(game.battle({"name": "Boss", "hp": 1, "atk": 1, "reward": 1}, can_flee=False), "victory")
            roll.assert_not_called()
        game.spellbook_state = "unfound"
        with patch.object(game, "ask", return_value="4"), \
             patch.object(game.random, "random") as roll:
            self.assertEqual(game.battle(game.MONSTERS[0], spellbook_drop=True), "fled")
            roll.assert_not_called()
        self.assertEqual(game.spellbook_state, "unfound")

    def test_spellbook_requires_family_and_can_train_either_once(self):
        game.spellbook_state = "held"
        with patch.object(game, "ask", return_value="9"), patch.object(game, "slow_print", print):
            game.lessons()
        self.assertIn("after you learn Fireball or Ice Shard", self.output.getvalue())
        self.assertEqual(game.spellbook_state, "held")
        game.mage.spells = ["Spark", "Fireball", "Ice Shard"]
        game.spell_training["Ice Shard"] = 2
        game.player["gems"] = 0
        def choose(prompt):
            lines = self.output.getvalue().splitlines()
            options = [line for line in lines if re.match(r"\d+\. Use spellbook: train Ice Shard", line)]
            if options and game.spellbook_state == "held":
                return options[-1].split(".")[0]
            return [line for line in lines if re.match(r"\d+\. Leave classroom", line)][-1].split(".")[0]
        with patch.object(game, "ask", side_effect=choose), patch.object(game, "slow_print", print):
            game.lessons()
        self.assertEqual(game.spellbook_state, "used")
        self.assertEqual(game.spell_training["Ice Shard"], 3)
        self.assertEqual(game.spell_training["Fireball"], 0)
        self.assertEqual(game.player["gems"], 0)
        with patch.object(game.random, "random") as roll:
            game.award_victory(game.MONSTERS[0], spellbook_drop=True)
            roll.assert_not_called()
        self.assertEqual(game.spellbook_state, "used")
        self.assertIn("Train Ice Shard (20 gems)", self.output.getvalue())


class SaveTests(BaseGameTest):
    def setUp(self):
        super().setUp()
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.save_path = os.path.join(self.directory.name, "save.json")
        self.path_patch = patch.object(game, "SAVE_FILE", self.save_path)
        self.path_patch.start()
        self.addCleanup(self.path_patch.stop)
        self.autosave_path = os.path.join(self.directory.name, "autosave.json")
        self.auto_patch = patch.object(game, "AUTOSAVE_FILE", self.autosave_path)
        self.auto_patch.start()
        self.addCleanup(self.auto_patch.stop)

    @staticmethod
    def winning_battle(enemy, **kwargs):
        kwargs["recap"].update(result="victory", damage=enemy["hp"],
                               reward=enemy["reward"], achievements_before=set())
        return "victory"

    def test_boss_autosave_preserves_manual_save_and_loads_rewards(self):
        game.save_game()
        with open(self.save_path, encoding="utf-8") as file:
            manual = file.read()
        game.bosses_defeated = 2
        with patch.object(game, "battle", side_effect=self.winning_battle):
            self.assertEqual(game.boss_battle(), "victory")
        with open(self.save_path, encoding="utf-8") as file:
            self.assertEqual(file.read(), manual)
        with open(self.autosave_path, encoding="utf-8") as file:
            data = json.load(file)
        self.assertEqual(data["bosses_defeated"], 3)
        self.assertTrue(data["achievements"]["first_boss"])
        self.assertEqual(data["player"]["inventory"]["potions"], 1)
        self.assertIn("First Boss Defeated", " ".join(self.output.getvalue().split()))
        game.reset_game()
        with patch.object(game, "ask", side_effect=["2", "yes"]):
            game.load_game()
        self.assertEqual(game.bosses_defeated, 3)
        self.assertTrue(game.achievements["first_boss"])

    def test_real_boss_victory_recaps_and_saves_progress(self):
        boss = {"number": 1, "name": "Target", "hp": 1, "atk": 1,
                "reward": 4, "special": "heavy"}
        with patch.object(game, "next_boss_details", return_value=boss), \
             patch.object(game, "ask", return_value="2"), \
             patch.object(game.random, "randint", return_value=2), \
             patch.object(game.random, "random", return_value=0.5):
            self.assertEqual(game.boss_battle(), "victory")
        with open(self.autosave_path, encoding="utf-8") as file:
            data = json.load(file)
        self.assertEqual(data["player"]["gems"], 4)
        self.assertEqual(data["bosses_defeated"], 1)
        self.assertTrue(data["achievements"]["first_boss"])
        self.assertIn("Achievements earned: First Boss Defeated",
                      " ".join(self.output.getvalue().split()))

    def test_final_boss_autosave_can_resume_and_offer_endless(self):
        game.bosses_defeated = 14
        with patch.object(game, "battle", side_effect=self.winning_battle):
            self.assertEqual(game.boss_battle(), "campaign_victory")
        with open(self.autosave_path, encoding="utf-8") as file:
            data = json.load(file)
        game.validate_save(data)
        self.assertTrue(data["achievements"]["campaign_complete"])
        game.reset_game()
        with patch.object(game, "ask", side_effect=["9", "yes", "yes", "7"]):
            game.main_hall()
        self.assertTrue(game.endless_mode)
        self.assertEqual(game.bosses_defeated, 15)

    def test_autosave_failure_is_reported_without_touching_manual_save(self):
        game.save_game()
        with patch.object(game, "battle", side_effect=self.winning_battle), \
             patch.object(game.os, "replace", side_effect=OSError("disk full")):
            game.boss_battle()
        self.assertIn("disk full", self.output.getvalue())
        with open(self.save_path, encoding="utf-8") as file:
            self.assertEqual(json.load(file)["bosses_defeated"], 0)

    def test_old_saves_default_missing_achievements_and_new_saves_keep_them(self):
        game.achievements["first_critical"] = True
        game.save_game()
        game.reset_game()
        with patch.object(game, "ask", return_value="yes"):
            game.load_game()
        self.assertTrue(game.achievements["first_critical"])
        with open(self.save_path, encoding="utf-8") as file:
            data = json.load(file)
        del data["achievements"]
        with open(self.save_path, "w", encoding="utf-8") as file:
            json.dump(data, file)
        with patch.object(game, "ask", return_value="yes"):
            game.load_game()
        self.assertFalse(any(game.achievements.values()))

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

        self.assertIn("Game saved", run_game("2\n\n\n\n\nSaved Apprentice\n\nno\n8\n7\n"))
        output = run_game("2\n\n\n\n\nNew Apprentice\n\nno\n9\nyes\n6\n7\n")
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

    def test_spellbook_state_round_trips_and_old_saves_migrate(self):
        for state in ("held", "used"):
            game.spellbook_state = state
            with patch.object(game, "ask", return_value="yes"):
                game.save_game()
                game.reset_game()
                game.load_game()
            self.assertEqual(game.spellbook_state, state)
        with open(self.save_path, encoding="utf-8") as save:
            data = json.load(save)
        data["version"] = 1
        del data["spellbook_state"]
        with open(self.save_path, "w", encoding="utf-8") as save:
            json.dump(data, save)
        with patch.object(game, "ask", return_value="yes"):
            game.load_game()
        self.assertEqual(game.spellbook_state, "unfound")

    def test_invalid_spellbook_save_is_rejected(self):
        game.save_game()
        with open(self.save_path, encoding="utf-8") as save:
            data = json.load(save)
        data["spellbook_state"] = "invalid"
        with open(self.save_path, "w", encoding="utf-8") as save:
            json.dump(data, save)
        game.player["name"] = "Current"
        with patch.object(game, "ask", return_value="yes"):
            game.load_game()
        self.assertEqual(game.player["name"], "Current")
        self.assertIn("Invalid spellbook state", " ".join(self.output.getvalue().split()))


if __name__ == "__main__":
    unittest.main()
