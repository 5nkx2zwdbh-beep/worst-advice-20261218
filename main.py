#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Hard cap 140 characters, one line, advice plus what it cost.
Candidates from Gemini on 2026-12-18 included cutting your own
bangs; the hand-written final keeps that confession and prices
the damage in money and months of hats, which is the part every
reader has lived. Counted character by character locally.
Hand-written 2026-12-18.
The left-leaning fringe is the detail that proves it happened.
"""
import os
from pathlib import Path

CONFESSION = ('"Cut your own bangs, it is easy." Cost: $80, three months '
              "of hats indoors, and a fringe that leaned left.")


def enforce(line):
    assert len(line) <= 140, len(line)
    assert "\n" not in line
    assert "Cost:" in line
    return line


def main():
    text = enforce(CONFESSION)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
