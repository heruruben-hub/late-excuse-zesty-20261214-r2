#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt.

Falls back to ./entry.txt when /output is unavailable.
Python standard library only.
"""

import os

EXCUSE = (
    "Sorry I'm late: I woke up on time, rewarded myself with "
    "'five more minutes,' and resurfaced an hour later in a panic "
    "I hadn't scheduled."
)


def _write(target: str, line: str) -> None:
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main() -> None:
    # Collapse any accidental whitespace runs so the entry stays one clean line.
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"excuse must be 1-160 characters, got {len(line)}")

    target = "/output/entry.txt"
    try:
        _write(target, line)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        _write(target, line)

    print(f"Wrote {len(line)} characters to {target}")
    print(line)


if __name__ == "__main__":
    main()
