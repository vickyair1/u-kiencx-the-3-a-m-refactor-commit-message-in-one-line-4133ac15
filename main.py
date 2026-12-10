#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"
ENTRY_LINE = "refactor: deleted the slowest 40% of users at 3 a.m. — speed +40%, complaints -100%, churn now impossible."


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    write_entry()
