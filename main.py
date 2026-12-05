#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the cooker's one line to /output/entry.txt for the make.fun judge.

The line is the machine finally saying the thing it has held in for years:
the midnight habit it has watched night after night from the counter, and
the small lie its owner tells about it the next day. The turn waits until
the last few words, so the joke ambushes the reader instead of announcing
itself.
"""

import os

LINE = (
    "I've watched you eat my rice standing up, in the dark, "
    "straight from the pot, and then tell people you had a salad."
)


def main():
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Read back what we wrote: a one-liner entry is void if the file
    # gains a stray newline or truncation, so fail loudly instead of
    # letting the judge read a corrupted entry.
    if open("/output/entry.txt", encoding="utf-8").read() != line:
        raise ValueError("written entry does not match the line")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
