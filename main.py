#!/usr/bin/env python3
"""Entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins".

Writes one deterministic line (107 chars, inside the 1-120 gate) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Standard library only; no network, no randomness.
"""
import os

LINE = (
    "Sorry — my toddler hid my silent phone in her toy oven "
    "and only served it back to me for breakfast at 9:14."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
