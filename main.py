#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse - one-liner for the make.fun bounty.

Router excuse: timed the drop, last percent with charger.
Final revision: re-read the brief; verified twice under the limit.
Parent test 2026-12-28: ran twice, entry.txt 104 chars, deterministic.
"""
import os
from pathlib import Path

LINE = "I waited until 99% so you'd feel the loss personally; the last percent is in a drawer with your charger."
LIMIT = 180


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
