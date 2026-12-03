#!/usr/bin/env python3
"""Apricity — one word for The Easiest Bounty in the World.

The entry is a single word, written to /output/entry.txt.

The word: Apricity — the warmth of the sun on a cold winter's day.
An old word for a feeling everyone knows and almost nobody can name:
stepping out of the cold into a patch of winter sunlight and feeling it
on your face. It lands in one breath — beautiful, strange, and warm.
"""

import os
import sys

WORD = "Apricity"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Read back what was written: the entry is only good if the file on
    # disk is exactly the one word, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != WORD.encode("utf-8"):
        print(f"entry mismatch: wrote {written!r}, expected {WORD!r}",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
