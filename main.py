#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one-line entry writer (stdlib only).

Writes the single selling line to /output/entry.txt via a temp file,
os.replace, and chmod 644.
"""

import os
import stat

ENTRY = (
    "The sunburn that killed your great-uncle took three seconds \u2014 "
    "this bottle buys you a whole afternoon in it: the beach, the "
    "barbecue, and the long way home in daylight."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 199):
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
