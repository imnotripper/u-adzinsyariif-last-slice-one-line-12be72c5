#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes one line in the voice of the last slice of pizza nobody took
to /output/entry.txt.
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
"""

import os

ENTRY = "They closed the lid on me like a coffin, and I've spent the night rehearsing my eulogy to the fridge light and a smug pickle jar."


def main() -> None:
    # Self-check the competition gates before writing: 1-140 chars, not blank,
    # and a single line (no newline inside, ends with a period).
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit(
            f"entry violates the 1-140 char gate: {len(ENTRY)} chars"
        )
    if "\n" in ENTRY or not ENTRY.endswith("."):
        raise SystemExit("entry must be a single line ending with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
