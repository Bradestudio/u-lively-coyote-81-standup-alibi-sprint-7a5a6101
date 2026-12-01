#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse generator.

Writes the entry text to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output). Stdlib only: no network, no clock,
no local imports, no Pillow, no fonts.
"""

import os

ENTRY = "I missed standup because my smart speaker misheard 'stand up' as a command and has been making me do squats since 8am."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def entry_path():
    return os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the one-line gate; return the text unchanged on success."""
    if not 1 <= len(text) <= 180:
        raise SystemExit("entry length out of gate: %d chars" % len(text))
    if text.strip() != text or "\n" in text:
        raise SystemExit("entry must be a single clean line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    return text


def main():
    text = validate(ENTRY)
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        # No trailing newline: the entry is exactly one clean line.
        f.write(text)


if __name__ == "__main__":
    main()
