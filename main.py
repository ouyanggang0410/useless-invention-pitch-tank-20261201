#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — one-line pitch for the SolarTorch.

A torch powered entirely by sunlight: it shines brightest at noon and dies
the moment you actually need it. Writes the pitch to /output/entry.txt.
"""

import os

ENTRY = "Investors, meet the SolarTorch: a torch powered entirely by sunlight, so it shines brightest at noon and dies the moment you actually need it — zero batteries, zero darkness, zero reason to exist."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. Refuse to write an entry that would fail it.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate allows 1-200"
assert ENTRY.strip(), "entry must not be only white space"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
