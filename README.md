# Lazerus: The Academy Trials

## Download the Game

**[Download the game from the main branch (ZIP)](https://github.com/Bellatrix-Games/lazerus_the_academy_trials/archive/refs/heads/main.zip)**

Extract the ZIP and follow the [Download and Play](#download-and-play)
instructions below. Other branches are for development and may contain
unfinished changes.

## About the Game

**Lazerus: The Academy Trials** is a text-based RPG where you play as the
apprentice of Lazerus, a warlock who has returned from death. Explore the
Academy, learn and upgrade spells, fight monsters, and face 15 campaign bosses
as Lazerus seeks vengeance. After the campaign, you can continue into the
optional Endless Ascendant Mode.

Play by choosing numbered options in a terminal; no graphics or third-party
Python packages are required.

## Features

- 15-boss campaign with escalating encounters
- Optional Endless Ascendant Mode after completing the campaign
- Turn-based combat with spells, items, status effects, bosses, and phase-two attacks
- Monster exploration encounters and random rewards
- Spell learning, upgrades, family training, potions, and combat scrolls
- Leveling, EXP, gems, HP, and mana progression
- A manual save slot and a separate boss-victory autosave
- Achievements, critical hits, and combat recaps
- An optional tutorial and adjustable animation speed
- Lazerus's opening story, robe-related mishap, and companion banter throughout the campaign
- Rebranded title, dialogue, and closing credits
- Choice of Standard or Compact display mode when starting the game

The Academy's roaming monsters include the Grimoire Gremlin, Soul-Vat Skeleton, Hexfang Wolf, Cinderhide Orc, and Rogue Arcanist.

## Requirements

- Python 3
- A terminal or command prompt

No third-party packages are required.

## Download and Play

There are no packaged releases yet. Download the source code and run it with
Python:

1. [Download the repository as a ZIP](https://github.com/Bellatrix-Games/lazerus_the_academy_trials/archive/refs/heads/main.zip)
   and extract it, or clone it with Git:

   ```bash
   git clone https://github.com/Bellatrix-Games/lazerus_the_academy_trials.git
   ```

2. Open a terminal in the extracted or cloned folder.
3. Run:

```bash
python3 lazerus_the_academy_trials.py
```

On Windows, use `py lazerus_the_academy_trials.py` if `python3` is not
available. On a mobile Python app, open and run
`lazerus_the_academy_trials.py` from the extracted folder.

The game asks which display mode to use:

- **Standard** — animated text, spell effects, boss warnings, and full-size status bars;
  choose normal, fast, or instant animation speed
- **Compact** — mobile-friendly wrapped text and shorter status bars; the opening story appears gradually in short sections you advance with Enter, and spell and boss animations are skipped

After naming your apprentice, you can choose to view or skip a quick tutorial.
Combat recaps show damage dealt, rewards, and achievements earned during the battle.
Damage is capped at the enemy's remaining HP, including damage from burn and reflected attacks.

## How to Play

Enter the number for the menu option you want and press Enter.

1. **Explore the Hallway** — Encounter monsters or receive Lazerus banter during a quiet moment.
2. **Visit the Shop** — Buy potions and scrolls or upgrade a known spell.
3. **Attend Lessons** — Learn spells, unlock Fireball and Ice Shard upgrades, or train an existing family.
4. **Face the Boss** — Challenge the next boss in the campaign or Ascendant progression.
5. **Rest** — Restore all HP and mana.
6. **View Status** — Check your level, EXP, resources, inventory, spells, training, and boss progress.
7. **Quit Game** — Exit and view the closing credits.
8. **Save Game** — Save current progress in the manual slot.
9. **Load Game** — Replace current progress with a manual or boss autosave.

Manual saving is available in the main hall, not during battles. The manual
save is stored as `lazerus_save.json` in the directory where you run the game;
saving again overwrites it after confirmation. Boss victories also save to
`lazerus_autosave.json`, without changing the manual slot. Choose **Load Game**
in the main hall to restore either slot; if only the autosave exists, it is
selected automatically. Quitting or losing a battle does not autosave.

The final boss is autosaved before the Endless Mode prompt. Loading that save
offers the choice again. Achievements are saved with progress; older game saves
remain compatible. Basic attacks have a 10% critical-hit chance with a random
50–80% bonus, rounded to whole damage with at least one extra point. Lazerus
reacts to the first critical hit and occasionally to later ones.

## Discord Boss Roles

If your Discord server runs the Lazerus boss bot, save your game and use
`/claim-boss-roles` there to upload your manual or boss autosave JSON file. You'll receive one
server role for each campaign boss defeated, including earlier bosses you
haven't claimed yet. The final-boss autosave can be used immediately after winning.

These are Discord **server roles**, not profile badges. Saves are editable, so
roles are for fun rather than verified proof of victory. Your uploaded save is
shared with Discord and the bot operator; the bot does not store it.

<details>
<summary>Set up the self-hosted Discord bot</summary>

The game itself still needs no extra packages. To run the optional bot:

1. Create a bot application in the [Discord Developer Portal](https://discord.com/developers/applications).
   Invite it to your server with the `bot` and `applications.commands` scopes
   and **Manage Roles** permission. Never share or commit its bot token.
2. Enable Discord's Developer Mode and copy your server ID. In Server Settings,
   place the bot's role above the boss roles it will create. Keep the bot
   online whenever players need to claim roles.
3. From the game folder, install the bot dependency and start it (use a
   virtual environment if preferred):

   ```bash
   python3 -m pip install -r discord_bot/requirements.txt
   export DISCORD_BOT_TOKEN="your-bot-token"
   export DISCORD_GUILD_ID="your-server-id"
   python3 -m discord_bot.boss_roles
   ```

   On Windows PowerShell, use `py` instead of `python3`, and set the variables
   with `$env:DISCORD_BOT_TOKEN = "your-bot-token"` and
   `$env:DISCORD_GUILD_ID = "your-server-id"`.
4. A server manager runs `/setup-boss-roles` once. The bot creates 15 roles
   without permissions; check that its role is above them. Players can then
   use `/claim-boss-roles` with their latest save.

The bot serves one server per configuration. Keep `discord_boss_roles.json`
in the game folder across restarts: it records the server and role IDs, not
player saves. If a role is deleted, run `/setup-boss-roles` again to recreate
it. Do not delete the configuration file while the roles still exist, or
setup will create duplicates. Existing roles are never removed when a player
uploads an older save.

</details>

## Spell Progression

The shop increases a damage spell's range by 1 for 12 gems. Classroom training increases the damage of a Fireball or Ice Shard family by 1 per level, with the price increasing as it levels up. When you learn the next spell tier, it replaces the previous spell and retains its shop upgrades and family training; the classroom previews the resulting damage and mana cost.

Each defeated hallway monster has a 1% chance to drop an old spellbook until you find one. Keep it until you have learned Fireball or Ice Shard, then use it in the classroom for one free training level in a family of your choice. The book is consumed, and no more drop during that playthrough. Paid training after that costs the normal price for the new level. The book and its use are saved with your progress.

## Story and Companion Updates

Lazerus is a warlock who died after tripping over his robes and falling into a vat of souls left behind by **The Celestial Devourer**, the Academy's final boss. Returned from death, he intends to cheat death and get vengeance, with the player as his apprentice. He comments during exploration, lessons, victories, and boss encounters.

## Updates Coming Soon

These are planned targets, not guaranteed release dates. Updates will be reviewed before being added to the game.

- **January 4, 2027:** Level 5 specializations: Pyromancer, Cryomancer, and Arcanist.
- **January 18, 2027:** Equipment slots, items, and rare boss drops.
- **February 1, 2027:** Quests with progress tracking and rewards.
- **February 15, 2027:** Dungeons, floors, and unique encounters.
- **March 1, 2027:** Integration, playtesting, balancing, and polish.

## Recent Updates

- Added achievements, critical hits, combat recaps, a boss autosave, an optional
  tutorial, and animation speed choices.
- Added carried-over bonus previews and a rare spellbook for one free family training level.
- Added manual save/load and corrected spell upgrades, burn, freeze, and the Endless Mode prompt.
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
