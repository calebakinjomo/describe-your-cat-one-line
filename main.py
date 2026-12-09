#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (173 chars) describing a cat to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "My ginger tabby, one torn ear, sleeps across my keyboard at 3 a.m. "
    "purring like a broken fridge, and wakes only to knock my water glass "
    "off the desk with one deliberate paw."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
