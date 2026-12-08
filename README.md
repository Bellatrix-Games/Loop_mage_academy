# Lazerus: The Academy Trials

**Lazerus: The Academy Trials** is a text-based Python adventure about a returning warlock and his apprentice. Explore the Academy, battle monsters and 15 campaign bosses, develop your spells and character, and help Lazerus cheat death and pursue his vengeance.

## Features

- 15-boss campaign with escalating encounters
- Optional Endless Ascendant Mode after completing the campaign
- Turn-based combat with spells, items, status effects, bosses, and phase-two attacks
- Monster exploration encounters and random rewards
- Spell learning, upgrades, family training, potions, and combat scrolls
- Leveling, EXP, gems, HP, and mana progression
- Save/load, achievement tracking, and a 10% critical-hit chance on basic attacks
- Lazerus's opening story, robe-related mishap, and companion banter throughout the campaign
- Rebranded title, dialogue, and closing credits
- Choice of Standard or Compact display mode when starting the game

The Academy's roaming monsters include the Grimoire Gremlin, Soul-Vat Skeleton, Hexfang Wolf, Cinderhide Orc, and Rogue Arcanist.

## Requirements

- Python 3
- A terminal or command prompt

No third-party packages are required.

## How to Run

Clone the repository, enter it, and start the game:

```bash
git clone https://github.com/Bellatrix-Games/Loop_mage_academy.git
cd Loop_mage_academy
python lazerus_the_academy_trials.py
```

The game asks which display mode to use:

- **Standard** — animated text and full-size status bars
- **Compact** — mobile-friendly wrapped text, shorter status bars, and reduced animation

## How to Play

Enter the number for the menu option you want and press Enter.

1. **Explore the Hallway** — Encounter monsters or receive Lazerus banter during a quiet moment.
2. **Visit the Shop** — Buy potions and scrolls or upgrade a known spell.
3. **Attend Lessons** — Learn spells, unlock Fireball and Ice Shard upgrades, or train an existing family.
4. **Face the Boss** — Challenge the next boss in the campaign or Ascendant progression.
5. **Rest** — Restore all HP and mana.
6. **View Status** — Check your level, EXP, resources, inventory, spells, training, and boss progress.
7. **Quit Game** — Exit and view the closing credits.
8. **Save Game** — Save progress to `savegame.json`.
9. **Load Game** — Replace your current progress with a saved game.

Saves are manual and use one slot in the directory where you run the game. Saving over an existing file and loading over current progress both require confirmation. Achievements appear in the status screen and are saved with your progress.

Basic attacks have a 10% chance to critically hit, applying a random 50–80% damage bonus. Damage is rounded to whole points, with at least one extra point on a critical hit; this can make the displayed percentage larger for very small attacks.
Your first critical hit unlocks an achievement and earns a sarcastic comment from Lazerus; he may comment on later critical hits too.

## Story and Companion Updates

Lazerus is a warlock who died after tripping over his robes and falling into a vat of souls left behind by the final boss. Returned from death, he intends to cheat death and get vengeance, with the player as his apprentice. He comments during exploration, lessons, victories, and boss encounters.

## Updates Coming Soon

These are planned targets, not guaranteed release dates. Updates will be reviewed before being added to the game.

- **December 21, 2026:** Save/load, achievements, and critical hits with Lazerus's reactions.
- **January 4, 2027:** Level 5 specializations: Pyromancer, Cryomancer, and Arcanist.
- **January 18, 2027:** Equipment slots, items, and rare boss drops.
- **February 1, 2027:** Quests with progress tracking and rewards.
- **February 15, 2027:** Dungeons, floors, and unique encounters.
- **March 1, 2027:** Integration, playtesting, balancing, and polish.

## Recent Updates

- Rebranded the game as **Lazerus: The Academy Trials**.
- Added Lazerus's introduction, robe-related origin story, and companion banter.
- Added dialogue during exploration, lessons, victories, and boss milestones.
- Updated the credits and title presentation.
- Combined the game and display-mode startup into `lazerus_the_academy_trials.py`.
- Added startup choices for **Standard** and **Compact** display modes.
- Added mobile-friendly text wrapping and shorter resource bars in Compact mode.
- Preserved the full closing credits in both display modes, with configurable Compact-mode delays.

## Credits

Created by **Bellatrix Games**.
