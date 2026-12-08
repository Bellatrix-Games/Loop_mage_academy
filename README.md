# Lazerus: The Academy Trials

**Lazerus: The Academy Trials** is a text-based Python adventure about an apprentice mage caught in the schemes of a dead warlock. Explore the Academy, battle monsters and 15 campaign bosses, develop your spells and character, and shape the ending of Lazerus's story.

## Features

- 15-boss campaign with escalating encounters
- Optional Endless Ascendant Mode after completing the campaign
- Turn-based combat with spells, items, status effects, bosses, and phase-two attacks
- Monster exploration encounters and random rewards
- Spell learning, upgrades, family training, potions, and combat scrolls
- Leveling, EXP, gems, HP, and mana progression
- A branching Lazerus story arc with companion choices and multiple campaign endings
- Rebranded title, opening sequence, dialogue, and closing credits
- Choice of Standard or Compact display mode when starting the game

## Requirements

- Python 3
- A terminal or command prompt

No third-party packages are required.

## How to Run

Clone the repository, enter it, and start the launcher:

```bash
git clone https://github.com/Bellatrix-Games/Loop_mage_academy.git
cd Loop_mage_academy
python loop_mage_academy.py
```

The launcher asks which display mode to use:

- **Standard** — animated text and full-size status bars
- **Compact** — mobile-friendly wrapped text, shorter status bars, and reduced animation

You can also run `python lazerus_the_academy_trials.py` directly; this starts Standard presentation without the display-mode menu.

## How to Play

Enter the number for the menu option you want and press Enter.

1. **Explore the Hallway** — Encounter monsters or receive Lazerus banter during a quiet moment.
2. **Visit the Shop** — Buy potions and scrolls or upgrade a known spell.
3. **Attend Lessons** — Learn spells, unlock Fireball and Ice Shard upgrades, or train an existing family.
4. **Face the Boss** — Challenge the next boss in the campaign or Ascendant progression.
5. **Rest** — Restore all HP and mana.
6. **View Status** — Check your level, EXP, resources, inventory, spells, training, and boss progress.
7. **Quit Game** — Exit and view the closing credits.

## Story and Companion Updates

Lazerus now joins the game as a returning dead warlock with a personal motivation: uncovering the truth behind the soul vat that brought him back. His dialogue evolves across the campaign, especially after key boss battles.

Players can respond to key questions with choices that encourage, tease, or challenge Lazerus. At the end of the campaign, Lazerus offers three paths: accept a second chance, seek the truth and pursue it, or demand control over his fate.

## Recent Updates

- Rebranded the game as **Lazerus: The Academy Trials**.
- Added an opening Lazerus introduction and companion presence.
- Added quiet-hallway and spell-learning banter.
- Added boss-specific story dialogue at important campaign milestones.
- Added companion response choices after bosses 4 and 11.
- Added a final campaign-ending choice sequence with three outcomes.
- Added the option to continue into Endless Ascendant Mode after the selected ending.
- Updated the credits and title presentation.
- Kept `loop_mage_academy.py` as the playable launcher and `lazerus_the_academy_trials.py` as the game module.
- Added startup display choices for **Standard** and **Compact** modes.
- Added mobile-friendly text wrapping and shorter resource bars in Compact mode.
- Preserved the full closing credits in both display modes, with configurable Compact-mode delays.
- Fixed Compact mode status-bar handling so it uses the original bar renderer safely without recursion.
- Added display-mode smoke tests for startup selection, compact bars, text wrapping, and credits.

## Credits

Created by **Bellatrix Games**.
