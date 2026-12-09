#!/usr/bin/env python3
"""Emit the Friday 5 PM hotfix commit line to /output/entry.txt."""

import os

# The line itself: what broke, that it is fixed, and the hour it happened.
COMMIT_LINE = (
    "hotfix: revert the 5 PM deploy that broke checkout"
)
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(f"{COMMIT_LINE}\n")


if __name__ == "__main__":
    write_entry()
