#!/usr/bin/env python3
"""Write the locked crypto headline to /output/entry.txt.

Pure standard library. The headline is fixed by the bounty brief and is
assembled here from its three locked beats, so the text stays byte for
byte identical while the code stays readable and checkable.
"""

import os
import sys

SEGMENTS = (
    "Pak Darno sold his last Bitcoin at $61,204.",
    "By 23:47, 14,203 wallets went dark.",
    "He framed the headline and paid breakfast in cash.",
)

MAX_CHARS = 200


def build_headline():
    """Join the three locked beats into the single headline line."""
    return " ".join(SEGMENTS)


def validate(text):
    """The gate accepts UTF-8 text of 1 to 200 characters, not only space."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("headline must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("headline must not be only whitespace")
    return text


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    headline = validate(build_headline())
    path = write_entry(headline, out_dir)
    print("wrote %s (%d chars)" % (path, len(headline)), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
