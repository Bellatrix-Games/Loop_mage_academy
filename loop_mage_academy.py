import random
import time


# --- Player Data ---
player = {
    "name": "",
    "gems": 0,
    "inventory": {
        "potions": 0,
        "scrolls": []
    }
}


# --- Helper Functions ---
def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def ask(prompt):
    slow_print(prompt)
    return input(" > ").strip()


def closing_credits():
    """Show a short closing sequence before the game exits."""
    slow_print("\nThanks for playing LoopMage Academy!", delay=0.04)
    time.sleep(1)
    slow_print("\n             LOOPMAGE ACADEMY", delay=0.05)
    time.sleep(1)
    slow_print("\n        Created by: Bellatrix Games", delay=0.04)
    time.sleep(1)
    slow_print("\n             Game Over", delay=0.06)
    time.sleep(2)
    slow_print("\nGoodbye, apprentice!", delay=0.04)


def show_status():
    """Display the player's progress, resources, and inventory."""
    slow_print("\n📊 Apprentice Status")
    slow_print(f"Name: {player['name'] or 'Unnamed Apprentice'}")
    slow_print(f"Level: {mage.level}")
    slow_print(f"EXP: {mage.exp}/{mage.exp_to_next_level}")
    slow_print(f"HP: {mage.hp}/{mage.max_hp}")
    slow_print(f"Mana: {mage.mana}/{mage.max_mana}")
    slow_print(f"Gems: {player['gems']}")
    slow_print(f"Bosses defeated: {bosses_defeated}")
    slow_print(f"Potions: {player['inventory']['potions']}")
    slow_print(f"Scrolls: {len(player['inventory']['scrolls'])}")
    slow_print("Spells: " + ", ".join(mage.spells))
    for family, level in spell_training.items():
        if level:
            slow_print(f"{family} training: Level {level + 1}")


# --- Monsters ---
MONSTERS = [
    {"name": "Goblin", "hp": 6, "atk": 2, "reward": 4},
    {"name": "Skeleton", "hp": 8, "atk": 3, "reward": 6},
    {"name": "Wolf", "hp": 10, "atk": 4, "reward": 8},
    {"name": "Orc", "hp": 14, "atk": 5, "reward": 12},
    {"name": "Dark Mage", "hp": 16, "atk": 6, "reward": 16},
]


# Ten named bosses, followed by endlessly scaling Shadow Lord Ascendants.
BOSS_NAMES = [
    "Shadow Lord",
    "The Ashen Knight",
    "Frostfang the Eternal",
    "The Crystal Tyrant",
    "Dread Alchemist",
    "The Stormbound King",
    "Abyssal Warden",
    "The Lich Sovereign",
    "The Academy's First Mage",
    "The Celestial Devourer",
]
bosses_defeated = 0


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
        slow_print(
            f"HP increased to {self.max_hp}; "
            f"Mana increased to {self.max_mana}."
        )

    def recover_mana(self, amount=1):
        old_mana = self.mana
        self.mana = min(self.max_mana, self.mana + amount)
        restored = self.mana - old_mana
        if restored:
            slow_print(f"You recover {restored} mana.")


mage = LoopMage()

# Fireball and Ice Shard advance through the same three lesson tiers.
# Higher tiers deal more damage and require more mana and gems to learn.
SPELL_DATA = {
    "Spark": (2, 4, "⚡", 2),
    "Advanced Spark": (4, 6, "⚡", 3),
    "Fireball": (4, 7, "🔥", 4),
    "Fireball II": (7, 11, "🔥", 5),
    "Fireball III": (11, 16, "🔥", 6),
    "Ice Shard": (3, 6, "❄️", 3),
    "Ice Shard II": (6, 10, "❄️", 4),
    "Ice Shard III": (10, 15, "❄️", 5),
    "Reflect": (0, 0, "", 5),
    "Dodge": (0, 0, "", 2),
    "Minor Mend": (0, 0, "💚", 3),
    "Greater Restore": (0, 0, "💚", 5),
}

