#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one line, at most 199 characters, to /output/entry.txt:
a Yelp-style review spoken by the game character itself.
"""

LINE = (
    "★☆☆☆☆ He hoards 99 elixirs 'for the final boss,' then lets "
    "a tutorial slime kill me because healing felt wasteful — "
    "I respawn, he calls it a strategy."
)

import os


def main() -> None:
    # Revised: validate the gate (1-199 chars, single line) before writing.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
