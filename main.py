#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (1-200 UTF-8 chars) describing one unmistakable cat to
/output/entry.txt, after self-checking the gate locally.
"""

import os

ENTRY = (
    "Every night at 4 a.m., my orange tabby Biscuit drops a stolen sock "
    "in the bathtub, yowls at it like a trophy, and waits for applause."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: UTF-8 text of 1 to 200 characters, not only whitespace,
    # exactly one line.
    assert text, "entry is empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text == text.strip(), "entry has leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and re-check what was actually written (minus the newline).
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "written file does not match entry"
    assert written.count("\n") == 1, "written file must hold exactly one line"
    print(f"wrote /output/entry.txt ({len(text)} chars, 1 line)")


if __name__ == "__main__":
    main()
