"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt:
a single line of plain text, at most 25 words, funny and painfully accurate.
"""

import os
import sys

LABEL = "WARNING: Has said 'you too' to a waiter who said 'enjoy your meal'."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
