# LoopMage Academy

LoopMage Academy is a text-based Python adventure where you play as an apprentice mage exploring the Academy. Battle monsters, earn gems and experience, learn spells, buy supplies, defeat 15 campaign bosses, and optionally continue in Endless Ascendant Mode.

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
3. **Attend Lessons** — Learn new spells or train Fireball and Ice Shard using gems.
4. **Face the Boss** — Challenge the next campaign boss or Ascendant boss.
5. **Rest** — Restore all HP and mana.
6. **View Status** — Check your level, resources, spells, training, and boss progress.
7. **Quit Game** — Exit and see the closing credits.

## Combat

During battle, choose one of these actions:

- **Cast Spell** — Use one of the spells you know.
- **Attack** — Deal random physical damage.
- **Use Item** — Drink a potion or use a scroll.
- **Run** — Escape from regular encounters. Running is not allowed against bosses.

Enemies attack after every completed turn. You recover one mana after an enemy attack.

## Monsters

| Monster | HP | Attack | Reward |
|---|---:|---:|---:|
| Goblin | 6 | 2 | 4 EXP + 4 gems |
| Skeleton | 8 | 3 | 6 EXP + 6 gems |
| Wolf | 10 | 4 | 8 EXP + 8 gems |
| Orc | 14 | 5 | 12 EXP + 12 gems |
| Dark Mage | 16 | 6 | 16 EXP + 16 gems |

## Bosses

The campaign contains 15 bosses. Bosses have a second phase at half HP or less, which permanently increases their attack by 2 for the remainder of the fight.

### Campaign Bosses

| No. | Boss | HP | Attack | Reward (EXP + gems) | Special Ability |
|---:|---|---:|---:|---:|---|
| 1 | Shadow Lord | 40 | 7 | 30 + 30 | Cinder blast; damages and applies burn |
| 2 | The Ashen Knight | 50 | 8 | 38 + 38 | Crushing strike; deals extra damage |
| 3 | Frostfang the Eternal | 60 | 9 | 46 + 46 | Frost attack; weakens the mage's next action |
| 4 | The Crystal Tyrant | 70 | 10 | 54 + 54 | Mana-draining curse |
| 5 | Dread Alchemist | 80 | 11 | 62 + 62 | Cinder blast; damages and applies burn |
| 6 | The Stormbound King | 90 | 12 | 70 + 70 | Crushing strike; deals extra damage |
| 7 | Abyssal Warden | 100 | 13 | 78 + 78 | Mana-draining curse |
| 8 | The Lich Sovereign | 110 | 14 | 86 + 86 | Frost attack; weakens the mage's next action |
| 9 | The Academy's First Mage | 120 | 15 | 94 + 94 | Cinder blast; damages and applies burn |
| 10 | The Void Matriarch | 130 | 16 | 102 + 102 | Mana-draining curse |
| 11 | The Iron Colossus | 140 | 17 | 110 + 110 | Crushing strike; deals extra damage |
| 12 | The Thorned Queen | 150 | 18 | 118 + 118 | Frost attack; weakens the mage's next action |
| 13 | The Eclipsed Twin | 160 | 19 | 126 + 126 | Cinder blast; damages and applies burn |
| 14 | The Primordial Dragon | 170 | 20 | 134 + 134 | Crushing strike; deals extra damage |
| 15 | The Celestial Devourer | 180 | 21 | 142 + 142 | Mana-draining curse; the final and strongest boss |

Boss special abilities have a 35% chance to trigger. Reflect can block and reflect one incoming boss attack; a reflected attack does not trigger the boss's special ability.

Every third boss victory before the final boss grants +5 maximum HP, +2 maximum mana, one potion, and full recovery.

### Endless Ascendants

Defeating the Celestial Devourer completes the 15-boss campaign. The player may then enter Endless Ascendant Mode, where infinitely scaling Shadow Lord Ascendants continue the challenge. Ascendants gain 10 HP, 1 attack, and 8 EXP/gems for each boss after the campaign and cycle through the existing special abilities.

## Spells

You begin by knowing **Spark**. Additional spells can be learned in the Spell Classroom:

- **Advanced Spark** — A more powerful version that replaces Spark.
- **Fireball** — A powerful damage spell that can burn enemies.
- **Fireball II / III** — Higher-tier Fireball lessons.
- **Ice Shard** — An icy damage spell that can weaken enemies.
- **Ice Shard II / III** — Higher-tier Ice Shard lessons.
- **Reflect** — Reflect the next enemy attack back at the enemy.
- **Dodge** — Avoid the next enemy attack.
- **Minor Mend** — Restore 10% of maximum HP.
- **Greater Restore** — Immediately restore HP to full. Requires Minor Mend first and replaces it.

Fireball and Ice Shard can be retrained repeatedly in the Spell Classroom. Training increases the damage of every tier in that spell family.

Damage spells consume mana, and exact damage is randomized within a spell's range. Shop upgrades increase a spell's minimum and maximum damage.

## Items

- **Potion** — Restores up to 40% of maximum HP and never heals beyond full HP.
- **Scroll of Flames** — Deals 6–10 damage.
- **Scroll of Frost** — Deals 5–8 damage.
- **Scroll of Thunder** — Deals 7–12 damage.

## Progression

Defeating enemies gives EXP and gems. EXP advances your level and restores HP and mana after each level-up. Gems can be spent on potions, scrolls, lessons, spell upgrades, and repeatable spell-family training.

If you are defeated, you can restart or quit. Restarting resets the mage's level, gems, inventory, boss progress, status effects, and spell upgrades.

## Winning and Endless Mode

Defeat the **Celestial Devourer**, the 15th boss, to complete the Academy Trial. After victory, you may choose **Endless Ascendant Mode**, where increasingly powerful Shadow Lord Ascendants continue the challenge.

## Recent Updates

- Expanded the campaign to 15 named bosses, with the Celestial Devourer as the final boss.
- Added Void Matriarch, Iron Colossus, Thorned Queen, Eclipsed Twin, and Primordial Dragon.
- Added boss second phases and burn, freeze, heavy strike, and mana-drain abilities.
- Balanced Reflect so a prepared barrier reflects one attack without triggering boss special abilities.
- Smoothed boss scaling to +10 HP, +1 attack, and +8 EXP/gems per Ascendant boss.
- Added repeatable Fireball and Ice Shard family training.
- Added status-effect resets on game restart and full-HP healing guards.
- Changed Greater Restore to restore HP directly to full and leave no lingering heal effect.
- Added boss milestone rewards every third victory.
- Added optional Endless Ascendant Mode after campaign victory.
- Added animated HP and mana bars for healing, resting, mana recovery, and damage.
- Added brief hit flashes and spell-casting effects for Spark, Fireball, and Ice Shard.

## Credits

Created by Bellatrix Games.
