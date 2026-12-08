# Version 1.2 — Mage Specializations

**Goal:** Give players distinct approaches to combat through a level-up choice.

**Estimate:** About two weeks; medium effort.

## Specializations

| Specialization | Starting passive | Design note |
|---|---|---|
| Pyromancer | +20% Fireball-family damage; Fireball burn lasts one additional turn | Apply only to fire-family spells, not every damage source. |
| Cryomancer | Freeze effects weaken the enemy for one additional attack | Keep the duration rule consistent with the existing `enemy_frozen_turns` counter. |
| Arcanist | +25% mana regeneration | Use fractional accumulation or a clearly documented rounding rule; rounding 1.25 up every turn would actually grant +100%. |

## Level-up choice

Offer the specialization selection once, at level 5. Persist the selected specialization in the save file and leave it unset until chosen.

```python
SPECIALIZATIONS = ("Pyromancer", "Cryomancer", "Arcanist")


def choose_specialization():
    if player.get("specialization"):
        return
    slow_print("Choose your specialization:")
    for number, name in enumerate(SPECIALIZATIONS, 1):
        slow_print(f"{number}. {name}")
    choice = ask("Choose 1, 2, or 3")
    if choice.isdigit() and 1 <= int(choice) <= len(SPECIALIZATIONS):
        player["specialization"] = SPECIALIZATIONS[int(choice) - 1]
        slow_print(f"✨ You are now a {player['specialization']}!")

# At the end of level_up():
if self.level >= 5 and not player.get("specialization"):
    choose_specialization()
```

Initialize `player["specialization"] = None` in new-game reset and add it to Version 1.1 save/load.

## Put bonuses at shared combat hooks

Avoid adding separate class conditionals to every spell. Add one helper around damage calculation, and apply duration bonuses where the freeze/burn counters are assigned.

```python
def apply_specialization_damage(spell, damage):
    if player.get("specialization") == "Pyromancer" and spell.startswith("Fireball"):
        return int(damage * 1.20)
    return damage

# In cast_spell(), after rolling damage:
damage = apply_specialization_damage(spell, damage)

# When applying Ice Shard's freeze in battle():
freeze_turns = 2 if player.get("specialization") == "Cryomancer" else 1
enemy_frozen_turns = max(enemy_frozen_turns, freeze_turns)
```

For Arcanist, accumulate fractional regeneration rather than rounding each turn:

```python
# Initialize/reset and save this field as 0.0.
player.setdefault("mana_regen_fraction", 0.0)


def recover_turn_mana():
    amount = 1.0
    if player.get("specialization") == "Arcanist":
        amount *= 1.25
    player["mana_regen_fraction"] += amount
    whole_points = int(player["mana_regen_fraction"])
    player["mana_regen_fraction"] -= whole_points
    mage.recover_mana(whole_points)
```

Use `recover_turn_mana()` in place of the current end-of-turn `mage.recover_mana(1)` call. Ensure the fractional remainder does not accumulate beyond maximum mana; clear it while mana is full if that is the chosen design.

## New lesson trees and class-specific spells

After the core passive bonuses are balanced, add a small number of spells gated by specialization. Keep spell definitions in `SPELL_DATA`, but make the classroom filter available lessons by the selected specialization. Do not make a class-exclusive spell appear purchasable to other classes.

## Acceptance checklist

- A specialization can be selected once and survives save/load.
- Each bonus affects only its intended behavior.
- Non-specialized characters retain current combat behavior.
- Leveling through level 5 does not prompt repeatedly after load.
- Test damage, freeze duration, and mana regeneration over multiple turns, including at the mana cap.
