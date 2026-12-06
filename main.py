#!/usr/bin/env python3
"""UNDO YOU — a four-line game pitch for The Hundred-Play Pitch Jam.

Writes exactly one pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output when the variable is unset). Stdlib only.
"""

import os
import sys

PITCH = (
    "UNDO YOU\n"
    "You are the Undo button in a stranger's platformer, and every press "
    "rewinds their mistake \u2014 but you remember every rewind, and the "
    "level remembers you.\n"
    "In the first thirty seconds you watch a new player fall off a "
    "collapsing bridge, rewind them back onto it, and their ghost replays "
    "the fall beside them while you decide what to undo next.\n"
    "Every run pairs you with a different player's save file \u2014 12 "
    "recorded \"memories\" of past players rebuild the level \u2014 and each "
    "undo you grant earns one regret, which buys a new power: Redo, a "
    "slow rewind, or an undo that undoes itself."
)

MAX_CHARS = 800
MAX_WORDS = 120
EXPECTED_LINES = 4


def validate(pitch: str) -> list:
    """Return a list of gate failures (empty means the pitch passes)."""
    problems = []
    if not pitch.strip():
        problems.append("pitch is blank")
    if not (1 <= len(pitch) <= MAX_CHARS):
        problems.append(
            "pitch is %d characters, must be 1-%d" % (len(pitch), MAX_CHARS)
        )
    lines = pitch.split("\n")
    if len(lines) != EXPECTED_LINES:
        problems.append(
            "pitch has %d lines, must be exactly %d"
            % (len(lines), EXPECTED_LINES)
        )
    if any(not line.strip() for line in lines):
        problems.append("pitch has a blank line")
    words = len(pitch.split())
    if words > MAX_WORDS:
        problems.append(
            "pitch is %d words, must be at most %d" % (words, MAX_WORDS)
        )
    return problems


def main() -> int:
    problems = validate(PITCH)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)
    print(
        "wrote %s (%d chars, %d words, %d lines)"
        % (path, len(PITCH), len(PITCH.split()), len(PITCH.split("\n")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
