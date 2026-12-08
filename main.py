#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — writes the winning sentence to /output/entry.txt.

Deterministic, no network, no random. The sentence is a single idea (207 chars):
a countdown reminder on the profile so a missed day stops resetting streaks.
"""
from pathlib import Path

SENTENCE = (
    "Add a countdown reminder on the profile that shows the hours left to check in "
    "before the UTC day ends, so a missed day stops resetting streaks and more holders "
    "reach the 3, 7, 14 and 30-day milestone badges."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
