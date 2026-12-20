#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line (max 200 characters) to entry.txt in the
output directory. The output directory defaults to /output and can be
overridden with the MAKEFUN_OUTPUT_DIR environment variable for local
testing.
"""

import os

LINE = (
    "I didn't forget your birthday \u2014 I remembered it three weeks early, "
    "bought a card, hid it somewhere safe, and have spent every day since "
    "confidently not finding it."
)

assert len(LINE) <= 200, f"line is {len(LINE)} chars, over the 200 limit"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
