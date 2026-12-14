"""Entry for make.fun's "One Line: The Funniest Excuse for Being Late".

One line, one joke in two seconds: specific, absurd, deadpan.
Panel winner K6, combined 57/60 (Gemini 4 Hydrogen + Gemini
3.6 Flash, both first pick).

Rubric notes: the excuse escalates in one breath — a stranger,
the exact haircut, six blocks of commitment, and a time-travel
motive delivered like a weather report. No explanation follows,
because deadpan is the joke. Revision kept the winner text
unchanged; single line, no trailing explanation added.
"""

import os

ENTRY = """Sorry I'm late, I followed a man with my exact haircut for six blocks to make sure he wasn't me from the future."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
