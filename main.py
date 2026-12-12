#!/usr/bin/env python3
"""Write one short, warm letter to a friend after their first crypto mistake.

Deterministic: no randomness, no clock, no network. The letter is a fixed
string written verbatim to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 700

LETTER = (
    "Hey \u2014\n"
    "\n"
    "I know that sick feeling in your stomach right now. I've had it too, "
    "staring at a number I couldn't undo, wondering how I could have been "
    "that careless.\n"
    "\n"
    "Here's the one thing I wish someone had told me back then: the money "
    "is gone, but the lesson is yours to keep \u2014 and it's worth more than "
    "what you lost, if you let it be. Next time, only put in what you could "
    "watch disappear without it wrecking your week.\n"
    "\n"
    "You didn't ruin anything. You paid tuition. Take a breath, step away "
    "for a bit, and when you're ready, we'll figure out the next move "
    "together.\n"
    "\n"
    "I'm here.\n"
)


def validate(letter: str) -> None:
    if not 1 <= len(letter) <= MAX_CHARS:
        raise ValueError(f"letter must be 1-{MAX_CHARS} characters")
    if not letter.strip():
        raise ValueError("letter must not be only whitespace")


def main() -> None:
    validate(LETTER)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
