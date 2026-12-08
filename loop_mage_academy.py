"""Launcher for Lazerus: The Academy Trials with startup display choices."""

import textwrap
import time

import lazerus_the_academy_trials as game


COMPACT_TEXT_WIDTH = 40
COMPACT_BAR_SIZE = 6
COMPACT_CREDIT_PAUSE = 0.0

_ORIGINAL_MAKE_BAR = game.make_bar


def compact_print(text, delay=0.02):
    """Print wrapped text immediately for narrow screens."""
    del delay  # Compact mode intentionally skips per-character delays.
    for line in str(text).splitlines() or [""]:
        print(textwrap.fill(
            line,
            width=COMPACT_TEXT_WIDTH,
            break_long_words=False,
            break_on_hyphens=False,
        ))


def compact_bar(current, maximum, size=COMPACT_BAR_SIZE, filled="█", empty="░"):
    """Render a short resource bar using the game's original bar function."""
    return _ORIGINAL_MAKE_BAR(current, maximum, size=size, filled=filled, empty=empty)


def compact_resource(label, old_value, new_value, maximum):
    """Show a resource change without animation."""
    print(f"{label}: {new_value}/{maximum}")


def compact_closing_credits():
    """Keep the complete credits while making their pauses configurable."""
    compact_print(f"\nThanks for playing {game.GAME_NAME}!", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print(f"\n             {game.GAME_NAME.upper()}", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print("\n        Created by: Bellatrix Games", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print("\n             Game Over", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print("\nGoodbye, apprentice!", delay=0)


def enable_compact_mode():
    """Use compact, fast output for narrow/mobile screens."""
    game.slow_print = compact_print
    game.animate_resource = compact_resource
    game.hit_flash = lambda amount, target="enemy": None
    game.spell_cast_effect = lambda spell: None
    game.make_bar = compact_bar
    game.closing_credits = compact_closing_credits


def choose_display_mode():
    """Ask players to choose the standard or compact presentation."""
    print("Choose your display mode:")
    print("1. Standard — animated text and full-size status bars")
    print("2. Compact — wrapped text, short bars, and reduced animation")

    while True:
        choice = input(" > ").strip()
        if choice == "1":
            print("Standard display selected.\n")
            return "standard"
        if choice == "2":
            enable_compact_mode()
            print("Compact display selected.\n")
            return "compact"
        print("Please enter 1 for Standard or 2 for Compact.")


if __name__ == "__main__":
    choose_display_mode()
    game.start_game()
