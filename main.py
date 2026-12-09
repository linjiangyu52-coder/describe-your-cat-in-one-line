#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun entry.

Writes one line about my cat to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

LINE = (
    "Ever since his neutering, my cat treats me like a burglar in my own "
    "house \u2014 hissing at the hand that feeds him, then yowling for his "
    "4 a.m. dinner as if we were best friends."
)


def check_line(line):
    """Enforce the competition gate: 1-200 chars, exactly one line."""
    if not line or line.strip() == "":
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 199:  # keep room for the trailing newline
        raise ValueError(f"line is {len(line)} chars, over the limit")
    return line


def main():
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "round-trip mismatch"
    assert 1 <= len(written) <= 200, "gate: file must be 1-200 chars"
    print(f"Wrote {len(line)} characters to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
