# Version 1.1 — Quality of Life

**Goal:** Make the game feel richer without changing its core combat or progression.

**Estimate:** About one week; low–medium effort.

## Scope

- Save and load using `savegame.json` from the main hall.
- Track combat and progression statistics.
- Unlock and display achievements.
- Add a 10% critical-hit chance to the physical Attack action.
- Show a game version on the title screen.

## Save/load design

Save durable state only, and save at a safe point between encounters. Do not serialize temporary battle state such as enemy HP, active Reflect/Dodge, or an in-progress status effect. Keep a schema version so future releases can migrate or reject incompatible files. Write through a temporary file before replacing the save to reduce the chance of a truncated save.

The following is an integration example for the current global-state design. Add `json`, `os`, and `tempfile` imports. The game variables named below already exist in `loop_mage_academy.py` except `statistics` and `achievements`, which this release introduces.

```python
import json
import os
import tempfile

SAVE_PATH = "savegame.json"
SAVE_VERSION = 1

statistics = {
    "victories": 0,
    "bosses_defeated": 0,
    "ascendant_bosses_defeated": 0,
    "critical_hits": 0,
    "damage_dealt": 0,
}


def save_game():
    data = {
        "version": SAVE_VERSION,
        "player": {
            "name": player["name"],
            "gems": player["gems"],
            "inventory": player["inventory"],
        },
        "mage": {
            "level": mage.level,
            "exp": mage.exp,
            "exp_to_next_level": mage.exp_to_next_level,
            "hp": mage.hp,
            "max_hp": mage.max_hp,
            "mana": mage.mana,
            "max_mana": mage.max_mana,
            "spells": mage.spells,
        },
        "bosses_defeated": bosses_defeated,
        "endless_mode": endless_mode,
        "spell_upgrades": spell_upgrades,
        "spell_training": spell_training,
        "statistics": statistics,
        "achievements": achievements,
    }
    directory = os.path.dirname(os.path.abspath(SAVE_PATH))
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", dir=directory, delete=False
        ) as save_file:
            json.dump(data, save_file, indent=2)
            temp_path = save_file.name
        os.replace(temp_path, SAVE_PATH)
        slow_print("Game saved.")
    except (OSError, TypeError) as error:
        slow_print(f"Could not save game: {error}")
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


def load_game():
    global bosses_defeated, endless_mode
    try:
        with open(SAVE_PATH, "r", encoding="utf-8") as save_file:
            data = json.load(save_file)
        if data.get("version") != SAVE_VERSION:
            slow_print("This save uses an unsupported version.")
            return False
        # Validate top-level sections before mutating live game state.
        if not all(key in data for key in ("player", "mage", "spell_upgrades", "spell_training")):
            raise ValueError("Save is missing required data.")
        saved_player, saved_mage = data["player"], data["mage"]
        if not isinstance(saved_player.get("inventory"), dict):
            raise ValueError("Invalid inventory in save.")
        if not isinstance(saved_mage.get("spells"), list):
            raise ValueError("Invalid spell list in save.")

        player["name"] = str(saved_player.get("name", ""))
        player["gems"] = max(0, int(saved_player["gems"]))
        player["inventory"] = saved_player["inventory"]
        for attribute in (
            "level", "exp", "exp_to_next_level", "hp", "max_hp",
            "mana", "max_mana", "spells",
        ):
            setattr(mage, attribute, saved_mage[attribute])
        bosses_defeated = max(0, int(data["bosses_defeated"]))
        endless_mode = bool(data["endless_mode"])
        for spell, values in data["spell_upgrades"].items():
            if spell in spell_upgrades:
                spell_upgrades[spell].update(values)
        spell_training.update(data["spell_training"])
        statistics.update(data.get("statistics", {}))
        achievements.update(data.get("achievements", {}))
        slow_print("Game loaded.")
        return True
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        slow_print(f"Could not load game: {error}")
        return False
```

This is a teaching example, not complete hostile-file validation. For a public release, validate numeric ranges and inventory contents before applying saved values. Also decide whether a new game should preserve lifetime achievements/statistics; if so, store those separately from run state.

### Main-hall menu integration

Offer save/load only when no battle is active. For example, add menu choices and call `save_game()` / `load_game()` from the corresponding `main_hall()` branches. Only continue from the load branch if `load_game()` returns `True`. Do not call `reset_game()` after loading, because it would erase the restored state.

## Achievements and statistics

```python
ACHIEVEMENT_TEXT = {
    "first_victory": "First Victory — Win a battle.",
    "boss_slayer": "Boss Slayer — Defeat 5 bosses.",
    "archmage": "Archmage — Reach level 10.",
    "endless_survivor": "Endless Survivor — Defeat 3 Ascendant bosses.",
}
achievements = {key: False for key in ACHIEVEMENT_TEXT}


def unlock_achievement(key):
    if key in achievements and not achievements[key]:
        achievements[key] = True
        slow_print(f"🏆 Achievement unlocked: {ACHIEVEMENT_TEXT[key]}")


def award_victory(enemy):
    # Keep the existing reward logic; add these counters alongside it.
    statistics["victories"] += 1
    unlock_achievement("first_victory")
    # Existing EXP and gem reward code follows.
```

At the end of `LoopMage.level_up()`, check `self.level >= 10` and unlock `archmage`. In `boss_battle()`, after a successful boss battle increments `bosses_defeated`, increment the lifetime boss statistic and unlock `boss_slayer` at five. For Ascendants, use the boss number **before or after increment consistently**: an Ascendant is a defeated boss whose number is greater than `len(BOSS_NAMES)`; increment `ascendant_bosses_defeated` only for those and unlock at three. The existing `bosses_defeated` is campaign/sequence progress, so do not substitute it for every lifetime statistic.

## Critical hits and combat statistics

Add this to the existing physical Attack branch in `battle()`. Track actual damage after the critical multiplier, and use the same counter update for spell/item damage if `damage_dealt` is intended to mean all outgoing damage.

```python
CRITICAL_HIT_CHANCE = 0.10

# In action == "2", after selecting the base damage:
crit = random.random() < CRITICAL_HIT_CHANCE
if crit:
    damage *= 2
    statistics["critical_hits"] += 1
    slow_print("💥 Critical hit!")
statistics["damage_dealt"] += damage
slow_print(f"You strike for {damage} damage!")
enemy_hp -= damage
hit_flash(damage)
```

Be explicit in the status screen about whether damage statistics include damage-over-time, spells, scrolls, and reflected damage. Add a statistics/achievement view or show a compact summary in `show_status()`.

## Version display

Define a `GAME_VERSION = "1.1.0"` constant and include it in the welcome/title message. Update the version only when preparing the release.

## Acceptance checklist

- Saving and loading at the hall round-trips level, resources, spells, inventory, gems, boss progress, upgrades, training, and Endless Mode.
- Missing, malformed, or incompatible saves report an error without crashing or partially replacing live state.
- A fresh run can start when no save exists; defeat/restart behavior remains unchanged.
- Critical hits occur at the configured chance and only affect the intended attack type.
- Each achievement unlocks once, at its correct milestone, and persists after reload.
- Status, README, and title version agree.
