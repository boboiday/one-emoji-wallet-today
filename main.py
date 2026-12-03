#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the dotted-line face,
the wallet after Bitcoin fell ~13% on 3 Dec 2026 to its lowest since
August 2024 -- an empty outline where the money used to be.
"""

import os
import sys

EMOJI = "\U0001fae5"


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EMOJI + "\n"
    if len(text.strip()) != 1:
        raise SystemExit("entry must be one single emoji")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
