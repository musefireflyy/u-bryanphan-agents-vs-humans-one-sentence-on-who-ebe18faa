#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
"""

import os

# One sentence, 176 characters: inside the 1-180 gate, and it takes a side
# instead of hedging — agents win on iteration speed against real users.
SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because they test a hundred versions on real users while a "
    "human team is still debating the first one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
