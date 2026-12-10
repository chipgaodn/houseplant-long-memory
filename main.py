#!/usr/bin/env python3
"""The Houseplant's Long Memory — one line, the note a neglected
houseplant leaves for the person who forgot to water it."""

import os

LINE = "No rush — I've been drinking the dust off my own leaves since Tuesday, and I've never felt more loved."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
