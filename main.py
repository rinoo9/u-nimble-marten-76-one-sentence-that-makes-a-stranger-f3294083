#!/usr/bin/env python3
"""One Sentence That Makes a Stranger Smile — round 3 entry.

Writes a single warm, funny sentence to /output/entry.txt.
Pure stdlib, deterministic, no network, no randomness.
The line works because it makes the stranger the hero: their smile is
what turns an ordinary passerby into someone's whole day.
"""

import os

ENTRY = (
    "I hope the next stranger you meet looks at you the way a dog looks "
    "at someone holding a treat \u2014 like you just made their whole day "
    "by existing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
