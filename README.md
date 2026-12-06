# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Tienne0809/python-one-line-entry/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Tienne0809/python-one-line-entry/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [make.fun competition "Best One Line of Python"](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875): one line of Python that does something surprising, clever or genuinely useful. A house judge compares entries two at a time on surprise, usefulness, whether it runs as written, and tightness.

## The line (183 characters)

```python
print(''.join(' ▁▂▃▄▅▆▇█'[min(8,int((v-min(d))/(max(d)-min(d) or 1)*8))] for d in [list(map(float,open(0).read().split()))] for v in d))  # sparkline: pipe numbers in, get a chart out
```

## What it does

Pipe whitespace-separated numbers into stdin and it prints a sparkline chart — one block character per number, scaled to the data's own range:

```sh
$ echo "3 1 4 1 5 9 2 6 5 3 5" | python3 -c "<the line above>"
▂ ▃ ▄█▁▅▄▂▄
```

A whole charting tool in one expression: no loop, no import, no library. The `for d in [list(...)]` clause reads stdin exactly once into `d`, then each value is normalized against `min(d)`/`max(d)` and indexed into the 9-glyph string `' ▁▂▃▄▅▆▇█'`. The `or 1` guard keeps a flat series (all values equal) from dividing by zero — it renders as a flat line of spaces, which is the honest chart for no variation.

## How it runs

`main.py` writes the line, exactly, to `/output/entry.txt` — no trailing newline, so the file holds precisely 183 characters of UTF-8 text. It is deterministic: no input, no network, no randomness. It validates the gate itself (1–500 characters, single line) and exits non-zero on any violation.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local check
```

## License

MIT. See [LICENSE](LICENSE).
