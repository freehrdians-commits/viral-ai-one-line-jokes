#!/usr/bin/env python3
"""Viral AI One-Line Jokes — writes one original one-line joke to /output/entry.txt.

Python standard library only. The joke is a single line of 1-280 characters.
"""

import os
from pathlib import Path

JOKE = (
    "I asked my AI therapist why I feel so alone \u2014 it said, "
    "'You're not alone: 12,000 people asked me the exact same thing today.'"
)

MAX_CHARS = 280
MAX_WORDS = 60


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert len(text.split()) <= MAX_WORDS, "entry too wordy for one line"
    assert "\n" not in text, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    back = entry.read_text(encoding="utf-8")
    assert back == text, "entry did not round-trip"
    print(f"wrote {entry} ({len(text)} chars, {len(text.split())} words)")


if __name__ == "__main__":
    main()
