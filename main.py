#!/usr/bin/env python3
"""The Friday Ship Lie-Off — entry program.

Writes one line (<=140 chars) to /output/entry.txt: the most convincing lie
a developer tells themselves right before shipping on a Friday.

Stdlib only, no network, fully deterministic: two runs write byte-identical
output. Run exactly as the grader does: `python3 -P -s main.py`.
"""

import os
import sys

# The entry line (88 chars). Chosen against the published judge brief:
# 1. on-topic Friday-ship lie; 2. real laugh (absurd day-of-week logic,
#    escalation "Twice.", callback punch "On a Tuesday."); 3. exact words
#    a tired shipper would use; 4. fresh angle (calendar superstition, not
#    off-by-one / works-on-my-machine); 5. tight, punch at the end.
LINE = "It's Friday, and this bug only shows up on Tuesdays \u2014 I've checked. Twice. On a Tuesday."


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= 140):
        print(f"entry line is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry line is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the file's characters as-is.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and verify: what the grader's gate sees must be exactly LINE.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
