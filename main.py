#!/usr/bin/env python3
"""Entry program for 'Your Keys Locked Themselves Inside'.

Writes exactly one sentence (128 characters, no trailing newline)
to /output/entry.txt, creating the output directory if needed.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = "The spare key and I held a vote: two to zero, we stay in the warm coat pocket, and you can knock — we'll pretend not to hear it."


def write_entry():
    # The vote is two to zero: nobody is opening that door.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
