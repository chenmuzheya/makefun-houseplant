#!/usr/bin/env python3
"""Write the competition entry line to /output/entry.txt."""

import os

ENTRY_LINE = (
    "Day 3 without water: I've begun wilting theatrically toward the window "
    "so the neighbors can witness this neglect."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


MAX_LINE_LENGTH = 199


def main() -> None:
    if len(ENTRY_LINE) > MAX_LINE_LENGTH:
        raise SystemExit(
            f"Entry line is {len(ENTRY_LINE)} characters; limit is {MAX_LINE_LENGTH}."
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_LINE)
    os.chmod(OUTPUT_FILE, 0o644)
    print(f"Wrote entry to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
