#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

One line, in the voice of the rice cooker: the appliance that has watched
the kitchen for years and finally gets to speak.
"""

import os
import sys

# The line: one sentence, in the rice cooker's voice.
LINE = (
    "Nine years I steamed your rice without one thank-you, and the single "
    "time I burn it, suddenly I am the villain of this kitchen."
)

MAX_CHARS = 140


def check_line(line: str) -> None:
    """Gate the line: exactly one sentence, non-empty, within the limit."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over the {MAX_CHARS} limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a period")
    if "\n" in text:
        raise ValueError("line must be a single line")
    if "  " in text:
        raise ValueError("line must not contain double spaces")
    if len(text.split()) < 5:
        raise ValueError("line is too short to be a real sentence")


def main() -> int:
    check_line(LINE)
    text = LINE.strip()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
