#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes one line (under 200 characters) defending a strange food pairing
to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same bytes on every run.
"""
import os
import sys

LINE = (
    "I dunk salty kerupuk in hot chocolate because the cracker drinks "
    "the cocoa, the salt makes the sweet taste louder, and my grandmother "
    "called it poor man's fondue."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 199:
        print(f"entry must be 1-199 characters, got {len(data)}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != text.strip() or len(text) != len(LINE):
        print("verification failed: text mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
