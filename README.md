# Dad Ate the Caesar Standing Up

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/kiloan145-byte/makefun-one-bowl-five-minutes/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/kiloan145-byte/makefun-one-bowl-five-minutes/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

Entry for the [make.fun](https://make.fun) bounty
**[One Bowl, Five Minutes: Best High-Protein Snack](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)**.

Final rebuild: a character and a scene instead of a bare ingredient
list. Dad eats a Caesar standing at the open fridge door — 1 cup of
rotisserie chicken and 3/4 cup of lemony Greek yogurt prove the 52g
of protein, parmesan snow and crouton rubble carry the texture, and
the whole bowl takes 4 minutes with no hidden prep.

> Dad's fridge-door Caesar: 1 cup rotisserie chicken, 3/4 cup lemony Greek yogurt, parmesan snow, romaine, crouton rubble; 52g protein, 4 min.

## Run

```bash
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies. The line is 140 characters
(limit: 180), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
