#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun text Mini.

Writes one funny one-line apology (1-200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os

APOLOGY = (
    "Sorry \u2014 I fixed the bug in eleven minutes flat, "
    "then discovered it was the load-bearing bug "
    "holding the whole database together."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = APOLOGY
    if not (1 <= len(text) <= 200):
        raise ValueError("apology must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("apology must not be only whitespace")
    if "\n" in text:
        raise ValueError("apology must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
