"""Write the one-line entry: the fridge at midnight, personalized.

The entry is a single 156-character line. It is kept as one constant so
the exact wording, punctuation, and length stay easy to audit, and it is
written with a single trailing newline to ``/output/entry.txt``.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY_LINE = (
    "Opening the fridge at midnight, I found the only thing with my name "
    "on it was a sticky note\u2014\"Stop eating my lasagna\"\u2014so dinner "
    "was technically personalized."
)


def main() -> None:
    """Create the output directory and write the entry line plus newline."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
