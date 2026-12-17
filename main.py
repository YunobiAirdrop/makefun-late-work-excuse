#!/usr/bin/env python3
"""Funniest excuse for being late to work: one line to /output/entry.txt.
Deterministic, stdlib only. Gate: UTF-8, 1-140 characters."""
import os

# Revised after research: boss Marta addressed directly, scene pinned to
# 7:52, toddler jailer charges exactly 6 readings, two-word consequence.
LINE = (
    "Sorry, Marta \u2014 at 7:52 a neighbor's 3-year-old locked me in his "
    "playpen and charged 6 dinosaur-book readings for release. I roared."
)

def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

if __name__ == "__main__":
    main()
