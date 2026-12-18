"""Write the one-line entry: the fridge at midnight, personalized."""

import os

LINE = (
    "Opening the fridge at midnight, I found the only thing with my name "
    "on it was a sticky note\u2014\"Stop eating my lasagna\"\u2014so dinner "
    "was technically personalized."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
