"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Deterministic: the same sentence every run, no randomness, no network.
"""

import os

SENTENCE = (
    "I hope the rest of your day feels like finding money in a coat "
    "you forgot you owned \u2014 small, surprising, and entirely yours."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
