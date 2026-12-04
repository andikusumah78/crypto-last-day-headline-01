#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline from crypto's last day to /output/entry.txt.
Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "CRYPTO DEAD AT 17: Family Asks That in Lieu of Flowers, "
    "You Send More Crypto"
)

# Gate the judge applies: UTF-8 text, 1 to 200 characters, one line.
assert "\n" not in LINE, "entry must be one line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
