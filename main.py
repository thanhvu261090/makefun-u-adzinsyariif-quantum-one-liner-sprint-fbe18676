#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line about quantum computing to entry.txt
(and prints it), per the program/v1 text bounty rules.
Standard library only.
"""

import os

# Gate: entry.txt must be UTF-8 text of 1 to 280 characters, one line.
LINE = (
    "I tried every answer at once, and the one that survived measurement "
    "was 'have you tried turning it off and on again' \u2014 in all "
    "universes, apparently."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
