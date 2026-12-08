# Version 1.4 — Academy Quests

**Goal:** Add NPCs and longer-term goals that give hallway exploration and progression more context.

**Estimate:** Two to three weeks; high effort.

## Quest types

- Hunt a number of a specific monster.
- Defeat a number of bosses.
- Learn a spell or spell family.
- Earn or collect a gem target.

Example NPC: Professor Elric assigns “Defeat 10 Goblins” and rewards gems, a potion, or a unique spell.

## Quest data

Represent objectives with explicit type and target fields so different quest types can share progress code. Keep progress and completion in the save file.

```python
QUESTS = {
    "goblin_hunter": {
        "title": "Goblin Hunter",
        "description": "Defeat 10 Goblins for Professor Elric.",
        "type": "defeat_enemy",
        "target": "Goblin",
        "goal": 10,
        "reward": {"gems": 50, "potions": 1},
    },
}

quest_progress = {quest_id: 0 for quest_id in QUESTS}
completed_quests = set()


def record_quest_event(event_type, target, amount=1):
    for quest_id, quest in QUESTS.items():
        if quest_id in completed_quests:
            continue
        if quest["type"] == event_type and quest["target"] == target:
            quest_progress[quest_id] = min(
                quest["goal"], quest_progress[quest_id] + amount
            )
            if quest_progress[quest_id] >= quest["goal"]:
                complete_quest(quest_id)
```

Call `record_quest_event("defeat_enemy", enemy["name"])` from the victory reward path. For a boss quest, record a separate `defeat_boss` event only after the boss encounter succeeds. For spell-learning quests, record progress where the spell is actually learned—not when the classroom menu is opened.

## Reward and anti-duplication rules

Implement `complete_quest()` to mark completion before granting rewards, then grant each reward once. Decide whether quests are one-time, repeatable, or part of a chain and encode that explicitly. Do not infer completion from displayed text.

## Acceptance checklist

- Progress increases only for the matching event and never exceeds the goal.
- Fleeing or losing a fight does not count as a victory.
- Rewards are granted once, including after loading a save.
- Quest progress and completion persist.
- Invalid or unavailable quest rewards fail safely and are communicated to the player.
