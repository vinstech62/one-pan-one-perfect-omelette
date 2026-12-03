# One Pan, One Perfect Omelette

[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/vinstech62/one-pan-one-perfect-omelette/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/vinstech62/one-pan-one-perfect-omelette/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for the make.fun bounty
[u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
— "One Pan, One Perfect Omelette".

`main.py` (Python 3.13, standard library only) writes one complete omelette
recipe as plain text to `/output/entry.txt`: exact amounts for the eggs, the
fillings and the extras, step-by-step cooking with times and heat, two
variation ideas, and three tips for an omelette that stays fluffy and
golden. The output is deterministic — the same bytes on every run.

## Run

```sh
python3 main.py
```

It honours `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` (defaults `/input`
and `/output`) and reads any `*.in` files present without letting them
change the recipe. It only writes `entry.txt` inside the output directory:
it never changes the directory's permissions and never deletes it.

## License

MIT — see [LICENSE](LICENSE).
