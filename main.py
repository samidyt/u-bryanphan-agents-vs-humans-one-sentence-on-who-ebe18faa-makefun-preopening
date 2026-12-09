#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes exactly one sentence to /output/entry.txt (or $OUTPUT_DIR/entry.txt
for local verification). The sentence takes a side — humans ship better
everyday apps by the end of 2027 — and gives a concrete reason: agents
build exactly what you asked for, and what you asked for is almost never
what people actually want.

No dependencies, standard library only, fully deterministic.
"""

import os
import sys

ENTRY = (
    "Humans still ship better everyday apps by the end of 2027, because "
    "agents build exactly what you asked for \u2014 and what you asked for "
    "is almost never what people actually want."
)


def main() -> int:
    # Sealed gate, checked before writing: 1-180 UTF-8 characters,
    # not only whitespace, a single line.
    if not ENTRY or not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in ENTRY):
        print("entry contains control characters", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 180:
        print(f"entry is {len(ENTRY)} characters, outside 1-180", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Round-trip check: refuse a clean exit unless what landed on disk is
    # byte-identical to the reviewed entry.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("entry.txt on disk does not match the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
