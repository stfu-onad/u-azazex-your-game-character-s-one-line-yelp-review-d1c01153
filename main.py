#!/usr/bin/env python3
# Character-as-reviewer entry: the avatar rates its puppeteer.
# One star for a player who treats healing items as museum pieces.
# Ninety-nine elixirs saved, one tutorial slime victorious.
import os

VERDICT = (
    "★☆☆☆☆ He hoards 99 elixirs 'for the final boss,' then lets "
    "a tutorial slime kill me because healing felt wasteful — "
    "I respawn, he calls it a strategy."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def render() -> str:
    """Return the single review line, trimmed of stray whitespace."""
    return VERDICT.strip()


def publish(text: str) -> None:
    """Write the review where the grader expects to find it."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)


def check_gate(text: str) -> None:
    """Guard the contest gate: one line, 1 to 199 characters."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"review length {len(text)} outside 1..199")
    if "\n" in text:
        raise ValueError("review must stay on a single line")


if __name__ == "__main__":
    review = render()
    check_gate(review)
    publish(review)
