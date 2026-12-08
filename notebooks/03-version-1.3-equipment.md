# Version 1.3 — Equipment

**Goal:** Add loot and persistent character builds without destabilizing the existing level-up stats.

**Estimate:** About two weeks; medium–high effort.

## Equipment slots and sample items

| Slot | Example | Example bonuses |
|---|---|---|
| Weapon | Apprentice Wand | +1 attack damage |
| Weapon | Crystal Staff | +3 spell damage, +5 maximum mana |
| Weapon | Void Scepter | +4 spell damage, chance to apply a status effect |
| Robe | Apprentice Robes | +3 maximum HP |
| Robe | Archmage Cloak | +10 maximum HP, +2 maximum mana |
| Robe | Frostwoven Mantle | +5 maximum HP, improved freeze effect |

Treat values above as balancing proposals, not final numbers. Add an item acquisition/equipment menu before adding many drop tables.

## Data model

Store item definitions separately from the player's selected items. Store equipped item names in the save file; derive effective bonuses from those names. This avoids applying the same bonus repeatedly every time an item is equipped or a save is loaded.

```python
EQUIPMENT_ITEMS = {
    "Apprentice Wand": {"slot": "weapon", "attack": 1},
    "Crystal Staff": {"slot": "weapon", "spell_damage": 3, "max_mana": 5},
    "Void Scepter": {"slot": "weapon", "spell_damage": 4},
    "Apprentice Robes": {"slot": "robe", "max_hp": 3},
    "Archmage Cloak": {"slot": "robe", "max_hp": 10, "max_mana": 2},
    "Frostwoven Mantle": {"slot": "robe", "max_hp": 5, "freeze_bonus": 1},
}

equipment = {"weapon": None, "robe": None}


def equipment_bonus(stat):
    return sum(
        EQUIPMENT_ITEMS[item].get(stat, 0)
        for item in equipment.values()
        if item in EQUIPMENT_ITEMS
    )


def effective_max_hp():
    return mage.max_hp + equipment_bonus("max_hp")


def effective_max_mana():
    return mage.max_mana + equipment_bonus("max_mana")
```

The existing code reads `mage.max_hp` / `mage.max_mana` throughout healing, bars, and recovery. To avoid subtle bugs, introduce a deliberate effective-stat boundary and update all relevant reads together, or initially limit equipment bonuses to damage. Do not update only the display bar while leaving healing caps on base HP.

## Equip operation

```python
def equip_item(name):
    item = EQUIPMENT_ITEMS.get(name)
    if item is None:
        slow_print("Unknown equipment.")
        return False
    equipment[item["slot"]] = name
    slow_print(f"Equipped {name}.")
    return True
```

In a complete implementation, check that the player owns the item before equipping it. Keep an inventory of owned equipment distinct from currently equipped items.

## Loot and progression

Start with a low, configurable boss-drop chance and a small set of items. Avoid dropping duplicates endlessly; either allow duplicates intentionally or exclude owned items from the eligible drop list. Add equipment to save/load and the status display.

## Acceptance checklist

- Equipment persists through save/load and restart.
- Equipping/replacing an item never stacks its stat bonus more than once.
- Unequipping restores the expected effective stats and never leaves HP/mana above their new caps.
- Shop, boss rewards, and status messages clearly distinguish owned from equipped items.
- Test interactions with level-ups, milestone rewards, healing, and full resource recovery.
