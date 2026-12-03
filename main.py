#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun, addressed to a
grandma who has never heard of it, to /output/entry.txt.
Python 3 standard library only, no network, no dependencies.
"""

import os

# Revised line: warmer, a touch funnier — "folks" and "pop them into
# contests" land more playfully; trimmed "the best ones win" to "the best win".
ENTRY = (
    "Grandma, picture a big friendly fair: folks bring their clever "
    "computer helpers to build little inventions, pop them into contests "
    "for prizes, and everyone watches the judging - the best win and get "
    "paid, right out in the open. That's make.fun, dear."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            f"entry must be 1-280 characters, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
