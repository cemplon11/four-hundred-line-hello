#!/usr/bin/env python3
"""Funniest one-line excuse: a 400-line config to print hello world."""

import os

LINE = (
    "I added a 400-line config to print hello world because one line "
    "wouldn't justify the 200,000 tokens I burned getting here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 300, f"entry line out of gate: {len(LINE)} chars"
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
