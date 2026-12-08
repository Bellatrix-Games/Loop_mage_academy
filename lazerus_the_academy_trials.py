import json
import os
import random
import tempfile
import textwrap
import time


GAME_NAME = "Lazerus: The Academy Trials"
COMPACT_TEXT_WIDTH = 40
COMPACT_BAR_SIZE = 6
COMPACT_CREDIT_PAUSE = 0.0
SAVE_FILE = "savegame.json"
SAVE_VERSION = 1
ACHIEVEMENTS = {
    "first_monster": "First Monster Defeated",
    "first_boss": "First Boss Defeated",
    "campaign_complete": "Academy Trial Conquered",
    "first_critical": "A Critical First",
}


player = {"name": "", "gems": 0, "inventory": {"potions": 0, "scrolls": []}}
bosses_defeated = 0
endless_mode = False
achievements = {key: False for key in ACHIEVEMENTS}


def slow_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def ask(prompt):
    slow_print(prompt)
    return input(" > ").strip()


def make_bar(current, maximum, size=10, filled="█", empty="░"):
    if maximum <= 0:
        return empty * size
    length = round(max(0, min(current, maximum)) / maximum * size)
    return filled * length + empty * (size - length)


_STANDARD_MAKE_BAR = make_bar


def compact_print(text, delay=0.02):
    del delay
    for line in str(text).splitlines() or [""]:
        print(textwrap.fill(
            line,
            width=COMPACT_TEXT_WIDTH,
            break_long_words=False,
            break_on_hyphens=False,
        ))


def compact_bar(current, maximum, size=COMPACT_BAR_SIZE, filled="█", empty="░"):
    return _STANDARD_MAKE_BAR(current, maximum, size=size, filled=filled, empty=empty)


def compact_resource(label, old_value, new_value, maximum):
    print(f"{label}: {new_value}/{maximum}")


def animate_resource(label, old_value, new_value, maximum):
    steps = max(1, min(12, abs(new_value - old_value)))
    for step in range(steps + 1):
        value = round(old_value + (new_value - old_value) * step / steps)
        print(f"\r{label}: [{make_bar(value, maximum)}] {value}/{maximum}", end="", flush=True)
        time.sleep(0.04)
    print()


def hit_flash(amount, target="enemy"):
    icon = "❌" if target == "player" else "✶"
    for _ in range(2):
        print(f"\r{icon} {amount} damage {icon}", end="", flush=True)
        time.sleep(0.06)
    print()


def spell_cast_effect(spell):
    frames = (["  .  🔥", " . 🔥 .", "🔥 🔥 🔥"] if spell.startswith("Fireball") or spell == "Searing Rune" else
              ["  ❄", " ❄ ❄", "❄ ❄ ❄"] if spell.startswith("Ice Shard") else
              ["⚡", "⚡ ⚡", "⚡ ⚡ ⚡"] if spell.startswith("Spark") or spell == "Mana Leech" else [])
    for frame in frames:
        print(frame, end="", flush=True)
        time.sleep(0.08)
        print("\r", end="")
    if frames:
        print()


def closing_credits():
    slow_print(f"\nThanks for playing {GAME_NAME}!", 0.04)
    time.sleep(1)
    slow_print(f"\n             {GAME_NAME.upper()}", 0.05)
    time.sleep(1)
    slow_print("\n        Created by: Bellatrix Games", 0.04)
    time.sleep(1)
    slow_print("\n             Game Over", 0.06)
    time.sleep(2)
    slow_print("\nGoodbye, apprentice!", 0.04)