DAMAGE_SPELLS = (
    "Spark", "Fireball", "Fireball II", "Fireball III",
    "Ice Shard", "Ice Shard II", "Ice Shard III",
)
spell_upgrades = {
    spell: {"low": 0, "high": 0} for spell in DAMAGE_SPELLS
}
# Relearning/training Fireball or Ice Shard strengthens every tier in that family.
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
    """Return a concise description of a spell's effect and cost."""
    if spell not in SPELL_DATA:
        return "Unknown spell"

    low, high, _icon, cost = SPELL_DATA[spell]
    upgrade = spell_upgrades.get(spell, {"low": 0, "high": 0})

    if spell == "Reflect":
        return f"Reflect the next enemy attack — costs {cost} mana"
    if spell == "Dodge":
        return f"Dodge the next enemy attack — costs {cost} mana"
    if spell == "Minor Mend":
        return f"Restore 10% of maximum HP — costs {cost} mana"
    if spell == "Greater Restore":
        return f"Restore 20% of maximum HP — costs {cost} mana"

    low += upgrade["low"]
    high += upgrade["high"]
    family = spell_family(spell)
    if family:
        low += spell_training[family]
        high += spell_training[family]
        level = spell_training[family] + 1
        return f"Deal {low}-{high} damage (Level {level}) — costs {cost} mana"
    return f"Deal {low}-{high} damage — costs {cost} mana"


def cast_spell(spell):
    if spell not in SPELL_DATA:
        slow_print("Unknown spell.")
        return None

    low, high, icon, cost = SPELL_DATA[spell]
    upgrade = spell_upgrades.get(spell, {"low": 0, "high": 0})
    low += upgrade["low"]
    high += upgrade["high"]
    family = spell_family(spell)
    if family:
        low += spell_training[family]
        high += spell_training[family]

    if mage.mana < cost:
        slow_print("Not enough mana!")
        return None

    if spell in ("Minor Mend", "Greater Restore"):
        if mage.hp >= mage.max_hp:
            slow_print("You are already at full HP!")
            return None

        mage.mana -= cost
        heal_percent = 0.10 if spell == "Minor Mend" else 0.20
        healed = max(1, int(mage.max_hp * heal_percent))
        actual_heal = min(healed, mage.max_hp - mage.hp)
        mage.hp += actual_heal
        slow_print(f"You cast {spell}! {icon} It restores {actual_heal} HP.")
        return "healed"

    mage.mana -= cost

    if spell == "Reflect":
        slow_print("You prepare a reflective barrier…")
        return "reflect"
    if spell == "Dodge":
        slow_print("You prepare to dodge the next attack…")
        return "dodge"

    damage = random.randint(low, high)
    slow_print(f"You cast {spell}! {icon} It deals {damage} damage.")
    return damage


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
        heal = max(1, int(mage.max_hp * 0.40))
        actual_heal = min(heal, mage.max_hp - mage.hp)
        if actual_heal == 0:
            slow_print("You are already at full HP!")
            return None
        inventory["potions"] -= 1
        mage.hp += actual_heal
        slow_print(f"You drink a potion and restore {actual_heal} HP!")
        return "used"

    if choice == "2":
        if not inventory["scrolls"]:
            slow_print("You have no scrolls!")
            return None
        slow_print("\nYour scrolls:")
        for index, scroll in enumerate(inventory["scrolls"], 1):
            slow_print(f"{index}. {scroll}")
        scroll_choice = ask("Choose a scroll number")
        if not scroll_choice.isdigit():
            slow_print("Invalid choice.")
            return None
        scroll_choice = int(scroll_choice)
        if not 1 <= scroll_choice <= len(inventory["scrolls"]):
            slow_print("Invalid scroll.")
            return None

        scroll = inventory["scrolls"].pop(scroll_choice - 1)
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
        return damage

    slow_print("Invalid choice.")
    return None


# --- Combat ---
def award_victory(enemy):
    reward = enemy["reward"]
    slow_print(f"\nYou defeated the {enemy['name']}!")
    mage.gain_exp(reward)
    player["gems"] += reward
    slow_print(f"You gained {reward} EXP and {reward} gems!")


