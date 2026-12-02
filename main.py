"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt:
a single line of plain text, at most 25 words, funny and painfully accurate.
"""

import os
import sys

LABEL = "WARNING: Has said 'you too' to a waiter who said 'enjoy your meal'."

# The competition gate, checked by the program itself before it writes:
# /output/entry.txt must be UTF-8 text of 1 to 180 characters, not only
# whitespace, and the label itself must be one line of at most 25 words.
MAX_CHARS = 180
MAX_WORDS = 25


def check_label(label: str) -> None:
    text = label.strip()
    if not text:
        raise ValueError("label is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"label is {len(text)} chars, over the {MAX_CHARS} gate")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"label is over the {MAX_WORDS}-word limit")
    if "\n" in text or "\r" in text:
        raise ValueError("label must be a single line")


def main() -> int:
    check_label(LABEL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
