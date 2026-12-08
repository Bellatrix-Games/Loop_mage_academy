# Roadmap Overview

## Release plan

| Version | Target window* | Main goal | Effort |
|---|---:|---|---|
| 1.1 | Week 1 | Save/load, achievements, critical hits, combat statistics, version display | Low–Medium |
| 1.2 | Week 3 | Pyromancer, Cryomancer, and Arcanist specializations | Medium |
| 1.3 | Week 5 | Weapons, robes, equipment bonuses, and boss drops | Medium–High |
| 1.4 | Week 8 | Academy NPCs, quests, progress, and rewards | High |
| 1.5 | Week 11 | Selectable dungeon floors, themed encounters, loot, and bosses | High |

\*These are planning estimates, not commitments. The schedule assumes one-week implementation increments with time for testing and revision; scope or available time may move dates.

## Recommended priority

1. **Save/load** — preserves a player's progress through the 15-boss campaign.
2. **Equipment** — adds a long-term loot and build progression loop.
3. **Specializations** — makes spell and combat choices more distinct.
4. **Achievements** — inexpensive goals that reward existing progress.
5. **Quests** — adds longer-term objectives and academy characters.
6. **Dungeon floors** — larger content update, best built on the earlier systems.

The immediate next sprint is Version 1.1. Although the original priority list places equipment second, implementing achievements and basic statistics alongside persistence is a smaller, cohesive first release. Avoid starting all five versions at once.

## Version notebooks

- [1.1 — Quality of Life](01-version-1.1-quality-of-life.md)
- [1.2 — Mage Specializations](02-version-1.2-specializations.md)
- [1.3 — Equipment](03-version-1.3-equipment.md)
- [1.4 — Quests](04-version-1.4-quests.md)
- [1.5 — Dungeon Floors](05-version-1.5-dungeons.md)

## Suggested delivery workflow

For each version: agree on the scope → implement the smallest vertical slice → add or run tests → update the player-facing README → tag/release. Keep future-version code out of the game until its version is scheduled.