def battle(enemy, can_flee=True, player_attack_range=(2, 4)):
    slow_print(f"\nA {enemy['name']} appears!")
    enemy_hp = enemy["hp"]
    reflect_active = False
    dodge_active = False

    while enemy_hp > 0 and mage.hp > 0:
        slow_print(
            f"\nYour HP: {mage.hp}/{mage.max_hp}  "
            f"Mana: {mage.mana}/{mage.max_mana}"
        )
        slow_print(f"{enemy['name']} HP: {enemy_hp}")
        slow_print("\nChoose your action:")
        slow_print("1. Cast Spell")
        slow_print("2. Attack")
        slow_print("3. Use Item")
        if can_flee:
            slow_print("4. Run")

        action = ask("What will you do")
        turn_used = True

        if action == "1":
            for index, spell in enumerate(mage.spells, 1):
                slow_print(f"{index}. {spell} — {describe_spell(spell)}")
            slow_print(f"{len(mage.spells) + 1}. Cancel")
            spell_choice = ask("Choose a spell number")
            if not spell_choice.isdigit():
                slow_print("Invalid spell.")
                continue
            spell_choice = int(spell_choice)
            if spell_choice == len(mage.spells) + 1:
                continue
            if not 1 <= spell_choice <= len(mage.spells):
                slow_print("Invalid spell.")
                continue
            result = cast_spell(mage.spells[spell_choice - 1])
            if result is None:
                turn_used = False
            elif result == "reflect":
                reflect_active = True
            elif result == "dodge":
                dodge_active = True
            elif result == "healed":
                enemy_hp -= 0
            else:
                enemy_hp -= result

        elif action == "2":
            low, high = player_attack_range
            damage = random.randint(low, high)
            slow_print(f"You strike for {damage} damage!")
            enemy_hp -= damage

        elif action == "3":
            result = use_item()
            if result is None:
                turn_used = False
            elif isinstance(result, int):
                enemy_hp -= result

        elif action == "4" and can_flee:
            slow_print("You flee from battle!")
            return "fled"

        else:
            slow_print("Invalid action.")
            continue

        if not turn_used:
            continue

        if enemy_hp <= 0:
            award_victory(enemy)
            return "victory"

        slow_print(f"\nThe {enemy['name']} attacks!")
        if dodge_active:
            slow_print("You dodge the attack!")
            dodge_active = False
        elif reflect_active:
            slow_print("Your barrier reflects the attack!")
            enemy_hp -= enemy["atk"]
            reflect_active = False
            if enemy_hp <= 0:
                award_victory(enemy)
                return "victory"
        else:
            mage.hp -= enemy["atk"]
            slow_print(f"You take {enemy['atk']} damage!")
            if mage.hp <= 0:
                slow_print("You have fallen in battle…")
                return "defeat"

        mage.recover_mana(1)

    return "defeat" if mage.hp <= 0 else "victory"


def random_encounter():
    if random.random() < 0.5:
        return battle(random.choice(MONSTERS))
    slow_print("The hallway is quiet… for now.")
    return "safe"


# --- Shop and Lessons ---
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


def lessons():
    lessons_for_sale = [
        ("Fireball", 8),
        ("Fireball II", 14),
        ("Fireball III", 22),
        ("Ice Shard", 8),
        ("Ice Shard II", 14),
        ("Ice Shard III", 22),
        ("Advanced Spark", 8),
        ("Reflect", 0),
        ("Dodge", 0),
        ("Minor Mend", 5),
        ("Greater Restore", 12),
    ]
    one_time_lessons = {
        "Fireball", "Fireball II", "Fireball III",
        "Ice Shard", "Ice Shard II", "Ice Shard III",
        "Advanced Spark", "Reflect", "Dodge", "Minor Mend", "Greater Restore",
    }
    lesson_prerequisites = {
        "Fireball II": "Fireball",
        "Fireball III": "Fireball II",
        "Ice Shard II": "Ice Shard",
        "Ice Shard III": "Ice Shard II",
    }

    while True:
        available_lessons = []
        for spell, cost in lessons_for_sale:
            family = spell_family(spell)
            family_owned = family and any(
                known_spell in mage.spells for known_spell in SPELL_FAMILIES[family]
            )
            # Once the family is learned, its base lesson becomes repeatable training.
            if spell in ("Fireball", "Ice Shard") and family_owned:
                continue
            if spell in one_time_lessons and spell in mage.spells:
                continue
            if spell == "Advanced Spark" and "Spark" not in mage.spells:
                continue
            if spell == "Greater Restore" and "Minor Mend" not in mage.spells:
                continue
            prerequisite = lesson_prerequisites.get(spell)
            if prerequisite and prerequisite not in mage.spells:
                continue
            available_lessons.append((spell, cost, None))

        for family in SPELL_FAMILIES:
            if any(known_spell in mage.spells for known_spell in SPELL_FAMILIES[family]):
                training_cost = 8 + spell_training[family] * 4
                available_lessons.append((f"Train {family}", training_cost, family))

        slow_print("\n📘 Spell Classroom")
        lesson_choices = {}
        for index, (spell, cost, family) in enumerate(available_lessons, 1):
            lesson_choices[str(index)] = (spell, cost, family)
            price = "free" if cost == 0 else f"{cost} gems"
            if family:
                next_level = spell_training[family] + 2
                description = f"Increase {family} to Level {next_level} and boost its damage"
            else:
                description = describe_spell(spell)
            slow_print(f"{index}. Learn {spell} ({price}) — {description}")

        leave_choice = str(len(available_lessons) + 1)
        slow_print(f"{leave_choice}. Leave classroom")
        choice = ask("Choose a lesson")

        if choice == leave_choice:
            return
        if choice not in lesson_choices:
            slow_print("Invalid choice.")
            continue

        spell, cost, family = lesson_choices[choice]
        if player["gems"] < cost:
            slow_print("Not enough gems!")
            continue

        player["gems"] -= cost
        if family:
            spell_training[family] += 1
            slow_print(
                f"✨ {family} is now Level {spell_training[family] + 1}! "
                "Its damage has increased."
            )
            continue

        replacement = lesson_prerequisites.get(spell)
        if spell == "Advanced Spark":
            replacement = "Spark"
        elif spell == "Greater Restore":
            replacement = "Minor Mend"

        if replacement and replacement in mage.spells:
            mage.spells[mage.spells.index(replacement)] = spell
        else:
            mage.spells.append(spell)
        slow_print(f"✨ You learned {spell}!")


