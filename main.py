#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry (u-mfnakmal-best-one-line-of-python-04eb5875).

Writes a single line of Python to /output/entry.txt: a one-line sparkline
chart. Pipe whitespace-separated numbers into stdin and it prints one block
character per number, scaled to the data's own range — a terminal chart in a
single expression, no loop, no import, no library.

Deterministic: no input, no network, no randomness. The program's whole job
is to emit the line below, exactly, and refuse to emit anything invalid.
"""

import os
import sys

MAX_CHARS = 500  # gate: entry.txt must be 1-500 characters of UTF-8 text

ENTRY_LINE = (
    "print(''.join(' ▁▂▃▄▅▆▇█'[min(8,int((v-min(d))/(max(d)-min(d) or 1)*8))] "
    "for d in [list(map(float,open(0).read().split()))] for v in d))  "
    "# sparkline: pipe numbers in, get a chart out"
)
# 183 chars: short on purpose — an exact rate tie goes to the smaller text.


def main() -> int:
    text = ENTRY_LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} is outside 1-500", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
