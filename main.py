#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (196 chars) describing a cat to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "My ginger tabby, one torn ear, sleeps on my keyboard at 3 a.m. "
    "purring like a broken fridge, and wakes only to shove my water glass "
    "off the desk with one deliberate paw, then watches me mop it up."
)


def main() -> None:
    # Fail fast on the gate: one line, 1-200 chars, not whitespace-only.
    if not LINE.strip() or "\n" in LINE or len(LINE) > 200:
        raise ValueError("entry line fails the 1-200 char single-line gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
