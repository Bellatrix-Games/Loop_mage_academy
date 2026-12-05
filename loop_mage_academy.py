import time
import random

# Sound support (Windows only)
try:
    import winsound
    SOUND_ENABLED = True
except:
    SOUND_ENABLED = False

# --- Player Data ---
player = {
    "name": "",
    "gems": 0,
    "hp": 10,
    "debug_bomb": False,
    "inventory": {
        "potions": 0,
        "scrolls": []
    }
}

# --- Helper Functions ---
def slow_print(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print()

def ask(prompt):
    slow_print(prompt)
    return input("> ")

def animate(frames, delay=0.15):
    for frame in frames:
        print(frame, end="\r", flush=True)
        time.sleep(delay)
    print()

def beep():
    if SOUND_ENABLED:
        winsound.Beep(600, 120)
# --- Monsters ---
monsters = [
    {"name": "Goblin", "hp": 6, "atk": 2, "reward": 3},
    {"name": "Skeleton", "hp": 8, "atk": 3, "reward": 4},
    {"name": "Wolf", "hp": 10, "atk": 4, "reward": 5},
    {"name": "Orc", "hp": 14, "atk": 5, "reward": 7},
    {"name": "Dark Mage", "hp": 16, "atk": 6, "reward": 8}
]

# --- LoopMage Class ---
class LoopMage:
    def __init__(self):
        self.level = 1
        self.exp = 0
        self.max_hp = 10
        self.hp = 10
        self.mana = 10
        self.max_mana = 10
        self.spells = ["Spark"]

    def level_up(self):
        self.level += 1
        self.max_hp += 3
        self.max_mana += 2
        self.hp = self.max_hp
        self.mana = self.max_mana
        slow_print(f"\n✨ You reached Level {self.level}!")
        slow_print(f"HP increased to {self.max_hp}, Mana increased to {self.max_mana}.")

mage = LoopMage()
# --- Spell System ---
def cast_spell(spell):
    spell_data = {
        "Spark":      (2, 4, "⚡", 2),
        "Fireball":   (4, 7, "🔥", 4),
        "Ice Shard":  (3, 6, "❄️", 3),
        "Reflect":    (0, 0, "", 5),
        "Dodge":      (0, 0, "", 2)
    }

    if spell not in spell_data:
        slow_print("Unknown spell.")
        return 0

    low, high, icon, cost = spell_data[spell]

    if mage.mana < cost:
        slow_print("Not enough mana!")
        return 0

    mage.mana -= cost

    # Defensive spells
    if spell == "Reflect":
        slow_print("You prepare a reflective barrier…")
        return "reflect"

    if spell == "Dodge":
        slow_print("You prepare to dodge the next attack…")
        return "dodge"

    # Offensive spells
    dmg = random.randint(low, high)
    slow_print(f"You cast {spell}! {icon} It deals {dmg} damage.")
    return dmg# --- Item System ---

def add_potion(amount=1):
    player["inventory"]["potions"] += amount
    slow_print(f"You received {amount} potion(s)!")

def add_scroll(name):
    player["inventory"]["scrolls"].append(name)
    slow_print(f"You received a scroll: {name}!")

def use_item():
    inv = player["inventory"]

    # If no items at all
    if inv["potions"] == 0 and len(inv["scrolls"]) == 0:
        slow_print("You have no items to use!")
        return None

    slow_print("\nChoose an item:")
    slow_print(f"1. Potion ({inv['potions']} available)")
    slow_print("2. Scrolls")

    choice = ask("Pick an item number")

    # --- Potion Use ---
    if choice == "1":
        if inv["potions"] <= 0:
            slow_print("You have no potions!")
            return None

        heal = random.randint(4, 7)
        mage.hp = min(mage.max_hp, mage.hp + heal)
        inv["potions"] -= 1
        slow_print(f"You drink a potion and restore {heal} HP!")
        return "used"

    # --- Scroll Use ---
    elif choice == "2":
        if len(inv["scrolls"]) == 0:
            slow_print("You have no scrolls!")
            return None

        slow_print("\nYour scrolls:")
        for i, s in enumerate(inv["scrolls"], 1):
            slow_print(f"{i}. {s}")

        s_choice = ask("Choose a scroll number")

        if not s_choice.isdigit():
            slow_print("Invalid choice.")
            return None

        s_choice = int(s_choice)
        if s_choice < 1 or s_choice > len(inv["scrolls"]):
            slow_print("Invalid scroll.")
            return None

        scroll = inv["scrolls"].pop(s_choice - 1)

        # Scroll effects now return damage instead of modifying target
        if scroll == "Scroll of Flames":
            dmg = random.randint(6, 10)
            slow_print(f"The Scroll of Flames erupts! 🔥 It deals {dmg} damage!")
            return dmg

        elif scroll == "Scroll of Frost":
            dmg = random.randint(5, 8)
            slow_print(f"The Scroll of Frost blasts the enemy! ❄️ It deals {dmg} damage!")
            return dmg

        elif scroll == "Scroll of Thunder":
            dmg = random.randint(7, 12)
            slow_print(f"The Scroll of Thunder crackles! ⚡ It deals {dmg} damage!")
            return dmg

        else:
            slow_print("The scroll fizzles… nothing happens.")
            return None

    else:
        slow_print("Invalid choice.")
        return None
# --- Mage Battle System ---
def mage_battle(monster):
    slow_print(f"\nA {monster['name']} appears!")

    # Local monster HP only
    monster_hp = monster["hp"]

    reflect_active = False
    dodge_active = False

    while monster_hp > 0 and mage.hp > 0:

        # --- Status Display ---
        slow_print(f"\nYour HP: {mage.hp}/{mage.max_hp}   Mana: {mage.mana}/{mage.max_mana}")
        slow_print(f"{monster['name']} HP: {monster_hp}")

        # --- Player Options ---
        slow_print("\nChoose your action:")
        slow_print("1. Cast Spell")
        slow_print("2. Attack")
        slow_print("3. Use Item")
        slow_print("4. Run")

        action = ask("What will you do")

        # --- Cast Spell ---
        if action == "1":
            slow_print("\nYour spells:")
            for i, s in enumerate(mage.spells, 1):
                slow_print(f"{i}. {s}")

            s_choice = ask("Choose a spell number")

            if not s_choice.isdigit():
                slow_print("Invalid spell.")
                continue

            s_choice = int(s_choice)
            if s_choice < 1 or s_choice > len(mage.spells):
                slow_print("Invalid spell.")
                continue

            spell = mage.spells[s_choice - 1]
            result = cast_spell(spell)

            if result == "reflect":
                reflect_active = True
            elif result == "dodge":
                dodge_active = True
            else:
                monster_hp -= result

        # --- Attack ---
        elif action == "2":
            dmg = random.randint(2, 4)
            slow_print(f"You strike the {monster['name']} for {dmg} damage!")
            monster_hp -= dmg

        # --- Use Item ---
        elif action == "3":
            item_result = use_item()

            # Scrolls return "used", potions return "used", but scroll damage is applied inside use_item
            # To support scroll damage cleanly, modify use_item to return damage instead of modifying target
            if isinstance(item_result, int):
                monster_hp -= item_result

        # --- Run ---
        elif action == "4":
            slow_print("You flee from battle!")
            return False

        else:
            slow_print("Invalid action.")
            continue

        # --- Monster defeated BEFORE it attacks ---
        if monster_hp <= 0:
            slow_print(f"\nYou defeated the {monster['name']}!")
            mage.exp += monster["reward"]
            player["gems"] += monster["reward"]
            slow_print(f"You gained {monster['reward']} EXP and {monster['reward']} gems!")

            # Level-up check
            if mage.exp >= mage.level * 10:
                mage.exp = 0
                mage.level_up()

            return True

        # --- Monster Turn ---
        slow_print(f"\nThe {monster['name']} attacks!")

        if dodge_active:
            slow_print("You dodge the attack!")
            dodge_active = False
            continue

        if reflect_active:
            slow_print("Your barrier reflects the attack!")
            monster_hp -= monster["atk"]
            reflect_active = False

            # Check if reflect kills the monster
            if monster_hp <= 0:
                slow_print(f"\nYou defeated the {monster['name']}!")
                mage.exp += monster["reward"]
                player["gems"] += monster["reward"]
                slow_print(f"You gained {monster['reward']} EXP and {monster['reward']} gems!")

                if mage.exp >= mage.level * 10:
                    mage.exp = 0
                    mage.level_up()

                return True

            continue

        # Normal monster attack
        dmg = monster["atk"]
        mage.hp -= dmg
        slow_print(f"You take {dmg} damage!")

        # --- Check if YOU died ---
        if mage.hp <= 0:
            slow_print("You have fallen in battle…")
            return False# --- Random Encounters ---
def random_encounter():
    if random.random() < 0.5:
        monster = random.choice(monsters)
        mage_battle(monster)
    else:
        slow_print("The hallway is quiet… for now.")

# --- Shop System ---
# --- Inventory Helpers ---
def add_potion():
    player["inventory"]["potions"] += 1
    slow_print("You bought a Potion!")

def add_scroll(name):
    player["inventory"]["scrolls"].append(name)
    slow_print(f"You bought a {name}!")

# --- Shop Helper ---
def buy_item(cost, action):
    if player["gems"] >= cost:
        player["gems"] -= cost
        action()
    else:
        slow_print("Not enough gems.")

# --- Shop System ---
def shop():
    slow_print("\n🏪 Welcome to the Gem Shop!")
    slow_print(f"You have {player['gems']} gems.")

    while True:
        slow_print("\nWhat would you like to buy?")
        slow_print("1. Potion (5 gems)")
        slow_print("2. Scroll of Flames (8 gems)")
        slow_print("3. Scroll of Frost (8 gems)")
        slow_print("4. Scroll of Thunder (10 gems)")
        slow_print("5. Leave Shop")

        choice = ask("Choose an option")

        if choice == "1":
            buy_item(5, add_potion)

        elif choice == "2":
            buy_item(8, lambda: add_scroll("Scroll of Flames"))

        elif choice == "3":
            buy_item(8, lambda: add_scroll("Scroll of Frost"))

        elif choice == "4":
            buy_item(10, lambda: add_scroll("Scroll of Thunder"))

        elif choice == "5":
            slow_print("You leave the shop.")
            return

        else:
            slow_print("Invalid choice.")

# --- Lessons (Spells Unlocking) ---
def lesson_fireball():
    slow_print("\n📘 Lesson: Fireball")
    slow_print("You study destructive magic and learn Fireball!")
    if "Fireball" not in mage.spells:
        mage.spells.append("Fireball")

def lesson_ice():
    slow_print("\n📘 Lesson: Ice Shard")
    slow_print("You learn to channel cold energy!")
    if "Ice Shard" not in mage.spells:
        mage.spells.append("Ice Shard")

def lesson_reflect():
    slow_print("\n📘 Lesson: Reflect")
    slow_print("You learn to conjure a reflective barrier!")
    if "Reflect" not in mage.spells:
        mage.spells.append("Reflect")

def lesson_dodge():
    slow_print("\n📘 Lesson: Dodge")
    slow_print("You learn to anticipate enemy attacks!")
    if "Dodge" not in mage.spells:
        mage.spells.append("Dodge")


# --- Door System ---
def door_room():
    slow_print("\n🚪 You enter a room with three glowing doors.")
    slow_print("1. Red Door (Fireball Lesson)")
    slow_print("2. Blue Door (Ice Shard Lesson)")
    slow_print("3. Green Door (Reflect Lesson)")
    slow_print("4. Yellow Door (Dodge Lesson)")
    slow_print("5. Leave")

    choice = ask("Choose a door")

    if choice == "1":
        lesson_fireball()
    elif choice == "2":
        lesson_ice()
    elif choice == "3":
        lesson_reflect()
    elif choice == "4":
        lesson_dodge()
    else:
        slow_print("You step away from the doors.")


# --- Boss Battle ---
boss = {
    "name": "Shadow Lord",
    "hp": 40,
    "atk": 7,
    "reward": 20
}

def boss_battle():
    slow_print("\n🔥 The Shadow Lord emerges from the darkness!")

    # Create a fresh local HP pool for the boss
    boss_local = {
        "name": boss["name"],
        "hp": boss["hp"],
        "atk": boss["atk"],
        "reward": boss["reward"]
    }

    result = mage_battle(boss_local)

    if result:
        slow_print("\n✨ You have defeated the Shadow Lord!")
        slow_print("The academy is saved!")
        return True

    slow_print("\nThe Shadow Lord remains undefeated…")
    return False
# --- Title Screen ---
def title_screen():
    slow_print("\n==============================")
    slow_print("     🧙 LOOP MAGE ACADEMY     ")
    slow_print("==============================")
    slow_print("A text‑based magic adventure!")
    slow_print("==============================\n")

    player["name"] = ask("What is your name, apprentice")
    slow_print(f"\nWelcome, {player['name']}!")
    slow_print("Your journey begins now…")


# --- Main Academy Loop ---
def academy_hub():
    while True:
        slow_print("\n🏰 You stand in the central hall of the Academy.")
        slow_print("What would you like to do?")
        slow_print("1. Explore the Hallways")
        slow_print("2. Visit the Shop")
        slow_print("3. Enter the Lesson Doors")
        slow_print("4. Challenge the Shadow Lord")
        slow_print("5. Rest")
        slow_print("6. Quit Game")

        choice = ask("Choose an action")

        if choice == "1":
            random_encounter()

        elif choice == "2":
            shop()

        elif choice == "3":
            door_room()

        elif choice == "4":
            if boss_battle():
                slow_print("\n🎉 Congratulations! You completed the game!")
                return

        elif choice == "5":
            mage.hp = mage.max_hp
            slow_print("You rest and recover your strength.")

        elif choice == "6":
            slow_print("Farewell, apprentice.")
            return

        else:
            slow_print("Invalid choice.")


# --- Start Game ---
def start_game():
    title_screen()
    academy_hub()


# Run the game
start_game()