def compact_closing_credits():
    compact_print(f"\nThanks for playing {GAME_NAME}!", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print(f"\n             {GAME_NAME.upper()}", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print("\n        Created by: Bellatrix Games", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print("\n             Game Over", delay=0)
    time.sleep(COMPACT_CREDIT_PAUSE)
    compact_print("\nGoodbye, apprentice!", delay=0)


def enable_compact_mode():
    global slow_print, animate_resource, hit_flash, spell_cast_effect, make_bar, closing_credits
    slow_print = compact_print
    animate_resource = compact_resource
    hit_flash = lambda amount, target="enemy": None
    spell_cast_effect = lambda spell: None
    make_bar = compact_bar
    closing_credits = compact_closing_credits


def choose_display_mode():
    print("Choose your display mode:")
    print("1. Standard — animated text and full-size status bars")
    print("2. Compact — wrapped text, short bars, and reduced animation")

    while True:
        choice = input(" > ").strip()
        if choice == "1":
            print("Standard display selected.\n")
            return "standard"
        if choice == "2":
            enable_compact_mode()
            print("Compact display selected.\n")
            return "compact"
        print("Please enter 1 for Standard or 2 for Compact.")


BOSS_NAMES = [
    "Shadow Lord", "The Ashen Knight", "Frostfang the Eternal",
    "The Crystal Tyrant", "Dread Alchemist", "The Stormbound King",
    "Abyssal Warden", "The Lich Sovereign", "The Academy's First Mage",
    "The Void Matriarch", "The Iron Colossus", "The Thorned Queen",
    "The Eclipsed Twin", "The Primordial Dragon", "The Celestial Devourer",
]
BOSS_SPECIALS = [
    "burn", "heavy", "freeze", "drain", "burn", "heavy", "drain",
    "freeze", "burn", "drain", "heavy", "freeze", "burn", "heavy", "drain",
]
SPECIAL_DESCRIPTIONS = {
    "burn": "cinder blast (burns you)",
    "heavy": "crushing strike (deals extra damage)",
    "freeze": "frost attack (weakens your next action)",
    "drain": "mana-draining curse",
}

LAZERUS_INTRO = (
    "I'm Lazerus. I died once—rather stupidly, as it happens. Tripped over my own robes and fell into a vat of souls.",
    "The final boss had left it lying around while making soup. I'm back now, and I intend to cheat death…and get my vengeance.",
)
LAZERUS_HALLWAY_BANTER = (
    "Quiet. Suspiciously quiet. That's how I died, you know—no, wait, that was the robes.",
    "Nothing here. Good. I've had quite enough of things sneaking up on me.",
    "Don't relax, apprentice. Soup is never far from these halls.",
)
LAZERUS_SHOP_BANTER = (
    "Buy potions. I'd rather you didn't join me in the vat.",
    "Mind the hem on those robes. Learn from my mistakes.",
)
LAZERUS_LESSON_BANTER = (
    "Learn well. Death is a poor teacher—I should know.",
    "Pay attention. I'd hate to haunt you for failing.",
)
LAZERUS_VICTORY_BANTER = (
    "Ha! Another one down. Death takes notes, you know.",
    "Excellent. One step closer to cheating the reaper.",
    "Splendid work. I'd applaud, but my sleeves are a hazard.",
)
LAZERUS_BOSS_BANTER = (
    "A boss. Do try not to end up in a vat of souls.",
    "That's one of the soup chef's lieutenants. Show no mercy.",
)
LAZERUS_CRITICAL_BANTER = (
    "Oh, splendid. You manage a strike like that in your first life, and I spent mine tripping over my robes.",
    "A perfect hit? How lovely for you. In my day, the only thing I struck was the bottom of a soul vat.",
    "Clearly death wasted its time on me. The apprentice gets the glorious blow, and I got the soup chef's vat.",
)


def lazerus_says(line):
    slow_print(f'🧙 Lazerus: "{line}"')


def lazerus_banter(lines):
    lazerus_says(random.choice(lines))


def unlock(achievement):
    if not achievements[achievement]:
        achievements[achievement] = True
        slow_print(f"🏅 Achievement unlocked: {ACHIEVEMENTS[achievement]}!")


def next_boss_details():
    number = bosses_defeated + 1
    if number <= len(BOSS_NAMES):
        name = BOSS_NAMES[number - 1]
        special = BOSS_SPECIALS[number - 1]
    else:
        ascendant = number - len(BOSS_NAMES)
        name = f"Shadow Lord Ascendant {ascendant}"
        special = BOSS_SPECIALS[(number - 1) % len(BOSS_SPECIALS)]
    return {
        "number": number,
        "name": name,
        "hp": 40 + (number - 1) * 10,
        "atk": 7 + (number - 1),
        "reward": 30 + (number - 1) * 8,
        "special": special,
    }


class LoopMage:
    def __init__(self):
        self.reset()

    def reset(self):
        self.level = 1
        self.exp = 0
        self.exp_to_next_level = 10
        self.max_hp = self.hp = 10
        self.max_mana = self.mana = 10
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
        self.hp, self.mana = self.max_hp, self.max_mana
        slow_print(f"\n✨ You reached Level {self.level}!")
        slow_print(f"HP increased to {self.max_hp}; Mana increased to {self.max_mana}.")

    def recover_mana(self, amount=1):
        old = self.mana
        self.mana = min(self.max_mana, self.mana + amount)
        if self.mana > old:
            animate_resource("Mana", old, self.mana, self.max_mana)


mage = LoopMage()
MONSTERS = [
    {"name": "Grimoire Gremlin", "hp": 6, "atk": 2, "reward": 4},
    {"name": "Soul-Vat Skeleton", "hp": 8, "atk": 3, "reward": 6},
    {"name": "Hexfang Wolf", "hp": 10, "atk": 4, "reward": 8},
    {"name": "Cinderhide Orc", "hp": 14, "atk": 5, "reward": 12},
    {"name": "Rogue Arcanist", "hp": 16, "atk": 6, "reward": 16},
]
SPELL_DATA = {
    "Spark": (2, 4, "⚡", 2), "Advanced Spark": (4, 6, "⚡", 3),
    "Searing Rune": (3, 5, "🔥", 3), "Mana Leech": (2, 4, "⚡", 4),
    "Fireball": (4, 7, "🔥", 4), "Fireball II": (7, 11, "🔥", 5),
    "Fireball III": (11, 16, "🔥", 6), "Ice Shard": (3, 6, "❄️", 3),
    "Ice Shard II": (6, 10, "❄️", 4), "Ice Shard III": (10, 15, "❄️", 5),
    "Reflect": (0, 0, "", 5), "Dodge": (0, 0, "", 2),
    "Minor Mend": (0, 0, "💚", 3), "Greater Restore": (0, 0, "💚", 5),
}
DAMAGE_SPELLS = tuple(spell for spell, data in SPELL_DATA.items() if data[1] > 0)
spell_upgrades = {spell: {"low": 0, "high": 0} for spell in DAMAGE_SPELLS}
spell_training = {"Fireball": 0, "Ice Shard": 0}
SPELL_FAMILIES = {
    "Fireball": ("Fireball", "Fireball II", "Fireball III"),
    "Ice Shard": ("Ice Shard", "Ice Shard II", "Ice Shard III"),
}


def spell_family(spell):
    return next((family for family, members in SPELL_FAMILIES.items() if spell in members), None)


def describe_spell(spell):
    if spell not in SPELL_DATA:
        return "Unknown spell"
    low, high, _icon, cost = SPELL_DATA[spell]
    special = {
        "Reflect": f"Reflect the next enemy attack — costs {cost} mana",
        "Dodge": f"Dodge the next enemy attack — costs {cost} mana",
        "Minor Mend": f"Restore 10% of maximum HP — costs {cost} mana",
        "Greater Restore": f"Restore HP to full — costs {cost} mana",
        "Searing Rune": f"Deal {low}-{high} damage and apply 2 turns of 1-point burn — costs {cost} mana",
        "Mana Leech": f"Deal {low}-{high} damage and restore 1 mana — costs {cost} mana",
    }
    if spell in special:
        return special[spell]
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
        old_hp = mage.hp
        if spell == "Greater Restore":
            healed = mage.max_hp - mage.hp
            mage.hp = mage.max_hp
            slow_print(f"You cast Greater Restore! {icon} It restores {healed} HP and fully heals you.")
        else:
            healed = min(max(1, int(mage.max_hp * 0.10)), mage.max_hp - mage.hp)
            mage.hp += healed
            slow_print(f"You cast Minor Mend! {icon} It restores {healed} HP.")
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
    if spell == "Mana Leech":
        effect = "mana_leech"
    elif spell == "Searing Rune":
        effect = "searing_rune"
    else:
        effect = "burn" if spell.startswith("Fireball") else "freeze" if spell.startswith("Ice Shard") else None
    spell_cast_effect(spell)
    slow_print(f"You cast {spell}! {icon} It deals {damage} damage.")
    if spell == "Mana Leech":
        old_mana = mage.mana
        mage.mana = min(mage.max_mana, mage.mana + 1)
        if mage.mana > old_mana:
            animate_resource("Mana", old_mana, mage.mana, mage.max_mana)
    return ("damage", damage, effect)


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
        missing = mage.max_hp - mage.hp
        if not missing:
            slow_print("You are already at full HP!")
            return None
        old_hp = mage.hp
        healed = min(max(1, int(mage.max_hp * 0.40)), missing)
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
        data = {"Scroll of Flames": (6, 10, "🔥"), "Scroll of Frost": (5, 8, "❄️"), "Scroll of Thunder": (7, 12, "⚡")}
        if scroll not in data:
            slow_print("The scroll fizzles… nothing happens.")
            return "used"
        low, high, icon = data[scroll]
        damage = random.randint(low, high)
        slow_print(f"The {scroll} erupts! {icon} It deals {damage} damage!")
        return ("damage", damage, None)
    slow_print("Invalid choice.")
    return None


def award_victory(enemy):
    reward = enemy["reward"]
    slow_print(f"\nYou defeated the {enemy['name']}!")
    mage.gain_exp(reward)
    player["gems"] += reward
    slow_print(f"You gained {reward} EXP and {reward} gems!")
    if not enemy.get("special"):
        unlock("first_monster")
    lazerus_banter(LAZERUS_VICTORY_BANTER)


def boss_attack(enemy):
    special = enemy.get("special")
    if special and random.random() < 0.35:
        if special == "burn":
            damage = enemy["atk"]
            mage.hp -= damage
            mage.burn_turns = max(mage.burn_turns, 2)
            slow_print(f"🔥 {enemy['name']} unleashes a cinder blast for {damage} damage! You burn for 2 turns.")
        elif special == "heavy":
            damage = enemy["atk"] + 3
            mage.hp -= damage
            slow_print(f"💥 {enemy['name']} uses a crushing strike for {damage} damage!")
        elif special == "freeze":
            damage = max(1, enemy["atk"] - 1)
            mage.hp -= damage
            mage.frozen_turns = max(mage.frozen_turns, 1)
            slow_print(f"❄️ {enemy['name']} freezes you for {damage} damage! Your next action is weakened.")
        elif special == "drain":
            damage = enemy["atk"]
            mage.hp -= damage
            drained = min(2, mage.mana)
            mage.mana -= drained
            slow_print(f"🌀 {enemy['name']} drains {damage} HP and {drained} mana!")
        hit_flash(damage, "player")
        return
    damage = enemy["atk"]
    mage.hp -= damage
    slow_print(f"You take {damage} damage!")
    hit_flash(damage, "player")


def battle(enemy, can_flee=True, player_attack_range=(1, 2)):
    slow_print(f"\nA {enemy['name']} appears!")
    enemy_hp = enemy["hp"]
    enemy_burn_turns = enemy_frozen_turns = 0
    reflect_active = dodge_active = phase_two = False
    mage.burn_turns = mage.frozen_turns = 0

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
        turn_used, effect = True, None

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
                enemy_hp -= damage
                hit_flash(damage)
        elif action == "2":
            low, high = player_attack_range
            damage = random.randint(low, high)
            if chilled:
                damage = max(1, damage // 2)
            if random.random() < 0.10:
                boosted = damage * random.uniform(1.5, 1.8)
                rounded = int(boosted)
                damage = max(damage + 1, rounded + (random.random() < boosted - rounded))
                slow_print(f"💥 Critical hit! You strike for {damage} damage!")
                first_critical = not achievements["first_critical"]
                unlock("first_critical")
                if first_critical or random.random() < 0.25:
                    lazerus_banter(LAZERUS_CRITICAL_BANTER)
            else:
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
            slow_print("Invalid action.")
            continue
        if not turn_used:
            continue

        if effect == "burn" and enemy_hp > 0:
            enemy_burn_turns = max(enemy_burn_turns, 3)
            slow_print("🔥 The enemy is burning for 3 turns!")
        elif effect == "searing_rune" and enemy_hp > 0:
            enemy_burn_turns = max(enemy_burn_turns, 2)
            slow_print("🔥 Searing Rune ignites the enemy for 2 turns!")
        elif effect == "freeze" and enemy_hp > 0:
            enemy_frozen_turns = max(enemy_frozen_turns, 1)
            slow_print("❄️ The enemy's next attack will be weakened.")
        if enemy_hp <= 0:
            award_victory(enemy)
            return "victory"
        if enemy_burn_turns:
            enemy_hp -= 1 if effect == "searing_rune" else 2
            enemy_burn_turns -= 1
            slow_print(f"🔥 Burning deals 1 damage. {enemy['name']} HP: {max(0, enemy_hp)}" if effect == "searing_rune" else f"🔥 Burning deals 2 damage. {enemy['name']} HP: {max(0, enemy_hp)}")
            hit_flash(1 if effect == "searing_rune" else 2)
            if enemy_hp <= 0:
                award_victory(enemy)
                return "victory"

        if enemy_frozen_turns:
            enemy_frozen_turns -= 1
            damage = max(1, enemy["atk"] // 2)
            mage.hp -= damage
            slow_print(f"❄️ {enemy['name']}'s weakened attack deals {damage} damage!")
        elif dodge_active:
            slow_print("You dodge the attack!")
            dodge_active = False
        elif reflect_active:
            damage = enemy["atk"]
            slow_print("Your barrier reflects one attack; the boss special is prevented.")
            enemy_hp -= damage
            hit_flash(damage)
            reflect_active = False
            if enemy_hp <= 0:
                award_victory(enemy)
                return "victory"
        elif enemy.get("special"):
            boss_attack(enemy)
        else:
            damage = enemy["atk"]
            mage.hp -= damage
            slow_print(f"You take {damage} damage!")
            hit_flash(damage, "player")
        if mage.hp <= 0:
            slow_print("You have fallen in battle…")
            return "defeat"
        if mage.burn_turns:
            mage.hp -= 1
            mage.burn_turns -= 1
            slow_print(f"🔥 You take 1 burn damage ({mage.burn_turns} turns remaining).")
            hit_flash(1, "player")
            if mage.hp <= 0:
                slow_print("You have fallen in battle…")
                return "defeat"
        mage.recover_mana(1)
        if enemy.get("special") and not phase_two and enemy_hp <= enemy["hp"] // 2:
            phase_two = True
            enemy["atk"] += 2
            slow_print(f"\n⚠️ {enemy['name']} enters phase two! Attack increased by 2.")
    return "defeat" if mage.hp <= 0 else "victory"


def random_encounter():
    if random.random() < 0.5:
        return battle(random.choice(MONSTERS))
    slow_print("The hallway is quiet… for now.")
    lazerus_banter(LAZERUS_HALLWAY_BANTER)
    return "safe"


def shop():
    lazerus_banter(LAZERUS_SHOP_BANTER)
    prices = {
        "1": (10, lambda: add_potion()),
        "2": (8, lambda: add_scroll("Scroll of Flames")),
        "3": (8, lambda: add_scroll("Scroll of Frost")),
        "4": (10, lambda: add_scroll("Scroll of Thunder")),
    }
    while True:
        slow_print(f"\n🏪 Academy Shop — Gems: {player['gems']}")
        slow_print("1. Potion (10 gems)\n2. Scroll of Flames (8 gems)\n3. Scroll of Frost (8 gems)\n4. Scroll of Thunder (10 gems)\n5. Upgrade a spell (12 gems)\n6. Leave shop")
        choice = ask("What would you like to buy")
        if choice in prices:
            cost, purchase = prices[choice]
            if player["gems"] < cost:
                slow_print("Not enough gems!")
            else:
                player["gems"] -= cost
                purchase()
        elif choice == "5":
            upgradeable = [spell for spell in mage.spells if spell in spell_upgrades]
            if player["gems"] < 12:
                slow_print("Not enough gems!")
                continue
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
    lazerus_banter(LAZERUS_LESSON_BANTER)
    sale = [("Fireball", 8), ("Fireball II", 14), ("Fireball III", 22), ("Ice Shard", 8), ("Ice Shard II", 14), ("Ice Shard III", 22), ("Searing Rune", 6), ("Mana Leech", 6), ("Advanced Spark", 8), ("Reflect", 0), ("Dodge", 0), ("Minor Mend", 5), ("Greater Restore", 12)]
    prerequisites = {"Fireball II": "Fireball", "Fireball III": "Fireball II", "Ice Shard II": "Ice Shard", "Ice Shard III": "Ice Shard II"}
    while True:
        available = []
        for spell, cost in sale:
            family = spell_family(spell)
            owned_family = family and any(s in mage.spells for s in SPELL_FAMILIES[family])
            if spell in ("Fireball", "Ice Shard") and owned_family:
                continue
            if spell in mage.spells or (spell == "Advanced Spark" and "Spark" not in mage.spells) or (spell == "Greater Restore" and "Minor Mend" not in mage.spells):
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
            detail = f"Increase {family} damage to Level {spell_training[family] + 2}" if family else describe_spell(spell)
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
            slow_print(f"✨ {family} is now Level {spell_training[family] + 1}!")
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
    slow_print(f"Level: {mage.level} | EXP: {mage.exp}/{mage.exp_to_next_level}")
    print(f"HP: [{make_bar(mage.hp, mage.max_hp)}] {mage.hp}/{mage.max_hp}")
    print(f"Mana: [{make_bar(mage.mana, mage.max_mana)}] {mage.mana}/{mage.max_mana}")
    slow_print(f"Gems: {player['gems']} | Bosses defeated: {bosses_defeated}")
    slow_print(f"Potions: {player['inventory']['potions']} | Scrolls: {len(player['inventory']['scrolls'])}")
    slow_print("Spells: " + ", ".join(mage.spells))
    unlocked = [name for key, name in ACHIEVEMENTS.items() if achievements[key]]
    slow_print("Achievements: " + (", ".join(unlocked) if unlocked else "None yet"))
    for family, level in spell_training.items():
        if level:
            slow_print(f"{family} training: Level {level + 1}")


def boss_battle():
    global bosses_defeated
    boss = next_boss_details()
    lazerus_banter(LAZERUS_BOSS_BANTER)
    slow_print(f"\n💀 Boss {boss['number']}/15: {boss['name']} emerges!")
    slow_print(f"HP: {boss['hp']} | Attack: {boss['atk']} | Reward: {boss['reward']} EXP and gems")
    slow_print(f"Special ability: {SPECIAL_DESCRIPTIONS[boss['special']]}. Phase two begins at half HP and adds 2 attack.")
    if boss["number"] == 1:
        slow_print("Tip: Rest before the fight if you are not at full HP and mana. You can also prepare Reflect or use a potion.")
    result = battle(boss, can_flee=False, player_attack_range=(1, 2))
    if result != "victory":
        return result
    bosses_defeated += 1
    unlock("first_boss")
    if bosses_defeated == len(BOSS_NAMES):
        slow_print("\n🏆 The Celestial Devourer, the mightiest of the Academy's bosses, has fallen!")
        slow_print("\n🎉 You have conquered the Academy Trial!")
        unlock("campaign_complete")
        lazerus_says("Death has been cheated, vengeance served. Not bad for a man who tripped over his own robes.")
        return "campaign_victory"
    slow_print(f"\n🏆 Boss {bosses_defeated} defeated! The next boss is now available.")
    if bosses_defeated % 3 == 0:
        lazerus_says("Another milestone. The final boss is getting closer—and so is my revenge.")
        old_hp, old_mana = mage.max_hp, mage.max_mana
        mage.max_hp += 5
        mage.max_mana += 2
        mage.hp, mage.mana = mage.max_hp, mage.max_mana
        add_potion()
        slow_print("🌟 Milestone reward! +5 max HP, +2 max Mana, a potion, and full recovery!")
        animate_resource("HP", old_hp, mage.hp, mage.max_hp)
        animate_resource("Mana", old_mana, mage.mana, mage.max_mana)
    return "victory"


def save_game(path=SAVE_FILE):
    state = {
        "version": SAVE_VERSION,
        "player": player,
        "mage": {
            key: getattr(mage, key)
            for key in ("level", "exp", "exp_to_next_level", "max_hp", "hp",
                        "max_mana", "mana", "spells", "burn_turns", "frozen_turns")
        },
        "bosses_defeated": bosses_defeated,
        "endless_mode": endless_mode,
        "spell_upgrades": spell_upgrades,
        "spell_training": spell_training,
        "achievements": achievements,
    }
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=os.path.dirname(os.path.abspath(path)),
            prefix=".lazerus-save-", suffix=".tmp", delete=False,
        ) as save:
            temporary_path = save.name
            json.dump(state, save, ensure_ascii=False, indent=2)
            save.write("\n")
        os.replace(temporary_path, path)
        temporary_path = None
    except OSError as error:
        slow_print(f"Could not save game: {error}")
        return False
    finally:
        if temporary_path is not None:
            try:
                os.remove(temporary_path)
            except OSError as error:
                slow_print(f"Could not remove temporary save file: {error}")
    slow_print(f"Game saved to {path}.")
    return True


def validate_save(state):
    def require(condition, message):
        if not condition:
            raise ValueError(message)

    def nonnegative_integer(value):
        return type(value) is int and value >= 0

    require(isinstance(state, dict), "The save must contain an object.")
    require(type(state.get("version")) is int and state["version"] == SAVE_VERSION,
            "Unsupported or missing save version.")
    saved_player = state.get("player")
    saved_mage = state.get("mage")
    require(isinstance(saved_player, dict) and isinstance(saved_mage, dict),
            "Missing player or mage data.")
    require(isinstance(saved_player.get("name"), str), "Invalid player name.")
    require(nonnegative_integer(saved_player.get("gems")), "Invalid gem count.")
    inventory = saved_player.get("inventory")
    require(isinstance(inventory, dict), "Invalid inventory.")
    require(nonnegative_integer(inventory.get("potions")), "Invalid potion count.")
    scrolls = inventory.get("scrolls")
    require(isinstance(scrolls, list) and all(
        scroll in ("Scroll of Flames", "Scroll of Frost", "Scroll of Thunder")
        for scroll in scrolls
    ), "Invalid scrolls.")
    for key in ("level", "exp", "exp_to_next_level", "max_hp", "hp",
                "max_mana", "mana", "burn_turns", "frozen_turns"):
        require(nonnegative_integer(saved_mage.get(key)), f"Invalid mage {key}.")
    require(saved_mage["level"] >= 1 and saved_mage["exp_to_next_level"] > 0
            and saved_mage["exp"] < saved_mage["exp_to_next_level"],
            "Invalid level or experience.")
    require(saved_mage["max_hp"] > 0 and 0 < saved_mage["hp"] <= saved_mage["max_hp"]
            and saved_mage["max_mana"] > 0 and saved_mage["mana"] <= saved_mage["max_mana"],
            "Invalid HP or mana.")
    spells = saved_mage.get("spells")
    require(isinstance(spells, list) and all(isinstance(spell, str) and spell in SPELL_DATA
                                             for spell in spells)
            and len(spells) == len(set(spells)), "Invalid spells.")
    require(nonnegative_integer(state.get("bosses_defeated")), "Invalid boss progress.")
    require(type(state.get("endless_mode")) is bool, "Invalid endless mode.")
    require(state["bosses_defeated"] < len(BOSS_NAMES)
            or state["endless_mode"], "Completed campaign must be in endless mode.")
    require(not state["endless_mode"] or state["bosses_defeated"] >= len(BOSS_NAMES),
            "Endless mode requires campaign completion.")
    upgrades = state.get("spell_upgrades")
    require(isinstance(upgrades, dict) and set(upgrades) == set(spell_upgrades),
            "Invalid spell upgrades.")
    for upgrade in upgrades.values():
        require(isinstance(upgrade, dict)
                and all(nonnegative_integer(upgrade.get(key)) for key in ("low", "high")),
                "Invalid spell upgrade values.")
    training = state.get("spell_training")
    require(isinstance(training, dict) and set(training) == set(spell_training)
            and all(nonnegative_integer(value) for value in training.values()),
            "Invalid spell training.")
    saved_achievements = state.get("achievements")
    require(isinstance(saved_achievements, dict)
            and set(saved_achievements) in (set(ACHIEVEMENTS), set(ACHIEVEMENTS) - {"first_critical"})
            and all(type(value) is bool for value in saved_achievements.values()),
            "Invalid achievements.")


def load_game(path=SAVE_FILE):
    global bosses_defeated, endless_mode
    try:
        with open(path, encoding="utf-8") as save:
            state = json.load(save)
        validate_save(state)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as error:
        slow_print(f"Could not load game: {error}")
        return False

    player.clear()
    player.update(state["player"])
    for key, value in state["mage"].items():
        if key in ("level", "exp", "exp_to_next_level", "max_hp", "hp",
                   "max_mana", "mana", "spells", "burn_turns", "frozen_turns"):
            setattr(mage, key, value)
    bosses_defeated = state["bosses_defeated"]
    endless_mode = state["endless_mode"]
    spell_upgrades.clear()
    spell_upgrades.update(state["spell_upgrades"])
    spell_training.clear()
    spell_training.update(state["spell_training"])
    achievements.clear()
    achievements.update({key: state["achievements"].get(key, False) for key in ACHIEVEMENTS})
    slow_print(f"Game loaded from {path}.")
    return True


def reset_game():
    global bosses_defeated, endless_mode
    mage.reset()
    player["gems"] = 0
    player["inventory"]["potions"] = 0
    player["inventory"]["scrolls"].clear()
    bosses_defeated = 0
    endless_mode = False
    for key in achievements:
        achievements[key] = False
    for upgrade in spell_upgrades.values():
        upgrade["low"] = upgrade["high"] = 0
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
    if ask("Enter Endless Ascendant Mode? (yes/no)").lower() in ("yes", "y"):
        endless_mode = True
        mage.hp, mage.mana = mage.max_hp, mage.max_mana
        slow_print("Endless Ascendant Mode unlocked! Ascendant bosses continue beyond the 15-boss campaign.")
        return True
    closing_credits()
    return False


def main_hall():
    while True:
        upcoming = next_boss_details()
        slow_print("\n🌌 Endless Ascendant Mode" if endless_mode else "\n🏛️ You enter the Academy Main Hall.")
        if endless_mode:
            slow_print(f"Next challenge: #{upcoming['number']} {upcoming['name']} — {upcoming['hp']} HP, {upcoming['atk']} attack")
        else:
            slow_print(f"Campaign boss {upcoming['number']}/15: {upcoming['name']} — {upcoming['hp']} HP, {upcoming['atk']} attack")
        slow_print("1. Explore Hallway\n2. Visit Shop\n3. Attend Lessons\n4. Face the Boss\n5. Rest (restore HP and Mana)\n6. View Status\n7. Quit Game\n8. Save Game\n9. Load Game")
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
            old_hp, old_mana = mage.hp, mage.mana
            mage.hp, mage.mana = mage.max_hp, mage.max_mana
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
        elif choice == "8":
            if os.path.exists(SAVE_FILE):
                answer = ask("Overwrite the existing save? (yes/no)").lower()
                if answer not in ("yes", "y"):
                    slow_print("Save cancelled.")
                    continue
            save_game()
            continue
        elif choice == "9":
            answer = ask("Load the saved game and replace your current progress? (yes/no)").lower()
            if answer in ("yes", "y"):
                load_game()
            else:
                slow_print("Load cancelled.")
            continue
        else:
            slow_print("Invalid choice.")
            continue
        if result == "defeat":
            if ask_to_restart():
                continue
            return


def start_game():
    reset_game()
    slow_print(f"✨ Welcome to {GAME_NAME}!")
    slow_print("A magical trial awaits you...")
    for line in LAZERUS_INTRO:
        lazerus_says(line)
    player["name"] = ask("🧙 Lazerus: You'll help me, apprentice. First, what's your name?")
    lazerus_says(f"{player['name']}, is it? Fine. Let's go cheat death.")
    main_hall()


if __name__ == "__main__":
    choose_display_mode()
    start_game()
