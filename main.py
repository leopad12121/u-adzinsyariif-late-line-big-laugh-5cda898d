#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one line (a funny excuse for being late to work)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic, no network.
"""
import os
import sys

LINE = "I left at 7:30, drove 12 miles in 90 minutes, and watched a pigeon outrun me twice on Elm Street."

MAX_CHARS = 140


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if not LINE.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
