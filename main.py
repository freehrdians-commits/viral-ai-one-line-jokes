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


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(JOKE, encoding="utf-8")
    text = entry.read_text(encoding="utf-8")
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only white space"
    print(f"wrote {entry} ({len(text)} chars)")


if __name__ == "__main__":
    main()
