import random
import time


# --- Player Data ---
player = {
    "name": "",
    "gems": 0,
    "inventory": {"potions": 0, "scrolls": []},
}


# --- Game State ---
bosses_defeated = 0
endless_mode = False


def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def ask(prompt):
    slow_print(prompt)
    return input(" > ").strip()


def make_bar(current, maximum, size=10, filled="█", empty="░"):
    """Return a compact text bar, clamped between 0 and the maximum."""
    current = max(0, min(current, maximum))
    if maximum <= 0:
        return empty * size
    filled_length = round((current / maximum) * size)
    return filled * filled_length + empty * (size - filled_length)


def animate_resource(label, old_value, new_value, maximum, color=""):
    """Briefly animate a HP or mana bar changing between two values."""
    steps = max(1, abs(new_value - old_value))
    if steps > 12:
        steps = 12

    for step in range(steps + 1):
        value = round(old_value + (new_value - old_value) * (step / steps))
        bar = make_bar(value, maximum)
        print(f"\r{color}{label}: [{bar}] {value}/{maximum}", end="", flush=True)
        time.sleep(0.04)
    print()


def hit_flash(amount, target="enemy"):
    """Show a short, terminal-friendly damage flash."""
    amount = max(0, amount)
    if target == "player":
        frames = [f"- - -  {amount} DMG  - - -", f"  \u274c  {amount} DMG  \u274c", f"- - -  {amount} DMG  - - -"]
    else:
        frames = [f"*  {amount} DMG  *", f"  \u2736  {amount} DMG  \u2736", f"*  {amount} DMG  *"]

    for frame in frames:
        print(f"\r{frame}", end="", flush=True)
        time.sleep(0.06)
    print()


def spell_cast_effect(spell):
    """Print a small visual effect when a damage or status spell is cast."""
    if spell.startswith("Fireball"):
        frames = ["  .  \U0001f525", " . \U0001f525 .", "\U0001f525  \U0001f525  \U0001f525"]
    elif spell.startswith("Ice Shard"):
        frames = ["  ❄", "  ❄  ❄", "❄  ❄  ❄"]
    elif spell.startswith("Spark"):
        frames = ["⚡", "⚡ ⚡", "⚡ ⚡ ⚡"]
    else:
        return

    for frame in frames:
        print(frame, end="", flush=True)
        time.sleep(0.08)
        print("\r", end="")
    print()


def closing_credits():
    slow_print("\nThanks for playing LoopMage Academy!", delay=0.04)
    time.sleep(1)
    slow_print("\n             LOOPMAGE ACADEMY", delay=0.05)
    time.sleep(1)
    slow_print("\n        Created by: Bellatrix Games", delay=0.04)
    time.sleep(1)
    slow_print("\n             Game Over", delay=0.06)
    time.sleep(2)
    slow_print("\nGoodbye, apprentice!", delay=0.04)


# --- Boss Progression ---
BOSS_NAMES = [
    "Shadow Lord", "The Ashen Knight", "Frostfang the Eternal",
    "The Crystal Tyrant", "Dread Alchemist", "The Stormbound King",
    "Abyssal Warden", "The Lich Sovereign", "The Academy's First Mage",
    "The Celestial Devourer",
]
BOSS_SPECIALS = [
    "burn", "heavy", "freeze", "drain", "burn",
    "heavy", "drain", "freeze", "burn", "drain",
]


def next_boss_details():
    number = bosses_defeated + 1
    if number <= len(BOSS_NAMES):
        name = BOSS_NAMES[number - 1]
        special = BOSS_SPECIALS[number - 1]
    else:
        ascendant_number = number - len(BOSS_NAMES)
        name = f"Shadow Lord Ascendant {ascendant_number}"
        special = BOSS_SPECIALS[(number - 1) % len(BOSS_SPECIALS)]

    return {
        "number": number,
        "name": name,
        "hp": 40 + (number - 1) * 10,
        "atk": 7 + (number - 1),
        "reward": 30 + (number - 1) * 8,
        "special": special,
    }


