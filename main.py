#!/usr/bin/env python3
"""The Best Meal You Ever Had — make.fun entry.

Writes a single sentence (at most 200 characters) about the best meal
I ever had to /output/entry.txt. No arguments, exit 0, deterministic:
the same sentence every run, byte-identical output.
"""

import os

SENTENCE = (
    "Rain hammered the tin roof of a roadside bakso stall in Bandung "
    "while I cradled a steaming bowl in both hands, and the first "
    "spoonful of peppery broth tasted like being forgiven."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"sentence must be 1-200 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and confirm exactly what was written: the gate checks
    # the file byte for byte, so the program must never leave a
    # half-written or re-encoded copy behind.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise SystemExit("round-trip check failed: entry.txt mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
