#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — one line, <=25 words.

The battery is a deadpan witness, not a complainer: one specific
morning detail (41% dismissed as "basically full", charger left
plugged in at home) carries the whole verdict. No stacked
complaints, no explained joke — the owner convicts themselves.
"""

import os
from pathlib import Path

LINE = (
    "I'm at 3% because you called 41% 'basically full' at breakfast; "
    "the charger is still plugged in at home."
)

MAX_WORDS = 25
MAX_CHARS = 200  # sealed gate: entry.txt is 1-200 characters


def main() -> None:
    words = len(LINE.split())
    assert words <= MAX_WORDS, f"line is {words} words (max {MAX_WORDS})"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    assert "3%" in LINE, "battery must speak from its last 3%"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {words} words / {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
