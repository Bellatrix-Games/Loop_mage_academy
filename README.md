# LoopMage Academy

LoopMage Academy is a text-based Python adventure where you play as an apprentice mage exploring the Academy. Battle monsters and bosses, earn gems and experience, learn and upgrade spells, buy supplies, and challenge an optional endless mode after completing the campaign.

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

1. **Explore the Hallway** — There is a 50% chance of encountering a random monster; otherwise the hallway is quiet.
2. **Visit the Shop** — Buy potions and scrolls or upgrade known damage spells.
3. **Attend Lessons** — Learn spells or train Fireball and Ice Shard families using gems.
4. **Face the Boss** — Challenge the next campaign boss or Ascendant boss.
5. **Rest** — Restore all HP and mana.
6. **View Status** — Check your level, resources, spells, training, inventory, and boss progress.
7. **Quit Game** — Exit and see the closing credits.

## Combat

During battle, choose one of these actions:

- **Cast Spell** — Use a learned spell. You can cancel spell selection without using your turn.
- **Attack** — Deal random physical damage (2–4 against monsters, 3–6 against bosses).
- **Use Item** — Drink a potion or use a scroll.
- **Run** — Escape from regular encounters. Running is not allowed against bosses.

Enemies attack after each completed turn. The mage recovers 1 mana after surviving an enemy attack. A chilled mage's next action deals half damage. Ice Shard chills an enemy, weakening its next attack. Fireball applies burn damage over subsequent turns. Boss special abilities have a 35% chance to trigger; their second phase begins at half HP or less and increases their attack by 2 for the rest of the fight. Reflect sends one incoming boss attack back without triggering its special ability, while Dodge avoids one attack.

## Monsters

| Monster | HP | Attack | Reward |
|---|---:|---:|---:|
| Goblin | 6 | 2 | 4 EXP + 4 gems |
| Skeleton | 8 | 3 | 6 EXP + 6 gems |
| Wolf | 10 | 4 | 8 EXP + 8 gems |
| Orc | 14 | 5 | 12 EXP + 12 gems |
| Dark Mage | 16 | 6 | 16 EXP + 16 gems |

## Bosses

The campaign has 10 bosses. Boss stats scale by +10 HP, +1 attack, and +8 EXP/gems reward for each successive boss.

| No. | Boss | HP | Attack | Reward (EXP + gems) | Special ability |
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
| 10 | The Celestial Devourer | 130 | 16 | 102 + 102 | Mana-draining curse; final campaign boss |

Every third boss victory before the final boss (bosses 3, 6, and 9) grants +5 maximum HP, +2 maximum mana, one potion, and full recovery.

## Spells

You begin with **Spark**. Lessons are available in the Spell Classroom; spell costs and damage ranges are listed below. Damage can vary randomly within the stated range.

| Spell | Damage / effect | Mana cost |
|---|---|---:|
| Spark | 2–4 damage | 2 |
| Advanced Spark | 4–6 damage; replaces Spark | 3 |
| Fireball | 4–7 damage; applies burn | 4 |
| Fireball II | 7–11 damage; applies burn | 5 |
| Fireball III | 11–16 damage; applies burn | 6 |
| Ice Shard | 3–6 damage; weakens the enemy's next attack | 3 |
| Ice Shard II | 6–10 damage; weakens the enemy's next attack | 4 |
| Ice Shard III | 10–15 damage; weakens the enemy's next attack | 5 |
| Reflect | Reflect the next boss attack | 5 |
| Dodge | Avoid the next enemy attack | 2 |
| Minor Mend | Restore 10% of maximum HP (at least 1 HP) | 3 |
| Greater Restore | Restore HP to full; requires and replaces Minor Mend | 5 |

Fireball and Ice Shard have three tiers. Learn each tier in order. Training either family is repeatable and increases the damage of every tier in that family. The shop can also upgrade known damage spells: each upgrade costs 12 gems and adds 1 to both the spell's minimum and maximum damage.

## Items

- **Potion** — Restores up to 40% of maximum HP and never heals beyond full HP.
- **Scroll of Flames** — Deals 6–10 damage.
- **Scroll of Frost** — Deals 5–8 damage.
- **Scroll of Thunder** — Deals 7–12 damage.

Scrolls are consumed when used. Potions and scrolls can be bought in the shop; scrolls can also be found as lesson? No: only the shop provides scrolls.

## Progression

Defeating enemies gives EXP and gems in equal amounts. EXP advances your level; leveling up increases maximum HP by 3 and maximum mana by 2, and fully restores both. Gems can be spent on potions, scrolls, lessons, spell upgrades, and repeatable Fireball or Ice Shard training.

If you are defeated, you can restart or quit. Restarting resets the mage's level, gems, inventory, boss progress, status effects, spell upgrades, and spell training.

## Winning and Endless Mode

Defeat **The Celestial Devourer**, the 10th boss, to complete the Academy Trial. You may then choose **Endless Ascendant Mode**, where Shadow Lord Ascendants continue indefinitely with scaling HP, attack, and rewards. The first Ascendant starts at 140 HP, 17 attack, and 110 EXP/gems reward.

## Recent Updates

- Set the campaign to 10 named bosses, with The Celestial Devourer as the final boss.
- Added infinitely scaling Shadow Lord Ascendants after campaign victory.
- Added boss second phases and burn, freeze, heavy strike, and mana-drain abilities.
- Added Reflect and Dodge defensive spells, plus Fireball and Ice Shard spell families with tier upgrades and repeatable training.
- Added Minor Mend and Greater Restore healing spells.
- Added shop upgrades for damage spells, potions, and three types of damage scrolls.
- Added milestone rewards every third boss victory before the final boss.
- Added status-effect resets on game restart and guards against healing beyond full HP.
- Added animated HP and mana bars, damage flashes, and spell-casting effects.

## Credits

Created by Bellatrix Games.
