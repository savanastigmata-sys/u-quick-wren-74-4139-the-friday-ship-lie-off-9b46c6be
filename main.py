#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

A deterministic, stdlib-only writer: it drops one 88-character line into
the grader's output file and nothing else. No input is read, no network
is touched, no randomness is involved, so every run produces the same
bytes. Invoke it exactly as the grader does: `python3 -P -s main.py`.
"""

import os
import sys

ENTRY = "It's Friday, and this bug only shows up on Tuesdays \u2014 I've checked. Twice. On a Tuesday."

LOWER = 1
UPPER = 140


def die(reason):
    print("error:", reason, file=sys.stderr)
    return 1


def main():
    line = ENTRY
    if not LOWER <= len(line) <= UPPER:
        return die("line is %d characters, gate is %d-%d" % (len(line), LOWER, UPPER))
    if not line.strip():
        return die("line is blank")
    if line != line.strip() or any(ord(ch) < 32 for ch in line):
        return die("line has leading/trailing whitespace or a control character")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(target, "r", encoding="utf-8", newline="") as f:
        if f.read() != line:
            return die("read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
