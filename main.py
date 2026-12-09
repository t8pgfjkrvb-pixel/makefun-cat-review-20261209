#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single one-line review, in a cat's voice, to ``entry.txt``.

Output directory resolution, in order:
1. ``$MAKEFUN_OUTPUT_DIR`` when set (the grader / local test harness),
2. ``/output`` when writable (the sandboxed run),
3. ``./output`` as a last-resort fallback for a plain local run.

Python 3.13, standard library only, no network access.
"""

from __future__ import annotations

import os
from pathlib import Path

# The bounty asks for exactly one line. Keep the entry comfortably inside
# a single display line so it never wraps into a second visual line.
MAX_LINE_CHARS = 200

# Candidate reviews considered for this entry, with scoring notes from the
# drafting pass. The cat judges every human decision by what it does to
# the cat: warmth, food, and access.
#
# 1. "Two stars: bought a car I cannot sleep on, took a job that keeps
#    him away at lunch, and found a girlfriend who shuts every door."
#    Clear, but "cannot sleep on" reads flat and the three beats do not
#    escalate.
# 2. "Two stars: spent his raise on a car with no warm hood to sleep on,
#    a job with no lunch at home, and a girlfriend who closes doors."
#    Strongest: the raise frames all three choices as spending, and each
#    clause lands on a concrete cat grievance (cold hood, missed lunch,
#    closed doors). The parallel "no ... no ..." rhythm carries it.
# 3. "One star: the new car is cold, the new job is far, the new
#    girlfriend hates me." Punchy, but it tells the verdict instead of
#    letting the evidence convict him, and "hates me" overstates it.
#
# Candidate 2 wins: concrete, escalating, and unmistakably feline.
CANDIDATES: tuple[str, ...] = (
    "Two stars: bought a car I cannot sleep on, took a job that keeps "
    "him away at lunch, and found a girlfriend who shuts every door.",
    "Two stars: spent his raise on a car with no warm hood to sleep on, "
    "a job with no lunch at home, and a girlfriend who closes doors.",
    "One star: the new car is cold, the new job is far, the new "
    "girlfriend hates me.",
)

# Index of the winning candidate, per the scoring notes above.
WINNER_INDEX = 1


def select_line() -> str:
    """Return the winning review line."""
    return CANDIDATES[WINNER_INDEX]


def validate_line(line: str) -> str:
    """Check the entry obeys the one-line contract; return it unchanged.

    Raises ValueError if the line is empty, spans multiple lines, carries
    stray leading/trailing whitespace, lacks the star-rating verdict the
    review format opens with, or exceeds the length budget — so a bad
    edit fails loudly at build time instead of silently shipping a
    broken entry.
    """
    if not line.strip():
        raise ValueError("review line must not be empty")
    if line != line.strip():
        raise ValueError("review must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if not line.startswith(("One star:", "Two stars:", "Three stars:",
                             "Four stars:", "Five stars:")):
        raise ValueError("review must open with a star-rating verdict")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"review is {len(line)} chars; limit is {MAX_LINE_CHARS}"
        )
    return line


def output_candidates() -> list[Path]:
    """Return the entry.txt paths to try, most preferred first."""
    paths: list[Path] = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("./output/entry.txt"))
    return paths


def write_entry(line: str) -> Path:
    """Write the review to the first writable output path; return it."""
    last_error: OSError | None = None
    for path in output_candidates():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            return path
        except OSError as exc:  # try the next candidate location
            last_error = exc
    raise OSError("could not write entry.txt anywhere") from last_error


def main() -> None:
    line = validate_line(select_line())
    write_entry(line)


if __name__ == "__main__":
    main()
