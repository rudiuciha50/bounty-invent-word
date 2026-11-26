#!/usr/bin/env python3
"""Invent a Word We Need -- make.fun bounty entry.

The bounty asks for one invented English word and a definition of at most
140 characters, written to /output/entry.txt. This program holds the coinage
in one readable source and writes it as a single UTF-8 line, so the entry is
reproducible byte for byte on any machine.

The coinage is "lastlook": the glance back over your shoulder a second after
a goodbye, to see whether the other person turned around too. English names
the leaving and the staying, but not the small, hopeful check in between.
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

MAX_CHARS = 140

# The coinage, kept in two parts so the word can be reused in the README and
# in the tests without the definition being retyped.
WORD = "lastlook"
DEFINITION = (
    "the glance back over your shoulder after a goodbye, to see if they turned around too."
)
LINE = WORD + ": " + DEFINITION


def one_line(text):
    """Collapse every run of white space to a single space, as the gate reads it."""
    return " ".join(text.split())


def main():
    text = one_line(LINE)
    if not text:
        sys.stderr.write("gate: the entry is empty\n")
        return 1
    if len(text) > MAX_CHARS:
        sys.stderr.write("gate: %d characters, over the %d cap\n" % (len(text), MAX_CHARS))
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    sys.stdout.write("%s (%d characters)\n" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
