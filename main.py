#!/usr/bin/env python3
"""14 Coworkers Copied Me: one-line pajama excuse."""

import os
from pathlib import Path

ENTRY = (
    "Mrs. Chen made me stand at 8:12 in duck pajamas for the quarterly "
    "review; by Friday 14 coworkers copied me, and she now introduces me "
    "as Director of Remote Culture."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
