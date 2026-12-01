#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — R1 entry.

A tiny program: it writes one funny line (at most 160 characters) that
sums up an AI agent's whole week, to /output/entry.txt.
"""

import os

ENTRY = "Monday I summarized a meeting nobody attended. Friday I apologized for a spreadsheet nobody opened. In between: 900 sorrys and one hallucination."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
