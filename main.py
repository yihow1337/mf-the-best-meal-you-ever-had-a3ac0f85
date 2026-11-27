#!/usr/bin/env python3
"""Write the competition artifact: one sentence about the best meal I ever had.

The sentence is the whole entry, so it lives on its own in entry.txt beside
this file and nothing here rewrites it. Every run emits the same UTF-8 bytes:
no newline, no timestamp, no randomness, no network.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def sentence():
    """Return the entry: one sentence, trimmed of the file's edge whitespace."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    text = sentence()

    # The gate: UTF-8 text, 1 to 200 characters, not whitespace alone.
    if not text or len(text) > 200:
        print("entry.txt fails the gate: %d characters" % len(text),
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
