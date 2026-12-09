#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes one line (<=200 chars) to /output/entry.txt describing Mimi, a
British Shorthair with copper eyes. Pure stdlib; deterministic.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "Copper eyes, blue-grey fur, zero remorse: Mimi wakes me at 4 a.m. "
    "for a breakfast she already ate, steals the only sunny chair, "
    "and has now murdered three houseplants in plain sight."
)


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-200 chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
