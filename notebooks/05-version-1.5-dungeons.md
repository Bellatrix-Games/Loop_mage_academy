# Version 1.5 — Dungeon Floors

**Goal:** Turn exploration into selectable, themed areas with unique enemies, loot, and floor bosses.

**Estimate:** About three weeks; high effort.

## Proposed areas

1. Academy Basement
2. Academy Library
3. Crystal Caverns
4. Forbidden Observatory

Each area should define its encounter pool, loot pool, and boss. Add one floor at a time and tune it against the player's expected level and equipment.

## Content configuration

```python
DUNGEONS = {
    "Academy Basement": {
        "monsters": ["Goblin", "Skeleton"],
        "boss": "Basement Warden",
        "loot": ["Apprentice Wand", "Potion"],
        "unlock_bosses_defeated": 0,
    },
    "Academy Library": {
        "monsters": ["Skeleton", "Dark Mage"],
        "boss": "Inkbound Scribe",
        "loot": ["Scroll of Frost", "Archmage Cloak"],
        "unlock_bosses_defeated": 3,
    },
    "Crystal Caverns": {
        "monsters": ["Crystal Golem"],
        "boss": "Crystal Hydra",
        "loot": ["Crystal Staff", "Frostwoven Mantle"],
        "unlock_bosses_defeated": 6,
    },
    "Forbidden Observatory": {
        "monsters": ["Void Watcher"],
        "boss": "Void Oracle",
        "loot": ["Void Scepter"],
        "unlock_bosses_defeated": 10,
    },
}
```

The example refers to monsters/items not yet defined; add their full stats and rewards before enabling those entries. Keep the existing campaign bosses as a separate progression track unless the design explicitly replaces them.

## Floor selection and encounter flow

Add an area-selection menu that lists only unlocked floors. Selecting a floor should use that floor's encounter table rather than the global `MONSTERS` list. Store the selected floor only if it represents persistent progress; otherwise keep it as temporary exploration state. Give each floor boss a clear unlock/defeat rule and avoid accidentally advancing the main campaign boss counter when a dungeon boss is defeated.

## Acceptance checklist

- Locked floors cannot be entered through normal menu choices.
- Each floor selects only from its configured enemy/loot pool.
- Dungeon boss rewards and campaign boss progression remain distinct.
- New enemies and bosses are balanced and have complete data.
- Save/load preserves unlocked/cleared floors if those are persistent features.
- Test escape, defeat, victory, and reward behavior on every floor.
