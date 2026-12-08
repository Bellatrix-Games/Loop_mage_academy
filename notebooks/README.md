# LoopMage Academy — Development Notebooks

A practical, staged roadmap for evolving the current single-file Python game without attempting a rewrite. These notebooks are planning and implementation guides; the examples are focused excerpts, not a feature-complete patch to `loop_mage_academy.py`.

## Start here

1. [Roadmap overview and release plan](README.md)
2. [Version 1.1 — Quality of Life](01-version-1.1-quality-of-life.md)
3. [Version 1.2 — Mage Specializations](02-version-1.2-specializations.md)
4. [Version 1.3 — Equipment](03-version-1.3-equipment.md)
5. [Version 1.4 — Quests](04-version-1.4-quests.md)
6. [Version 1.5 — Dungeon Floors](05-version-1.5-dungeons.md)

## Current project context

The game currently has a single Python entry point, global player and progression state, combat, spell learning/upgrades, bosses, shops, and Endless Ascendant Mode. The roadmap favors small additions to those systems first. As the feature set grows, extracting persistence, progression, and content into separate modules is a sensible later refactor—not a prerequisite for Version 1.1.

## Guiding principles

- Implement and test one release increment at a time.
- Keep saves at safe points (the main hall), not in the middle of combat.
- Derive equipment-adjusted stats rather than repeatedly adding/removing bonuses from base stats.
- Keep campaign boss progress distinct from lifetime and Ascendant statistics.
- Treat the code snippets as starting points: integrate them at the named hooks and run the test checklist before release.

