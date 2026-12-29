"""Write the locked-keys entry sentence to /output/entry.txt."""

import os

# The entry: one sentence, at most 200 characters.
ENTRY = "The spare key and I held a vote: two to zero, we stay in the warm coat pocket, and you can knock — we'll pretend not to hear it."
OUTPUT_PATH = "/output/entry.txt"


def main():
    # Single line, no trailing newline.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
