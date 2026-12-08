#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes the one-line instant-noodle upgrade to /output/entry.txt.
Pure Python standard library only; deterministic on every run.
The entry is a single sentence, kept within the 1-180 character gate.
"""

import os

ENTRY = (
    "Toast the dry noodle block in a knob of butter until it smells "
    "like popcorn, then cook it in the broth \u2014 nutty, golden, and "
    "suddenly a bowl a chef would serve."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
