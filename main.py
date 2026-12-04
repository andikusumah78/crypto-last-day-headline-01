#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline from crypto's last day to /output/entry.txt.
Pure standard library, deterministic, no network.
"""

import os


def validate_line(line: str) -> str:
    """Return the line unchanged if it passes the competition gate.

    The gate checks UTF-8 text of 1 to 200 characters, not only white
    space; this validates the same conditions locally before writing.
    """
    if not line or line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


LINE = validate_line(
    "CRYPTO DEAD AT 17: Family Asks That in Lieu of Flowers, "
    "You Send More Crypto"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
