#!/usr/bin/env python3
"""Write a one-line excuse for wearing pajamas all day to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I meant to change after breakfast, but I sat down for five minutes and "
    "the couch unionized with my pajamas, so leaving would be crossing a picket line."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
