#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun one-liner entry.

Writes a single excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python 3.13 standard library, no network, and the same
bytes on every run: the line below is the whole entry.
"""

import os
import sys

EXCUSE = "I left at 7:30, drove 12 miles in 90 minutes, and watched a pigeon outrun me twice on Elm Street."

# The gate allows 1 to 140 characters of UTF-8, not only whitespace.
CHAR_LIMIT = 140


def _refuse_unless_gate_ok(line):
    """Raise unless the line would pass the competition's gate."""
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise SystemExit(f"excuse is {len(line)} characters, gate allows 1-{CHAR_LIMIT}")
    if not line.strip():
        raise SystemExit("excuse is only whitespace")
    if any(ch in line for ch in ("\n", "\r")):
        raise SystemExit("excuse must stay on one line")


def _write_entry(line):
    """Write the excuse to entry.txt inside the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    _refuse_unless_gate_ok(EXCUSE)
    _write_entry(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
