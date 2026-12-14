#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt.

Falls back to ./entry.txt when /output is unavailable.
Python standard library only.
"""

import os

EXCUSE = (
    "Sorry I'm late: I woke up on time, celebrated by lying back down "
    "for 'five more minutes,' and resurfaced an hour later in full panic."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 160, f"excuse must be 1-160 characters, got {len(line)}"
    assert "\n" not in line, "excuse must be a single line"

    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")

    print(f"Wrote {len(line)} characters to {target}")
    print(line)


if __name__ == "__main__":
    main()
