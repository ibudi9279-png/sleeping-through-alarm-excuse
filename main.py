#!/usr/bin/env python3
"""Write one excuse for sleeping through an alarm.

Candidate selection: I drafted about ten lines and discarded the stock
first thoughts (dream-snooze, cat-on-phone, dead phone). The winner keeps
the familiar oversleeping premise but adds self-inflicted shame (waking up
only to switch the alarm off), a witness who has already acted on the
consequence (the kid ate the toast), and a two-word closer that lands the
loss. It reads like something blurted half asleep, with a specific time.
Revision after first test: "turned off" became "killed ... with athlete
reflexes" so the one competent act makes losing to the pillow funnier.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I woke up, killed the 6:30 alarm with athlete reflexes, then lost "
    "to my pillow. My kid already ate my toast. Both slices."
)
MAX_CHARS = 140


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
