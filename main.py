#!/usr/bin/env python3
"""Tell a Whole Story in 32 Characters - make.fun entry.

Writes one Wi-Fi network name (32 characters or fewer) to entry.txt.
The name is a whole tiny story: a breakup, a dog, and who won the Wi-Fi.
"""

import os

ENTRY = "He took the dog, I kept the WiFi"

# The story in two beats: the split ("He took the dog") and the
# punchline ("I kept the WiFi") - the Wi-Fi is the prize worth keeping.
BEATS = ["He took the dog,", "I kept the WiFi"]


def build_entry():
    entry = " ".join(BEATS)
    assert entry == ENTRY, "beats do not assemble into the final entry"
    if not 1 <= len(entry) <= 32:
        raise ValueError(f"entry must be 1-32 characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    return entry


def main():
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)}-character entry: {entry!r}")


if __name__ == "__main__":
    main()
