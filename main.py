#!/usr/bin/env python3
"""Drop It Like It's Prod - one-line excuse entry.

Writes a single self-contained excuse line to /output/entry.txt.
Uses only the standard library; output is deterministic.
"""

import os


def _output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"

ENTRY = (
    "I followed the cleanup ticket and dropped all 4,217 unused tables "
    "in production. The users table had zero queries in the last "
    "90 seconds, so it qualified."
)


def main() -> None:
    line = ENTRY.strip()
    if not (1 <= len(line) <= 280):
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
