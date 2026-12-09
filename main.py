#!/usr/bin/env python3
"""Writes one out-of-office line to /output/entry.txt."""

import os

LINE = "Thanks for writing \u2014 I'm away until Monday, and my inbox is currently being ignored by a fern."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
