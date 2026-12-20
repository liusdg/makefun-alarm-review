#!/usr/bin/env python3
"""Entry: Funniest One-Line Alarm Clock Review.

A tiny program that writes one original one-line review to the output file.
"""
import os

LINE = (
    "This alarm clock has one setting: personal betrayal. It waits until I "
    "am in the good dream, then screams spreadsheet."
)

OUTPUT_FILE = "entry.txt"


def is_single_line():
    """The entry must be exactly one line, with no embedded newlines."""
    return "\n" not in compose_line()


def compose_line():
    """Return the finished review as one clean line."""
    return LINE.strip()


def char_count():
    """Character length of the delivered line, for the 140-char cap."""
    return len(compose_line())


def main():
    assert 1 <= char_count() <= 140, "line must be 1..140 characters"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