# --- Player Character ---
class LoopMage:
    def __init__(self):
        self.reset()

    def reset(self):
        self.level = 1
        self.exp = 0
        self.exp_to_next_level = 10
        self.max_hp = 10
        self.hp = 10
        self.max_mana = 10
        self.mana = 10
        self.spells = ["Spark"]
        self.burn_turns = 0
        self.frozen_turns = 0

    def gain_exp(self, amount):
        self.exp += amount
        while self.exp >= self.exp_to_next_level:
            self.exp -= self.exp_to_next_level
            self.level_up()

    def level_up(self):
        self.level += 1
        self.exp_to_next_level = self.level * 10
        self.max_hp += 3
        self.max_mana += 2
        self.hp = self.max_hp
        self.mana = self.max_mana
        slow_print(f"\n✨ You reached Level {self.level}!")
        slow_print(f"HP increased to {self.max_hp}; Mana increased to {self.max_mana}.")

    def recover_mana(self, amount=1):
        old_mana = self.mana
        self.mana = min(self.max_mana, self.mana + amount)
        restored = self.mana - old_mana
        if restored:
            animate_resource("Mana", old_mana, self.mana, self.max_mana)


mage = LoopMage()

MONSTERS = [
    {"name": "Goblin", "hp": 6, "atk": 2, "reward": 4},
    {"name": "Skeleton", "hp": 8, "atk": 3, "reward": 6},
    {"name": "Wolf", "hp": 10, "atk": 4, "reward": 8},
    {"name": "Orc", "hp": 14, "atk": 5, "reward": 12},
    {"name": "Dark Mage", "hp": 16, "atk": 6, "reward": 16},
]

SPELL_DATA = {
    "Spark": (2, 4, "⚡", 2), "Advanced Spark": (4, 6, "⚡", 3),
    "Fireball": (4, 7, "🔥", 4), "Fireball II": (7, 11, "🔥", 5),
    "Fireball III": (11, 16, "🔥", 6), "Ice Shard": (3, 6, "❄️", 3),
    "Ice Shard II": (6, 10, "❄️", 4), "Ice Shard III": (10, 15, "❄️", 5),
    "Reflect": (0, 0, "", 5), "Dodge": (0, 0, "", 2),
    "Minor Mend": (0, 0, "💚", 3), "Greater Restore": (0, 0, "💚", 5),
}

DAMAGE_SPELLS = tuple(name for name in SPELL_DATA if SPELL_DATA[name][1] > 0)
spell_upgrades = {spell: {"low": 0, "high": 0} for spell in DAMAGE_SPELLS}
spell_training = {"Fireball": 0, "Ice Shard": 0}
SPELL_FAMILIES = {
    "Fireball": ("Fireball", "Fireball II", "Fireball III"),
    "Ice Shard": ("Ice Shard", "Ice Shard II", "Ice Shard III"),
}


def spell_family(spell):
    for family, members in SPELL_FAMILIES.items():
        if spell in members:
            return family
    return None


def describe_spell(spell):
    if spell not in SPELL_DATA:
        return "Unknown spell"

    low, high, _icon, cost = SPELL_DATA[spell]
    if spell == "Reflect":
        return f"Reflect the next enemy attack — costs {cost} mana"
    if spell == "Dodge":
        return f"Dodge the next enemy attack — costs {cost} mana"
    if spell == "Minor Mend":
        return f"Restore 10% of maximum HP — costs {cost} mana"
    if spell == "Greater Restore":
        return f"Restore HP to full — costs {cost} mana"

    upgrade = spell_upgrades.get(spell, {"low": 0, "high": 0})
    low += upgrade["low"]
    high += upgrade["high"]
    family = spell_family(spell)
    if family:
        low += spell_training[family]
        high += spell_training[family]
        return f"Deal {low}-{high} damage (Level {spell_training[family] + 1}) — costs {cost} mana"
    return f"Deal {low}-{high} damage — costs {cost} mana"


