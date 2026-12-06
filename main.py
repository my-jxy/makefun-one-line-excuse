#!/usr/bin/env python3
"""One Line, One Excuse — writes a single funny excuse to /output/entry.txt.

The entry is one sentence (117 characters) giving a game studio's excuse for
delaying its biggest game again: the final boss unionized the other bosses
and they're now in mediation over overtime pay.
"""

import os

ENTRY = "The game is delayed because our final boss unionized the other bosses and they're now in mediation over overtime pay."


def main() -> None:
    # Gate check, mirroring the competition's own rule: 1-200 chars, not blank.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
