#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

A one-line excuse, spoken by a developer in the first second after
realising the production database is gone. The program writes that
single sentence to the entry file, deterministically, with no network,
no clock and no randomness.
"""

import os

LINE = "It asked 'Are you sure?' and I clicked yes the way you click yes on a cookie banner."


def resolve_output_dir():
    """Return the directory the entry file goes into.

    The grader sandbox provides /output; anywhere else we fall back to a
    local output/ directory next to this file so the program still runs
    unchanged for a local check.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        local = os.path.join(here, "output")
        os.makedirs(local, exist_ok=True)
        return local


def main():
    """Write the excuse to entry.txt, exactly as written, no newline."""
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
