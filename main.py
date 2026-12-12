#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = "Sorry, my barber took a call mid-fade, so for 9 minutes I was only employable from the left."


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
