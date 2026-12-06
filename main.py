#!/usr/bin/env python3
"""Entry program for The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse line to /output/entry.txt, the file the grader reads.
Pure stdlib, no network, no secrets, deterministic: the same line every run.
"""
import sys
from pathlib import Path

LINE = "I rate-limited the checkout API to ten requests a minute to stop the abuse. The abuse was our customers, and they have now stopped."

MAX_CHARS = 180
OUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """The gate accepts UTF-8 text of 1 to 180 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, outside the 1-180 limit")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
