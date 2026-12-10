#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one original horror story for developers to /output/entry.txt.
Stdlib only, no network.
"""

import os

STORY = (
    "On Friday night I deployed to production, then typed rm -rf in what "
    "I thought was the staging folder and watched it erase ten years of "
    "customer data \u2014 the database nobody had ever backed up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
