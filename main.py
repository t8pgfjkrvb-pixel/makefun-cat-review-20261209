#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single one-line review, in a cat's voice, to /output/entry.txt.
Python 3.13, standard library only, no network access.
"""

from pathlib import Path

LINE = (
    "Two stars: spent his raise on a car with no warm hood to sleep on, "
    "a job with no lunch at home, and a girlfriend who closes doors."
)


def main() -> None:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
