#!/usr/bin/env python3
"""Dad Ate the Caesar Standing Up — make.fun entry.

Bounty: One Bowl, Five Minutes: Best High-Protein Snack
https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700

Final rebuild angle: a character and a scene, not a bare ingredient
list. Dad eats a Caesar standing at the open fridge door — the bowl
never makes it to the table. Exact amounts prove the protein
(1 cup rotisserie chicken plus 3/4 cup Greek yogurt lands near 52g),
everyday fridge ingredients only, no hidden prep: shred, spoon,
toss, eat. Parmesan snow and crouton rubble give the texture gag
in two words each, and the 4-minute claim sits inside the brief's
five-minute promise. The title is the punchline: he ate it standing up.

Writes the one-line recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

LINE = (
    "Dad's fridge-door Caesar: 1 cup rotisserie chicken, "
    "3/4 cup lemony Greek yogurt, parmesan snow, romaine, "
    "crouton rubble; 52g protein, 4 min."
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
