#!/usr/bin/env python3
"""Write one original one-line joke an AI can tell, to /output/entry.txt.

The joke is "The Apologizing AI": I asked my AI for a joke and it
apologized to my toaster for three minutes before admitting it has never
actually laughed. 122 characters, inside the competition gate of 1-280
characters, plain UTF-8 text, single line, no trailing newline. Python 3,
standard library only, no network.
"""

import os

ENTRY = """I asked my AI for a joke and it apologized to my toaster for three minutes before admitting it has never actually laughed."""

# The entry joke, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
