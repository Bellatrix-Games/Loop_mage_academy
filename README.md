# LoopMage Academy

LoopMage Academy is a text-based Python adventure where you play as an apprentice mage exploring the Academy. Battle monsters, earn gems and experience, learn spells, buy supplies, and defeat the Shadow Lord to complete the trial.

## Requirements

- Python 3
- A terminal or command prompt

No third-party packages are required.

## How to run

Clone the repository, enter it, and start the game:

```bash
git clone https://github.com/Bellatrix-Games/Loop_mage_academy.git
cd Loop_mage_academy
python loop_mage_academy.py
```

## How to play

Enter the number for the menu option you want and press Enter.

1. **Explore the Hallway** — Encounter a random monster or find an empty hallway.
2. **Visit the Shop** — Buy potions and scrolls or upgrade known spells.
3. **Attend Lessons** — Learn new spells using gems.
4. **Open Door** — Find gems or enter battle with a random monster.
5. **Face the Boss** — Challenge the Shadow Lord.
6. **Rest** — Restore all HP and mana.
7. **Quit Game** — Exit and see the closing credits.

## Combat

During battle, choose one of these actions:

- **Cast Spell** — Use one of the spells you know.
- **Attack** — Deal random physical damage.
- **Use Item** — Drink a potion or use a scroll.
- **Run** — Escape from regular encounters. Running is not allowed against the final boss.

Enemies attack after every completed turn. You recover one mana after an enemy attack.

## Monsters

| Monster | HP | Attack | Reward |
|---|---:|---:|---:|
| Goblin | 6 | 2 | 3 |
| Skeleton | 8 | 3 | 4 |
| Wolf | 10 | 4 | 5 |
| Orc | 14 | 5 | 7 |
| Dark Mage | 16 | 6 | 8 |

Defeating monsters grants experience and gems. The boss has 40 HP, attacks for 7 damage, and grants 20 experience and gems.

## Spells

You begin by knowing **Spark**. Additional spells can be learned in the Spell Classroom:

- **Advanced Spark** — An upgrade that replaces Spark.
- **Fireball** — A powerful damage spell.
- **Ice Shard** — An icy damage spell.
- **Reflect** — Deflect an enemy's attack back at it.
- **Dodge** — Avoid the next enemy attack.
- **Minor Mend** — Restore 10% of maximum HP.
- **Greater Restore** — Restore 20% of maximum HP. Requires Minor Mend first and replaces it.

Damage spells consume mana, but their exact damage is randomized within a spell's range. Spell upgrades available in the shop increase a spell's minimum and maximum damage.

## Items

- **Potion** — Restores up to 40% of maximum HP.
- **Scroll of Flames** — Deals 6–10 damage.
- **Scroll of Frost** — Deals 5–8 damage.
- **Scroll of Thunder** — Deals 7–12 damage.

## Progression

Defeating monsters gives EXP and gems. EXP advances your level and restores HP and mana after each level-up. Gems can be spent on potions, scrolls, lessons, and spell upgrades.

If you are defeated, you can restart or quit. Restarting resets the mage's level, gems, inventory, and spell upgrades.

## Winning

Defeat the **Shadow Lord** to complete the Academy Trial and win the game.

## Credits

Created by Bellatrix Games.