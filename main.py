#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry (u-mfnakmal-best-one-line-of-python-04eb5875).

Writes a single line of Python to /output/entry.txt: a one-line sparkline
chart. Pipe whitespace-separated numbers into stdin and it prints one block
character per number, scaled to the data's own range — a terminal chart in a
single expression, no loop, no import, no library.

Deterministic: no input, no network, no randomness. The program's whole job
is to emit the line below, exactly, and refuse to emit anything invalid.

The line is assembled from named fragments so each piece of the one-liner
can be read on its own: the join opener, the block glyphs, the scaling
expression, the data loop, and the trailing comment. Joining the fragments
in order reproduces the entry line byte for byte.
"""

import os
import sys

MAX_CHARS = 500  # gate: entry.txt must be 1-500 characters of UTF-8 text

# --- Fragments of the entry line, in emission order -----------------------

FRAGMENT_OPEN = "print(''.join('"
BLOCK_GLYPHS = " ▁▂▃▄▅▆▇█"
FRAGMENT_SCALE = "'[min(8,int((v-min(d))/(max(d)-min(d) or 1)*8))] "
FRAGMENT_LOOP = "for d in [list(map(float,open(0).read().split()))] for v in d))  "
FRAGMENT_COMMENT = "# sparkline: pipe numbers in, get a chart out"

FRAGMENTS = (
    FRAGMENT_OPEN,
    BLOCK_GLYPHS,
    FRAGMENT_SCALE,
    FRAGMENT_LOOP,
    FRAGMENT_COMMENT,
)


def build_entry_line() -> str:
    """Assemble the entry line from its fragments."""
    return "".join(FRAGMENTS)


ENTRY_LINE = build_entry_line()
# 183 chars: short on purpose — an exact rate tie goes to the smaller text.


def validate_entry(text: str) -> str | None:
    """Return an error message if text is not a valid entry, else None."""
    if not (1 <= len(text) <= MAX_CHARS):
        return f"entry length {len(text)} is outside 1-500"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def emit_entry(text: str) -> None:
    """Write text to entry.txt under the configured output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    text = build_entry_line().strip()
    error = validate_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    emit_entry(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
