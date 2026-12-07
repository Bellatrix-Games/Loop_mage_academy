# LoopMage Academy

LoopMage Academy is a text-based Python adventure where you play as an apprentice mage exploring the Academy. Battle monsters, earn gems and experience, learn spells, buy supplies, defeat 10 campaign bosses, and optionally continue in Endless Ascendant Mode.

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

The campaign has 10 bosses. Rewards are awarded as both EXP and gems. Every boss has a second phase when reduced to half HP or less; entering phase two permanently increases its attack by 2 for the rest of that fight.

### Campaign Bosses

| No. | Boss | HP | Attack | Reward (EXP + gems) | Special Ability | Phase Behavior |
|---:|---|---:|---:|---:|---|---|
| 1 | Shadow Lord | 40 | 7 | 30 + 30 | Cinder blast: damages and burns you | At half HP, attack +2 |
| 2 | The Ashen Knight | 50 | 8 | 38 + 38 | Crushing strike: deals extra damage | At half HP, attack +2 |
| 3 | Frostfang the Eternal | 60 | 9 | 46 + 46 | Frost attack: damages you and weakens your next action | At half HP, attack +2 |
| 4 | The Crystal Tyrant | 70 | 10 | 54 + 54 | Mana-draining curse: damages you and drains mana | At half HP, attack +2 |
| 5 | Dread Alchemist | 80 | 11 | 62 + 62 | Cinder blast: damages and burns you | At half HP, attack +2 |
| 6 | The Stormbound King | 90 | 12 | 70 + 70 | Crushing strike: deals extra damage | At half HP, attack +2 |
| 7 | Abyssal Warden | 100 | 13 | 78 + 78 | Mana-draining curse: damages you and drains mana | At half HP, attack +2 |
| 8 | The Lich Sovereign | 110 | 14 | 86 + 86 | Frost attack: damages you and weakens your next action | At half HP, attack +2 |
| 9 | The Academy's First Mage | 120 | 15 | 94 + 94 | Cinder blast: damages and burns you | At half HP, attack +2 |
| 10 | The Celestial Devourer | 130 | 16 | 102 + 102 | Mana-draining curse: damages you and drains mana | At half HP, attack +2 |

Boss special abilities have a 35% chance to trigger on an attack. Reflect can block and reflect one incoming boss attack; a reflected attack does not trigger the boss's special ability.

Every third boss victory before the final boss grants +5 maximum HP, +2 maximum mana, one potion, and full recovery.

### Endless Ascendants

Defeating the Celestial Devourer completes the campaign. The player may then enter Endless Ascendant Mode, where increasingly powerful Shadow Lord Ascendants continue the challenge. Ascendants follow the same scaling pattern: each next boss gains 10 HP, 1 base attack, and 8 EXP/gems in reward. Their special abilities cycle through the campaign abilities, and they use the same second-phase behavior.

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

Defeat the **Celestial Devourer**, the 10th boss, to complete the Academy Trial. After victory, you may choose **Endless Ascendant Mode**, where increasingly powerful Shadow Lord Ascendants continue the challenge.

## Recent Updates

- Added 10 named campaign bosses plus endlessly scaling Ascendant bosses.
- Added boss second phases and burn, freeze, heavy strike, and mana-drain abilities.
- Balanced Reflect so a prepared barrier reflects one attack without triggering boss special abilities.
- Smoothed boss scaling to +10 HP and +1 attack per boss.
- Added repeatable Fireball and Ice Shard family training.
- Added status-effect resets on game restart and full-HP healing guards.
- Changed Greater Restore to restore HP directly to full and leave no lingering heal effect.
- Added boss milestone rewards every third victory.
- Added the Celestial Devourer as the campaign final boss.
- Added optional Endless Ascendant Mode after campaign victory.
- Added animated HP and mana bars for healing, resting, mana recovery, and damage.
- Added brief hit flashes and spell-casting effects for Spark, Fireball, and Ice Shard.

## Credits

Created by Bellatrix Games.