def cast_spell(spell):
    if spell not in SPELL_DATA:
        slow_print("Unknown spell.")
        return None

    low, high, icon, cost = SPELL_DATA[spell]
    if mage.mana < cost:
        slow_print("Not enough mana!")
        return None

    if spell in ("Minor Mend", "Greater Restore"):
        if mage.hp >= mage.max_hp:
            slow_print("You are already at full HP!")
            return None

        mage.mana -= cost
        if spell == "Minor Mend":
            old_hp = mage.hp
            healed = min(max(1, int(mage.max_hp * 0.10)), mage.max_hp - mage.hp)
            mage.hp += healed
            slow_print(f"You cast {spell}! {icon} It restores {healed} HP.")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        else:
            old_hp = mage.hp
            healed = mage.max_hp - mage.hp
            mage.hp = mage.max_hp
            slow_print(f"You cast Greater Restore! {icon} It restores {healed} HP and fully heals you.")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        return "healed"

    old_mana = mage.mana
    mage.mana -= cost
    animate_resource("Mana", old_mana, mage.mana, mage.max_mana)

    if spell == "Reflect":
        slow_print("You prepare a reflective barrier…")
        return "reflect"
    if spell == "Dodge":
        slow_print("You prepare to dodge the next attack…")
        return "dodge"

    upgrade = spell_upgrades.get(spell, {"low": 0, "high": 0})
    low += upgrade["low"]
    high += upgrade["high"]
    family = spell_family(spell)
    if family:
        low += spell_training[family]
        high += spell_training[family]

    damage = random.randint(low, high)
    effect = "burn" if spell.startswith("Fireball") else "freeze" if spell.startswith("Ice Shard") else None
    spell_cast_effect(spell)
    slow_print(f"You cast {spell}! {icon} It deals {damage} damage.")
    return ("damage", damage, effect)


# --- Items ---
def add_potion():
    player["inventory"]["potions"] += 1
    slow_print("You received a potion!")


def add_scroll(name):
    player["inventory"]["scrolls"].append(name)
    slow_print(f"You received a scroll: {name}!")


def use_item():
    inventory = player["inventory"]
    if inventory["potions"] == 0 and not inventory["scrolls"]:
        slow_print("You have no items to use!")
        return None

    slow_print("\nChoose an item:")
    slow_print(f"1. Potion ({inventory['potions']} available)")
    slow_print("2. Scrolls")
    choice = ask("Pick an item number")

    if choice == "1":
        if inventory["potions"] <= 0:
            slow_print("You have no potions!")
            return None

        missing_hp = mage.max_hp - mage.hp
        if missing_hp == 0:
            slow_print("You are already at full HP!")
            return None

        old_hp = mage.hp
        healed = min(max(1, int(mage.max_hp * 0.40)), missing_hp)
        inventory["potions"] -= 1
        mage.hp += healed
        slow_print(f"You drink a potion and restore {healed} HP!")
        animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        return "used"

    if choice == "2":
        if not inventory["scrolls"]:
            slow_print("You have no scrolls!")
            return None

        for index, scroll in enumerate(inventory["scrolls"], 1):
            slow_print(f"{index}. {scroll}")
        selected = ask("Choose a scroll number")
        if not selected.isdigit() or not 1 <= int(selected) <= len(inventory["scrolls"]):
            slow_print("Invalid scroll.")
            return None

        scroll = inventory["scrolls"].pop(int(selected) - 1)
        scroll_damage = {
            "Scroll of Flames": (6, 10, "🔥"),
            "Scroll of Frost": (5, 8, "❄️"),
            "Scroll of Thunder": (7, 12, "⚡"),
        }
        if scroll not in scroll_damage:
            slow_print("The scroll fizzles… nothing happens.")
            return "used"

        low, high, icon = scroll_damage[scroll]
        damage = random.randint(low, high)
        slow_print(f"The {scroll} erupts! {icon} It deals {damage} damage!")
        return ("damage", damage, None)

    slow_print("Invalid choice.")
    return None


# --- Combat and Status Effects ---
def award_victory(enemy):
    reward = enemy["reward"]
    slow_print(f"\nYou defeated the {enemy['name']}!")
    mage.gain_exp(reward)
    player["gems"] += reward
    slow_print(f"You gained {reward} EXP and {reward} gems!")


