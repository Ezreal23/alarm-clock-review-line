#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review entry.

Deterministic, standard-library only. Writes the one-line review
to /output/entry.txt as UTF-8 text (1-140 characters) plus a newline.
"""

import os

LINE = (
    "★★★★★ Its bedside glow judges me at 3 a.m., its snooze button "
    "pardons me, then its 6:30 shriek reads the verdict to the neighbors."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
