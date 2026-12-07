#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one line -- the single most painful sentence you could hear in a
code review -- to /output/entry.txt. Python 3.13 standard library only,
deterministic, no network at runtime.
"""

import os

ENTRY = (
    "LGTM -- I didn't read a single line of this diff, "
    "but the tests are green and my name isn't on the blame list yet."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
