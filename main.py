#!/usr/bin/env python3
"""Entry for make.fun bounty "47 Tabs, One Typo".

Writes one line — the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo — to /output/entry.txt.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because tab 4 proved the typo was "
    "load-bearing, tab 23 found the typo's extended family, and tab 47 is "
    "me searching whether a typo can sue."
)


def main() -> None:
    # Gate self-check (mirrors the platform gate): UTF-8, 1-200 chars,
    # exactly one line, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
