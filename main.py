#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror note to /output/entry.txt.
The line must be 1-140 UTF-8 characters.
"""

import os

NOTE = "You narrated your dreams, stole the blanket twice, and I'd still pick you first for my team. Coffee's on."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
