"""Launcher for Lazerus: The Academy Trials with startup display choices."""

import lazerus_the_academy_trials as game


def choose_display_mode():
    """Let players choose standard presentation or a compact, fast mode."""
    print(f"✨ Welcome to {game.GAME_NAME}!")
    print("Choose your display mode:")
    print("1. Standard — animated effects and full-size status bars")
    print("2. Compact — mobile-friendly output, shorter bars, and no animation delays")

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


def enable_compact_mode():
    """Reduce animation and status-bar output for narrow/mobile screens."""
    game.slow_print = lambda text, delay=0.02: print(text)
    game.animate_resource = lambda label, old, new, maximum: print(
        f"{label}: {new}/{maximum}"
    )
    game.hit_flash = lambda amount, target="enemy": None
    game.spell_cast_effect = lambda spell: None

    original_make_bar = game.make_bar

    def compact_bar(current, maximum, size=6, filled="█", empty="░"):
        return original_make_bar(current, maximum, size, filled, empty)

    game.make_bar = compact_bar
    game.time.sleep = lambda _seconds: None


if __name__ == "__main__":
    choose_display_mode()
    game.start_game()
