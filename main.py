#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed, hand-written string: no randomness, no network,
no clock reads, so every run produces byte-identical output.
"""

import os
import sys

LINE = (
    "I tried to explain superposition to my therapist. "
    "She said I was both fine and not fine \u2014 "
    "then charged me for two sessions."
)

# The gate requires 1 to 280 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 280


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError(
            f"entry line is {len(LINE)} characters; gate requires 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
