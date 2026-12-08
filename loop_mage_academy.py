"""Launcher for Lazerus: The Academy Trials with startup display choices."""

import lazerus_the_academy_trials as game


def enable_compact_mode():
    """Use compact, fast output for narrow/mobile screens."""
    def compact_print(text, delay=0.02):
        print(text)

    def compact_resource(label, old_value, new_value, maximum):
        print(f"{label}: {new_value}/{maximum}")

    original_make_bar = game.make_bar

    def compact_bar(current, maximum, size=6, filled="█", empty="░"):
        return original_make_bar(current, maximum, size=size, filled=filled, empty=empty)

    game.slow_print = compact_print
    game.animate_resource = compact_resource
    game.hit_flash = lambda amount, target="enemy": None
    game.spell_cast_effect = lambda spell: None
    game.make_bar = compact_bar
    game.closing_credits = lambda: print(
        f"\nThanks for playing {game.GAME_NAME}!\nGoodbye, apprentice!"
    )


def choose_display_mode():
    """Ask players to choose the standard or compact presentation."""
    print("Choose your display mode:")
    print("1. Standard — animated text and effects")
    print("2. Compact — instant text, reduced effects, and shorter status bars")

    while True:
        choice = input(" > ").strip()
        if choice == "1":
            print("Standard display selected.\n")
            return
        if choice == "2":
            enable_compact_mode()
            print("Compact display selected.\n")
            return
        print("Please enter 1 for Standard or 2 for Compact.")


if __name__ == "__main__":
    choose_display_mode()
    game.start_game()
