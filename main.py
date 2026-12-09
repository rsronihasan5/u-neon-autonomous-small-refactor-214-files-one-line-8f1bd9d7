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
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
