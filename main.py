#!/usr/bin/env python3
"""make.fun entry: 47 Tabs, One Typo.

Writes the one-line entry to /output/entry.txt (absolute path, stdlib only).
Gate rule: the output must be exactly one line of 1-200 characters, with no
trailing newline — so the entry is written verbatim, without appending "\n".
"""

import os

ENTRY = "Typo fixed in tab 1. Tabs 2-47 are my peer review committee, and they have not reached consensus."


def main():
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate wants exactly one line, so write ENTRY as-is.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
