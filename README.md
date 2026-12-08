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
- **Attack** — Deal 1–2 random physical damage with a bare-hand attack.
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

The campaign has 15 bosses. Boss stats scale by +10 HP, +1 attack, and +8 EXP/gems reward for each successive boss. Each boss has a second phase at half HP or less, increasing its attack by 2 for the rest of the fight.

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
| 10 | The Void Matriarch | 130 | 16 | 102 + 102 | Mana-draining curse |
| 11 | The Iron Colossus | 140 | 17 | 110 + 110 | Crushing strike; deals extra damage |
| 12 | The Thorned Queen | 150 | 18 | 118 + 118 | Frost attack; weakens the mage's next action |
| 13 | The Eclipsed Twin | 160 | 19 | 126 + 126 | Cinder blast; damages and applies burn |
| 14 | The Primordial Dragon | 170 | 20 | 134 + 134 | Crushing strike; deals extra damage |
| 15 | The Celestial Devourer | 180 | 21 | 142 + 142 | Mana-draining curse; final and strongest campaign boss |

Every third boss victory before the final boss (bosses 3, 6, 9, and 12) grants +5 maximum HP, +2 maximum mana, one potion, and full recovery.

### Endless Ascendants

Defeating The Celestial Devourer completes the 15-boss campaign. You may then enter Endless Ascendant Mode, where Shadow Lord Ascendants continue indefinitely. The first Ascendant is boss #16, with 190 HP, 22 attack, and a 150 EXP/gems reward; stats continue scaling by +10 HP, +1 attack, and +8 reward for each subsequent boss.

## Spells

You begin with **Spark**. Lessons are available in the Spell Classroom; damage is randomized within each spell's range.

| Spell | Damage / effect | Mana cost | Lesson cost |
|---|---|---:|---:|
| Spark | 2–4 damage | 2 | Starting spell |
| Advanced Spark | 4–6 damage; replaces Spark | 3 | 8 gems |
| Searing Rune | 3–5 damage, plus 1 damage per turn for 2 turns | 3 | 6 gems |
| Mana Leech | 2–4 damage and restore 1 mana | 4 | 6 gems |
| Fireball | 4–7 damage; applies burn | 4 | 8 gems |
| Fireball II | 7–11 damage; applies burn | 5 | 14 gems |
| Fireball III | 11–16 damage; applies burn | 6 | 22 gems |
| Ice Shard | 3–6 damage; weakens the enemy's next attack | 3 | 8 gems |
| Ice Shard II | 6–10 damage; weakens the enemy's next attack | 4 | 14 gems |
| Ice Shard III | 10–15 damage; weakens the enemy's next attack | 5 | 22 gems |
| Reflect | Reflect the next boss attack | 5 | Free |
| Dodge | Avoid the next enemy attack | 2 | Free |
| Minor Mend | Restore 10% of maximum HP (at least 1 HP) | 3 | 5 gems |
| Greater Restore | Restore HP to full; requires and replaces Minor Mend | 5 | 12 gems |

Learn Fireball and Ice Shard tiers in order. Training either family is repeatable and increases the damage of every tier in that family. The shop can also upgrade known damage spells: each upgrade costs 12 gems and adds 1 to both the spell's minimum and maximum damage.

Searing Rune has a separate, weaker burn effect from Fireball: it deals 1 damage for 2 turns. Fireball remains stronger, dealing 2 damage for 3 turns.

## Items

- **Potion** — Restores up to 40% of maximum HP and never heals beyond full HP.
- **Scroll of Flames** — Deals 6–10 damage.
- **Scroll of Frost** — Deals 5–8 damage.
- **Scroll of Thunder** — Deals 7–12 damage.

Scrolls are consumed when used and can be purchased in the shop.

## Progression

Defeating enemies gives EXP and gems in equal amounts. EXP advances your level; leveling up increases maximum HP by 3 and maximum mana by 2, and fully restores both. Gems can be spent on potions, scrolls, lessons, spell upgrades, and repeatable Fireball or Ice Shard training.

If you are defeated, you can restart or quit. Restarting resets the mage's level, gems, inventory, boss progress, status effects, spell upgrades, and spell training.

## Winning and Endless Mode

Defeat **The Celestial Devourer**, the 15th boss, to complete the Academy Trial. After victory, you may choose **Endless Ascendant Mode** and continue battling increasingly powerful Shadow Lord Ascendants.

## Recent Updates

- Reduced bare-hand **Attack** damage to 1–2 damage against monsters and bosses.
- Added **Searing Rune** to the Spell Classroom for 6 gems, dealing 3–5 initial damage and a separate 1-damage-per-turn burn for 2 turns.
- Added **Mana Leech** to the Spell Classroom for 6 gems, dealing 2–4 damage and restoring 1 mana after casting.
- Adjusted the campaign to 15 bosses and made **The Celestial Devourer** the definitive final boss.
- Added five bosses to the campaign: The Void Matriarch, The Iron Colossus, The Thorned Queen, The Eclipsed Twin, and The Primordial Dragon.
- Updated the boss progression and rewards to scale by +10 HP, +1 attack, and +8 EXP/gems per boss; the final boss is now boss #15 (180 HP, 21 attack, 142 EXP/gems).
- Updated the campaign-victory and Endless Ascendant transition to occur after defeating boss #15; Ascendants begin at boss #16.
- Added boss second phases and burn, freeze, heavy strike, and mana-drain abilities.
- Added repeatable Fireball and Ice Shard family training, defensive spells, and healing spells.
- Added shop upgrades for damage spells, potions, and three types of damage scrolls.
- Added milestone rewards every third boss victory before the final boss.
- Added status-effect resets on game restart and guards against healing beyond full HP.
- Added animated HP and mana bars, damage flashes, and spell-casting effects.

## Credits

Created by Bellatrix Games.
