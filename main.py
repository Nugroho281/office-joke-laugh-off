#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one one-line office joke to /output/entry.txt.
Pure standard library only. Output is exactly 89 bytes, one line.
"""

import os

JOKE = "Our team offsite is one floor down, because the budget only stretches as far as the lift."

MAX_CHARS = 200


def validate(text):
    """Gate: 1-200 chars, single line, no trailing newline."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("joke must be 1-200 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    return encoded


def main():
    payload = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
