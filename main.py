#!/usr/bin/env python3
"""One-Line Memecoin Pitch: UNSUBSCRIBE.

Writes a single invented memecoin pitch (one sentence) to /output/entry.txt.
Standard library only, no network, no input, deterministic.
"""

import os

ENTRY = "UNSUBSCRIBE \u2014 the memecoin you can never leave: every sell order just signs you up for the newsletter again."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
