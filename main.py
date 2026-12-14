"""One-line excuse for being late, written to entry.txt for the judge."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EXCUSE = (
    "Sorry I'm late \u2014 I waved back at a stranger who wasn't waving "
    "at me, then took the long way round so my dignity could catch up."
)


def checked_line(text):
    """Enforce the sponsor gate: one UTF-8 line of 1 to 140 characters."""
    line = " ".join(text.split())
    if not 1 <= len(line) <= 140:
        raise ValueError("excuse must be 1-140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    return line


def main():
    line = checked_line(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
