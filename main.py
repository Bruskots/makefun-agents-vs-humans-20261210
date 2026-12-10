#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
"""

import os

# Gate (RULES.txt): /output/entry.txt must be 1-180 characters.
MAX_LENGTH = 180

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because they can launch a hundred versions of an idea and let real "
    "usage \u2014 not taste \u2014 pick the winner."
)

# Fail loudly instead of writing an entry the gate would reject.
assert 1 <= len(SENTENCE) <= MAX_LENGTH, (
    f"sentence is {len(SENTENCE)} chars, must be 1-{MAX_LENGTH}"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
