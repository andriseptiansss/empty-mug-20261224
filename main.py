#!/usr/bin/env python3
"""What your empty mug texts you at 3 PM.

Writes the entry to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt): one short text message from an
empty desk mug begging for a refill, inside 160 characters.
"""
import os
from pathlib import Path

LINE = (
    "hey. it's 3pm. I've been empty since 11 and you're over there "
    "typing like I don't exist. refill me or the plant hears everything"
)


def main() -> None:
    if "\n" in LINE:
        raise SystemExit("a text message stays on one line")
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise SystemExit(f"entry is {len(LINE)} chars, gate is 1-160")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
