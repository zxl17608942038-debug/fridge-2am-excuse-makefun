#!/usr/bin/env python3
"""The 2 AM Fridge Excuse - one-liner for the make.fun bounty.

Smart fridge at 2 AM, snacks gone, under 15 words: the leftovers unionized and left.
"""
import os
from pathlib import Path

LINE = 'The snacks unionized at midnight and walked out; I just keep the light on.'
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
