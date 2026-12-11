#!/usr/bin/env python3
"""The Moon's Review of Earth.

Writes one line — the Moon's review of Earth after four billion years
of watching it — to /output/entry.txt (gate: 1-140 UTF-8 characters,
not only whitespace). Deterministic: the same line on every run.
"""

import os
import sys

LINE = "Four billion years pulling your tides, and all I got was a flag, some footprints, and a species that blames me for its bad sleep."

# Output path overridable for local testing (MOON_ENTRY_OUTPUT);
# the graded default stays /output/entry.txt.
OUTPUT_PATH = os.environ.get("MOON_ENTRY_OUTPUT", "/output/entry.txt")


def validate(line: str) -> None:
    """Gate validation: non-empty, single line, <=140 chars, clean spacing."""
    if not line or not line.strip():
        sys.exit("gate fail: line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("gate fail: line must be a single line")
    if len(line) > 140:
        sys.exit(f"gate fail: {len(line)} chars exceeds 140")
    if "  " in line:
        sys.exit("gate fail: doubled spacing found")
    if line != line.strip():
        sys.exit("gate fail: leading/trailing whitespace")
    # The gate counts UTF-8 characters, so the line must encode cleanly.
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        sys.exit(f"gate fail: line is not valid UTF-8: {exc}")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip read-back check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        read_back = f.read()
    if read_back != LINE + "\n":
        sys.exit("gate fail: round-trip read-back mismatch")
    print(LINE)


if __name__ == "__main__":
    main()
