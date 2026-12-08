"""Smoke tests for startup display modes."""

import contextlib
import io
import unittest
from unittest.mock import patch

import lazerus_the_academy_trials as game
import loop_mage_academy as launcher


class DisplayModeTests(unittest.TestCase):
    def setUp(self):
        self.originals = {
            name: getattr(game, name)
            for name in (
                "slow_print", "animate_resource", "hit_flash",
                "spell_cast_effect", "make_bar", "closing_credits",
            )
        }

    def tearDown(self):
        for name, function in self.originals.items():
            setattr(game, name, function)

    def test_standard_choice_keeps_game_handlers_unchanged(self):
        with patch("builtins.input", side_effect=["1"]), contextlib.redirect_stdout(io.StringIO()):
            choice = launcher.choose_display_mode()

        self.assertEqual(choice, "standard")
        for name, function in self.originals.items():
            self.assertIs(getattr(game, name), function)

    def test_compact_mode_uses_six_character_bar_without_recursion(self):
        with patch("builtins.input", side_effect=["2"]), contextlib.redirect_stdout(io.StringIO()):
            choice = launcher.choose_display_mode()

        self.assertEqual(choice, "compact")
        self.assertEqual(game.make_bar(5, 10), "███░░░")

    def test_compact_print_wraps_long_lines(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            launcher.compact_print("A long mobile-friendly line that should wrap before the edge.")

        self.assertTrue(all(len(line) <= launcher.COMPACT_TEXT_WIDTH for line in output.getvalue().splitlines()))

    def test_compact_credits_keep_all_original_sections(self):
        output = io.StringIO()
        with patch.object(launcher, "COMPACT_CREDIT_PAUSE", 0), contextlib.redirect_stdout(output):
            launcher.compact_closing_credits()

        credits = output.getvalue()
        self.assertIn(game.GAME_NAME.upper(), credits)
        self.assertIn("Created by: Bellatrix Games", credits)
        self.assertIn("Game Over", credits)
        self.assertIn("Goodbye, apprentice!", credits)


if __name__ == "__main__":
    unittest.main()
