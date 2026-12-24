#!/usr/bin/env python3
"""Richer Cousin — make.fun entry.

Bounty: One Bowl, Five Minutes: Best High-Protein Snack
https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700

Writes the one-line recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

LINE = (
    "Greek yogurt + cottage cheese swirl, tuna, chili crisp, cucumber, "
    "soy egg halves, sesame: 42g protein, 5 minutes, tastes like a spicy "
    "poke bowl's richer cousin."
)

# Gate: entry.txt must be 1-180 characters, single line.
MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(
            f"error: line is {len(LINE)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)} chars to {output_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
