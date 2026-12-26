#!/usr/bin/env python3
"""The 2 AM Fridge Excuse - one-liner for the make.fun bounty.

A 2 AM fridge confession in thirteen words: the food resigned, the light stayed on duty.
"""
import os
from pathlib import Path

LINE = 'Sir, the leftovers quit and the cheese unionized; I only guard the light.'
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