def boss_attack(enemy):
    special = enemy.get("special")
    if special and random.random() < 0.35:
        if special == "burn":
            damage = enemy["atk"]
            old_hp = mage.hp
            mage.hp -= damage
            mage.burn_turns = max(mage.burn_turns, 2)
            slow_print(f"🔥 {enemy['name']} unleashes a cinder blast for {damage} damage! You are burning for 2 turns.")
            hit_flash(damage, "player")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        elif special == "heavy":
            damage = enemy["atk"] + 3
            old_hp = mage.hp
            mage.hp -= damage
            slow_print(f"💥 {enemy['name']} uses a crushing strike for {damage} damage!")
            hit_flash(damage, "player")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        elif special == "freeze":
            damage = max(1, enemy["atk"] - 1)
            old_hp = mage.hp
            mage.hp -= damage
            mage.frozen_turns = max(mage.frozen_turns, 1)
            slow_print(f"❄️ {enemy['name']} freezes you for {damage} damage! Your next action will be weakened.")
            hit_flash(damage, "player")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        elif special == "drain":
            damage = enemy["atk"]
            old_hp = mage.hp
            mage.hp -= damage
            drained = min(2, mage.mana)
            old_mana = mage.mana
            mage.mana -= drained
            slow_print(f"🌀 {enemy['name']} drains {damage} HP and {drained} mana!")
            hit_flash(damage, "player")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
            animate_resource("Mana", old_mana, mage.mana, mage.max_mana)
        return

    damage = enemy["atk"]
    old_hp = mage.hp
    mage.hp -= damage
    slow_print(f"You take {damage} damage!")
    hit_flash(damage, "player")
    animate_resource("HP", old_hp, mage.hp, mage.max_hp)


