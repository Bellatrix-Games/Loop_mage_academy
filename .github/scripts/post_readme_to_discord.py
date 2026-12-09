import json
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


SECTIONS = ("How to Play", "Spell Progression", "Recent Updates", "Updates Coming Soon")
README_URL = "https://github.com/Bellatrix-Games/lazerus_the_academy_trials#readme"
USER_AGENT = "DiscordBot (https://github.com/Bellatrix-Games/lazerus_the_academy_trials, 1.0)"
MAX_MESSAGE = 1900


def build_messages(readme):
    sections = {}
    current = None
    for line in readme.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            if current in SECTIONS:
                sections[current] = []
        elif current in sections:
            sections[current].append(line)

    missing = [title for title in SECTIONS if title not in sections]
    if missing:
        raise ValueError(f"README is missing sections: {', '.join(missing)}")
    messages = [f"**Lazerus: The Academy Trials**\nGame guide and updates: {README_URL}"]
    for title in SECTIONS:
        text = f"**{title}**\n" + "\n".join(sections[title]).strip()
        while len(text) > MAX_MESSAGE:
            split = text.rfind("\n", 0, MAX_MESSAGE + 1)
            if split <= 0:
                split = MAX_MESSAGE
            messages.append(text[:split])
            text = text[split:].lstrip("\n")
        if text:
            messages.append(text)
    return messages


def main():
    webhook = os.environ.get("DISCORD_WEBHOOK", "")
    if not re.fullmatch(r"https://(?:discord\.com|discordapp\.com)/api/webhooks/\d+/[\w-]+", webhook):
        raise ValueError("DISCORD_WEBHOOK must be a Discord webhook URL without /github.")
    readme = Path("README.md").read_text(encoding="utf-8")
    for message in build_messages(readme):
        payload = json.dumps({"content": message, "allowed_mentions": {"parse": []}}).encode("utf-8")
        request = Request(webhook + "?wait=true", data=payload, headers={
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        })
        with urlopen(request, timeout=30) as response:
            if response.status != 200:
                raise ValueError(f"Discord returned HTTP {response.status}.")
    print("Posted the README guide and updates to Discord.")


if __name__ == "__main__":
    try:
        main()
    except HTTPError as error:
        print(f"Discord rejected a post with HTTP {error.code}; earlier messages may have been posted.", file=sys.stderr)
        sys.exit(1)
    except (OSError, ValueError, URLError) as error:
        print(f"Could not post README updates: {error}", file=sys.stderr)
        sys.exit(1)
