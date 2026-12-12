#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life.

Writes one loading-screen tip, a single sentence of at most
25 words and 160 characters, to /output/entry.txt.
"""

# The tip, sharpened: the unfolded laundry is not a chore you
# skipped, it is a roommate moving in. One clean turn, second
# person, fake-helpful loading-screen voice, 20 words.
LINE = (
    "Tip: fold the laundry on your bed, or tonight you'll sleep "
    "beside it like a roommate who pays no rent."
)

import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars"
    assert len(text.split()) <= 25, f"line is {len(text.split())} words"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
