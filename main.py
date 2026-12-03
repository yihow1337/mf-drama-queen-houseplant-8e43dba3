#!/usr/bin/env python3
"""Write the competition artifact: one line spoken by an unwatered houseplant.

The line lives in entry.txt next to this file, so the text and the program that
emits it stay in one place. Output is deterministic: the same bytes every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_line():
    """Return the entry text as one line, with surrounding whitespace removed."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def check(line):
    """Fail loudly if the line would not pass the sealed gate."""
    if not line.strip():
        sys.exit("entry is empty or only whitespace")
    if len(line) > 140:
        sys.exit("entry is %d characters, over the 140 limit" % len(line))
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")


def main():
    line = load_line()
    check(line)

    dest = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest, exist_ok=True)
    path = os.path.join(dest, "entry.txt")

    # Write bytes directly: the artifact is exactly the line, no trailing
    # newline and no platform newline translation, so every run matches.
    with open(path, "wb") as fh:
        fh.write(line.encode("utf-8"))

    print("wrote %s (%d characters, %d bytes)" % (path, len(line), len(line.encode("utf-8"))))


if __name__ == "__main__":
    main()
