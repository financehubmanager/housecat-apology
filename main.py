#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun bounty entry (program/v1).

Writes one line of text, the apology a housecat gives after knocking a full
cup of coffee onto a keyboard, to /output/entry.txt.

The text is a fixed constant, written deterministically: no network, no clock,
no randomness, no environment input. The same bytes come out on every run.
"""

import os

TEXT = (
    "Sorry — the mug was blocking my view of the bird outside, so I moved it, "
    "and the coffee went all over your keyboard, which took it like the loyal "
    "servant it is."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
