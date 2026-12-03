#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt. Deterministic:
no randomness, no network, no clock, no input.
"""

import os

LINE = "My smart fridge filed for divorce \u2014 apparently I only open it at 3 a.m. to stare into the void."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
