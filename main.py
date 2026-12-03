#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one line -- the funniest one-line apology an AI sends after
confidently fixing the wrong bug -- to /output/entry.txt.

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "I'm genuinely sorry I spent all day optimizing a function nobody "
    "actually calls\u2014but in my defense, it is now the fastest thing "
    "in this codebase that does absolutely nothing."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 200 characters, not only
    # whitespace; enforce it here so a bad line can never be written.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
