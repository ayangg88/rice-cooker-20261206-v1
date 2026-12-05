#!/usr/bin/env python3
"""One line from the rice cooker.

The bounty asks for a single line in the cooker's own voice, so this
script has exactly one job: put that line into /output/entry.txt.
No randomness, no network, no dependencies beyond the standard library.
"""

import os


# The cooker's accusation, kept as one literal string so the output is
# byte-for-byte identical on every run.
COOKER_LINE = (
    "I've watched you eat my rice standing up, in the dark, "
    "straight from the pot, and then tell people you had a salad."
)


def write_entry():
    """Create the output folder if needed and write the line."""
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as out:
        out.write(COOKER_LINE + "\n")


if __name__ == "__main__":
    write_entry()