def battle(enemy, can_flee=True, player_attack_range=(2, 4)):
    slow_print(f"\nA {enemy['name']} appears!")
    enemy_hp = enemy["hp"]
    enemy_burn_turns = 0
    enemy_frozen_turns = 0
    reflect_active = False
    dodge_active = False
    phase_two = False

    while enemy_hp > 0 and mage.hp > 0:
        chilled = mage.frozen_turns > 0
        if chilled:
            mage.frozen_turns -= 1
            slow_print("❄️ You are chilled; your next action deals half damage.")

        print(f"\nHP: [{make_bar(mage.hp, mage.max_hp)}] {mage.hp}/{mage.max_hp}")
        print(f"Mana: [{make_bar(mage.mana, mage.max_mana)}] {mage.mana}/{mage.max_mana}")
        slow_print(f"{enemy['name']} HP: [{make_bar(enemy_hp, enemy['hp'])}] {enemy_hp}/{enemy['hp']}")
        slow_print("\nChoose your action:\n1. Cast Spell\n2. Attack\n3. Use Item")
        if can_flee:
            slow_print("4. Run")

        action = ask("What will you do")
        turn_used = True
        effect = None

        if action == "1":
            for index, spell in enumerate(mage.spells, 1):
                slow_print(f"{index}. {spell} — {describe_spell(spell)}")
            slow_print(f"{len(mage.spells) + 1}. Cancel")

            selected = ask("Choose a spell number")
            if not selected.isdigit():
                slow_print("Invalid spell.")
                continue
            selected = int(selected)
            if selected == len(mage.spells) + 1:
                continue
            if not 1 <= selected <= len(mage.spells):
                slow_print("Invalid spell.")
                continue

            result = cast_spell(mage.spells[selected - 1])
            if result is None:
                turn_used = False
            elif result == "reflect":
                reflect_active = True
            elif result == "dodge":
                dodge_active = True
            elif isinstance(result, tuple) and result[0] == "damage":
                damage, effect = result[1], result[2]
                if chilled:
                    damage = max(1, damage // 2)
                    slow_print(f"The chill weakens your spell to {damage} damage.")
                enemy_hp -= damage
                hit_flash(damage)

        elif action == "2":
            low, high = player_attack_range
            damage = random.randint(low, high)
            if chilled:
                damage = max(1, damage // 2)
            slow_print(f"You strike for {damage} damage!")
            enemy_hp -= damage
            hit_flash(damage)

        elif action == "3":
            result = use_item()
            if result is None:
                turn_used = False
            elif isinstance(result, tuple) and result[0] == "damage":
                damage = max(1, result[1] // 2) if chilled else result[1]
                enemy_hp -= damage
                hit_flash(damage)

        elif action == "4" and can_flee:
            slow_print("You flee from battle!")
            return "fled"
        else:
            slow_print("Invalid choice.")
            continue

        if not turn_used:
            continue

        if effect == "burn" and enemy_hp > 0:
            enemy_burn_turns = max(enemy_burn_turns, 3)
            slow_print("🔥 The enemy is burning for 3 turns!")
        elif effect == "freeze" and enemy_hp > 0:
            enemy_frozen_turns = max(enemy_frozen_turns, 1)
            slow_print("❄️ The enemy is chilled; its next attack is weakened.")

        if enemy_hp <= 0:
            award_victory(enemy)
            return "victory"

        if enemy_burn_turns:
            enemy_hp -= 2
            enemy_burn_turns -= 1
            slow_print(f"🔥 Burning deals 2 damage. {enemy['name']} HP: {max(0, enemy_hp)}")
            hit_flash(2)
            if enemy_hp <= 0:
                award_victory(enemy)
                return "victory"

        if enemy_frozen_turns:
            enemy_frozen_turns -= 1
            damage = max(1, enemy["atk"] // 2)
            old_hp = mage.hp
            mage.hp -= damage
            slow_print(f"❄️ {enemy['name']}'s ice-weakened attack deals {damage} damage!")
            hit_flash(damage, "player")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        elif dodge_active:
            slow_print("You dodge the attack!")
            dodge_active = False
        elif reflect_active:
            reflected_damage = enemy["atk"]
            slow_print("Your barrier reflects the attack! The enemy takes no special ability effect.")
            enemy_hp -= reflected_damage
            hit_flash(reflected_damage)
            reflect_active = False
            if enemy_hp <= 0:
                award_victory(enemy)
                return "victory"
        elif enemy.get("special"):
            boss_attack(enemy)
        else:
            damage = enemy["atk"]
            old_hp = mage.hp
            mage.hp -= damage
            slow_print(f"You take {damage} damage!")
            hit_flash(damage, "player")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)

        if mage.hp <= 0:
            slow_print("You have fallen in battle…")
            return "defeat"

        if mage.burn_turns > 0:
            old_hp = mage.hp
            mage.hp -= 1
            mage.burn_turns -= 1
            slow_print(f"🔥 You take 1 burn damage ({mage.burn_turns} turns remaining).")
            hit_flash(1, "player")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
            if mage.hp <= 0:
                slow_print("You have fallen in battle…")
                return "defeat"

        mage.recover_mana(1)

        if enemy.get("special") and not phase_two and enemy_hp <= enemy["hp"] // 2:
            phase_two = True
            enemy["atk"] += 2
            slow_print(f"\n⚠️ {enemy['name']} enters its second phase! Attack increased by 2.")

    return "defeat" if mage.hp <= 0 else "victory"


def random_encounter():
    if random.random() < 0.5:
        return battle(random.choice(MONSTERS))
    slow_print("The hallway is quiet… for now.")
    return "safe"


# --- Shop ---
def shop():
    prices = {
        "1": (10, lambda: add_potion()),
        "2": (8, lambda: add_scroll("Scroll of Flames")),
        "3": (8, lambda: add_scroll("Scroll of Frost")),
        "4": (10, lambda: add_scroll("Scroll of Thunder")),
    }

    while True:
        slow_print(f"\n🏪 Academy Shop — Gems: {player['gems']}")
        slow_print("1. Potion (10 gems)")
        slow_print("2. Scroll of Flames (8 gems)")
        slow_print("3. Scroll of Frost (8 gems)")
        slow_print("4. Scroll of Thunder (10 gems)")
        slow_print("5. Upgrade a spell (12 gems)")
        slow_print("6. Leave shop")
        choice = ask("What would you like to buy")

        if choice in prices:
            cost, purchase = prices[choice]
            if player["gems"] < cost:
                slow_print("Not enough gems!")
            else:
                player["gems"] -= cost
                purchase()
        elif choice == "5":
            if player["gems"] < 12:
                slow_print("Not enough gems!")
                continue

            upgradeable = [spell for spell in mage.spells if spell in spell_upgrades]
            if not upgradeable:
                slow_print("You have no upgradeable spells yet.")
                continue

            for index, spell in enumerate(upgradeable, 1):
                slow_print(f"{index}. {spell} — {describe_spell(spell)}")
            selected = ask("Choose a spell number")
            if not selected.isdigit() or not 1 <= int(selected) <= len(upgradeable):
                slow_print("Invalid spell.")
                continue

            spell = upgradeable[int(selected) - 1]
            spell_upgrades[spell]["low"] += 1
            spell_upgrades[spell]["high"] += 1
            player["gems"] -= 12
            slow_print(f"✨ {spell} has been upgraded!")
        elif choice == "6":
            return
        else:
            slow_print("Invalid choice.")


# --- Lessons ---
def lessons():
    lessons_for_sale = [
        ("Fireball", 8), ("Fireball II", 14), ("Fireball III", 22),
        ("Ice Shard", 8), ("Ice Shard II", 14), ("Ice Shard III", 22),
        ("Advanced Spark", 8), ("Reflect", 0), ("Dodge", 0),
        ("Minor Mend", 5), ("Greater Restore", 12),
    ]
    one_time = {spell for spell, _ in lessons_for_sale}
    prerequisites = {
        "Fireball II": "Fireball",
        "Fireball III": "Fireball II",
        "Ice Shard II": "Ice Shard",
        "Ice Shard III": "Ice Shard II",
    }

    while True:
        available = []
        for spell, cost in lessons_for_sale:
            family = spell_family(spell)
            family_owned = family and any(s in mage.spells for s in SPELL_FAMILIES[family])

            if spell in ("Fireball", "Ice Shard") and family_owned:
                continue
            if spell in one_time and spell in mage.spells:
                continue
            if spell == "Advanced Spark" and "Spark" not in mage.spells:
                continue
            if spell == "Greater Restore" and "Minor Mend" not in mage.spells:
                continue
            if spell in prerequisites and prerequisites[spell] not in mage.spells:
                continue
            available.append((spell, cost, None))

        for family in SPELL_FAMILIES:
            if any(s in mage.spells for s in SPELL_FAMILIES[family]):
                available.append((f"Train {family}", 8 + spell_training[family] * 4, family))

        slow_print("\n📘 Spell Classroom")
        choices = {}
        for index, (spell, cost, family) in enumerate(available, 1):
            choices[str(index)] = (spell, cost, family)
            if family:
                detail = f"Increase {family} damage to Level {spell_training[family] + 2}"
            else:
                detail = describe_spell(spell)
            slow_print(f"{index}. Learn {spell} ({'free' if cost == 0 else f'{cost} gems'}) — {detail}")

        leave = str(len(available) + 1)
        slow_print(f"{leave}. Leave classroom")
        choice = ask("Choose a lesson")
        if choice == leave:
            return
        if choice not in choices:
            slow_print("Invalid choice.")
            continue

        spell, cost, family = choices[choice]
        if player["gems"] < cost:
            slow_print("Not enough gems!")
            continue

        player["gems"] -= cost
        if family:
            spell_training[family] += 1
            slow_print(f"✨ {family} is now Level {spell_training[family] + 1}! Its damage has increased.")
            continue

        replacement = prerequisites.get(spell)
        if spell == "Advanced Spark":
            replacement = "Spark"
        elif spell == "Greater Restore":
            replacement = "Minor Mend"

        if replacement and replacement in mage.spells:
            mage.spells[mage.spells.index(replacement)] = spell
        else:
            mage.spells.append(spell)
        slow_print(f"✨ You learned {spell}!")


def show_status():
    slow_print("\n📊 Apprentice Status")
    slow_print(f"Name: {player['name'] or 'Unnamed Apprentice'}")
    slow_print(f"Level: {mage.level}  EXP: {mage.exp}/{mage.exp_to_next_level}")
    print(f"HP: [{make_bar(mage.hp, mage.max_hp)}] {mage.hp}/{mage.max_hp}")
    print(f"Mana: [{make_bar(mage.mana, mage.max_mana)}] {mage.mana}/{mage.max_mana}")
    slow_print(f"Gems: {player['gems']}  Bosses defeated: {bosses_defeated}")
    slow_print(f"Potions: {player['inventory']['potions']}  Scrolls: {len(player['inventory']['scrolls'])}")
    slow_print("Spells: " + ", ".join(mage.spells))
    for family, level in spell_training.items():
        if level:
            slow_print(f"{family} training: Level {level + 1}")


def boss_battle():
    global bosses_defeated
    boss = next_boss_details()

    slow_print(f"\n💀 Boss {boss['number']}: {boss['name']} emerges from the darkness!")
    slow_print(f"HP: [{make_bar(boss['hp'], boss['hp'])}] {boss['hp']}  Attack: {boss['atk']}  Reward: {boss['reward']} EXP/gems")
    descriptions = {
        "burn": "cinder blast (burns you)",
        "heavy": "crushing strike",
        "freeze": "frost attack (weakens your next action)",
        "drain": "mana-draining curse",
    }
    slow_print(f"Special ability: {descriptions[boss['special']]}. A second phase begins at half HP.")

    result = battle(boss, can_flee=False, player_attack_range=(3, 6))
    if result == "victory":
        bosses_defeated += 1

        if bosses_defeated == 10:
            slow_print("\n🏆 The Celestial Devourer falls!")
            slow_print("\n🎉 Congratulations! You completed the Academy Trial!")
            return "campaign_victory"

        slow_print(f"\n🏆 Boss {bosses_defeated} defeated! The next boss is now available.")
        if bosses_defeated % 3 == 0:
            old_max_hp = mage.max_hp
            old_max_mana = mage.max_mana
            mage.max_hp += 5
            mage.max_mana += 2
            mage.hp = mage.max_hp
            mage.mana = mage.max_mana
            add_potion()
            slow_print("🌟 Milestone reward! +5 max HP, +2 max Mana, a potion, and full recovery!")
            animate_resource("HP", old_max_hp, mage.max_hp, mage.max_hp)
            animate_resource("Mana", old_max_mana, mage.max_mana, mage.max_mana)

    return result


def reset_game():
    global bosses_defeated, endless_mode
    mage.reset()
    player["gems"] = 0
    player["inventory"]["potions"] = 0
    player["inventory"]["scrolls"].clear()
    bosses_defeated = 0
    endless_mode = False

    for upgrade in spell_upgrades.values():
        upgrade["low"] = 0
        upgrade["high"] = 0
    for family in spell_training:
        spell_training[family] = 0


def ask_to_restart():
    while True:
        choice = ask("Would you like to restart? (yes/no)").lower()
        if choice in ("yes", "y"):
            reset_game()
            return True
        if choice in ("no", "n"):
            closing_credits()
            return False
        slow_print("Please answer yes or no.")


def offer_endless_mode():
    global endless_mode
    slow_print("\n🌌 The Academy Trial is complete.")
    choice = ask("Enter Endless Ascendant Mode? (yes/no)").lower()
    if choice in ("yes", "y"):
        endless_mode = True
        old_hp = mage.hp
        old_mana = mage.mana
        mage.hp = mage.max_hp
        mage.mana = mage.max_mana
        animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        animate_resource("Mana", old_mana, mage.mana, mage.max_mana)
        slow_print("Endless Ascendant Mode unlocked! Bosses will continue scaling forever.")
        return True

    closing_credits()
    return False


def main_hall():
    while True:
        upcoming = next_boss_details()
        if endless_mode:
            slow_print("\n🌌 Endless Ascendant Mode")
        else:
            slow_print("\n🏛️ You enter the Academy Main Hall.")
        slow_print(f"Next boss: #{upcoming['number']} {upcoming['name']} — {upcoming['hp']} HP, {upcoming['atk']} attack")
        slow_print("1. Explore Hallway")
        slow_print("2. Visit Shop")
        slow_print("3. Attend Lessons")
        slow_print("4. Face the Boss")
        slow_print("5. Rest (restore HP and Mana)")
        slow_print("6. View Status")
        slow_print("7. Quit Game")

        choice = ask("Choose an option")
        if choice == "1":
            result = random_encounter()
        elif choice == "2":
            shop()
            continue
        elif choice == "3":
            lessons()
            continue
        elif choice == "4":
            result = boss_battle()
            if result == "campaign_victory" and not endless_mode:
                if offer_endless_mode():
                    continue
                return
        elif choice == "5":
            old_hp = mage.hp
            old_mana = mage.mana
            mage.hp = mage.max_hp
            mage.mana = mage.max_mana
            slow_print("You rest and recover your strength.")
            animate_resource("HP", old_hp, mage.hp, mage.max_hp)
            animate_resource("Mana", old_mana, mage.mana, mage.max_mana)
            continue
        elif choice == "6":
            show_status()
            continue
        elif choice == "7":
            closing_credits()
            return
        else:
            slow_print("Invalid choice.")
            continue

        if result == "defeat":
            if ask_to_restart():
                continue
            return


def start_game():
    reset_game()
    slow_print("✨ Welcome to LoopMage Academy!")
    slow_print("A magical trial awaits you...")
    player["name"] = ask("What is your name, apprentice")
    slow_print(f"\nWelcome, {player['name']}!")
    main_hall()


if __name__ == "__main__":
    start_game()
