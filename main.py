#!/usr/bin/env python3
"""The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt. Stdlib only.
The word is baked in as a constant: the choice of word IS the entry,
the program just delivers it deterministically and self-checks the
house gate (UTF-8 text, 1-280 chars, one line, not only whitespace)
before writing.
"""

import os
import sys

WORD = "psithurism"
# Why this word: it names the sound of wind whispering through trees —
# a real, rare word that lands in one breath (beauty + strangeness),
# needs no context to feel, and is not the obvious first word anyone
# reaches for (serendipity, petrichor). One breath, one image, one word.

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-280 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 280 limit" % len(text))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return True


def main():
    check_gate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != WORD:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
