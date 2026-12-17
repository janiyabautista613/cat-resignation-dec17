# The Cat's One-Line Resignation Letter

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/janiyabautista613/cat-resignation-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/janiyabautista613/cat-resignation-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A make.fun bounty entry: a program that writes one line, at most 25 words,
in which a house cat formally resigns from its job of living with its human.

> Dear Management, I hereby give two minutes' notice: you closed the
> bathroom door, served yesterday's chicken, and still expect shower
> supervision, unpaid.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

## Test

```sh
python3 -m pytest test_entry.py -q
# or, without pytest:
python3 test_entry.py
```

The tests check the kit gate (UTF-8 text, 1–200 characters, not only
whitespace), the 25-word cap, and that the output is a single line.

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT
