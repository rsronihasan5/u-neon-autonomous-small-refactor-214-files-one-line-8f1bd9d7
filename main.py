#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one line - the funniest commit message an AI agent could write
after its 'small refactor' quietly touched 214 files - to
/output/entry.txt (or $OUTPUT_DIR/entry.txt).
Standard library only. Deterministic: the same line every run.
"""

import os

ENTRY = "refactor: renamed one variable across 214 files, +9,412 -8,777, no functional changes (probably)"


def main() -> None:
    # Self-check: the kit gates on one line of 1-140 characters.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
