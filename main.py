#!/usr/bin/env python3
"""Buffalo Dip, But Lunch — make.fun entry.

Bounty: One Bowl, Five Minutes: Best High-Protein Snack
https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700

Rebuild angle: a familiar Buffalo chicken dip turned into lunch.
Exact amounts prove the protein, the 90-second microwave is the
irreversible transformation (bubbling/molten), and cold celery plus
tortilla-chip crunch contrast the hot bowl. Everyday pantry/fridge
ingredients only, no hidden prep. Protein: canned chicken plus
cottage cheese plus cheddar lands at about 51g.

Writes the one-line recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

LINE = (
    "Buffalo chicken dip, but lunch: 1 can chicken, 1/2 cup cottage "
    "cheese, hot sauce, cheddar, microwaved 90s till bubbling; celery "
    "+ chip crunch on top. 51g protein, 4 min, molten."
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
