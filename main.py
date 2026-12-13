#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one line, at most 199 characters, to /output/entry.txt:
a Yelp-style review spoken by the game character, rating the
player who controls them.
"""

# Revised: two stars, not one, because the paladin still shows up;
# three concrete player habits (same spike trap, mid-boss texts,
# potions hoarded 'for later') so the funeral turn is earned.
LINE = (
    "★★☆☆☆ Twelve years a level-80 paladin and he still walks me "
    "into the same spike trap, pauses mid-boss to answer texts, "
    "and saves every health potion 'for later' — later is my "
    "funeral."
)

import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