def door_event():
    while True:
        slow_print("\n🚪 A mysterious door stands before you.")
        slow_print("1. Open it")
        slow_print("2. Walk away")
        choice = ask("What do you do")
        if choice == "1":
            slow_print("You slowly open the door...")
            time.sleep(1)
            if random.random() < 0.5:
                reward = random.randint(5 + mage.level, 12 + (mage.level * 2))
                player["gems"] += reward
                slow_print(f"✨ You found {reward} gems!")
                return "safe"
            return battle(random.choice(MONSTERS))
        if choice == "2":
            slow_print("You leave the door alone.")
            return "safe"
        slow_print("Invalid choice.")


# --- Game Flow ---
def reset_game():
    global bosses_defeated
    mage.reset()
    player["gems"] = 0
    player["inventory"]["potions"] = 0
    player["inventory"]["scrolls"].clear()
    bosses_defeated = 0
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


def boss_battle():
    global bosses_defeated
    boss_number = bosses_defeated + 1
    if boss_number <= len(BOSS_NAMES):
        boss_name = BOSS_NAMES[boss_number - 1]
    else:
        boss_name = f"Shadow Lord Ascendant {boss_number - len(BOSS_NAMES)}"

    # Each victory unlocks a boss with more HP, attack, and rewards.
    boss = {
        "name": boss_name,
        "hp": 40 + (boss_number - 1) * 15,
        "atk": 7 + (boss_number - 1) * 2,
        "reward": 30 + (boss_number - 1) * 10,
    }
    slow_print(f"\n💀 Boss {boss_number}: {boss_name} emerges from the darkness!")
    slow_print(f"HP: {boss['hp']}  Attack: {boss['atk']}  Reward: {boss['reward']} EXP/gems")
    result = battle(boss, can_flee=False, player_attack_range=(3, 6))
    if result == "victory":
        bosses_defeated += 1
        slow_print(f"\n🏆 Boss {boss_number} defeated! The next boss is now available.")
    return result


def main_hall():
    while True:
        slow_print("\n🏛️ You enter the Academy Main Hall.")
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
        elif choice == "5":
            mage.hp = mage.max_hp
            mage.mana = mage.max_mana
            slow_print("You rest and recover your strength.")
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
        # Fleeing ends only that encounter; it is not treated as a loss.
        # Boss victories return to the hall, where the next boss can be faced.


def start_game():
    while True:
        reset_game()
        slow_print("✨ Welcome to LoopMage Academy!")
        slow_print("A magical trial awaits you...")
        player["name"] = ask("What is your name, apprentice")
        slow_print(f"\nWelcome, {player['name']}!")
        main_hall()
        return


if __name__ == "__main__":
    start_game()
