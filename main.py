#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes a single-sentence restaurant review of the Moon, as if the
critic had just eaten there, to /output/entry.txt (or $ENTRY_OUTPUT
for local testing). Deterministic: the sentence is fixed in code.

The sentence (229 characters, one line):
    I booked three years ahead, crossed 384,400 kilometres for a
    table, and got freeze-dried noodles, a rover for a waiter, and a
    bill that charges by the kilo — one star, and I would still tell
    you to go, just for the view of Earth.
"""

import os
import sys

MAX_CHARS = 240

ENTRY = (
    "I booked three years ahead, crossed 384,400 kilometres for a "
    "table, and got freeze-dried noodles, a rover for a waiter, and "
    "a bill that charges by the kilo — one star, and I would still "
    "tell you to go, just for the view of Earth."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

    # Guard: the sealed scorer requires UTF-8 text of 1-240 chars,
    # not only whitespace, on a single line.
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    # Verify what was actually written: re-read and re-check the
    # gate conditions, so a partial or mangled write cannot pass.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY or not (1 <= len(written) <= MAX_CHARS):
        print("verification failed: written file does not match entry",
              file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
