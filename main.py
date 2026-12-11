#!/usr/bin/env python3
"""Print one honest restart-required popup line and save it as entry.txt."""

import sys
from pathlib import Path

LINE = (
    "Restart required to install updates -- yes, now. Say goodbye to 40 "
    "unsaved tabs, a half-typed 'per my last email,' and the checkout "
    "holding your size; we'll restore tab titles, none of the contents."
)


def output_path() -> Path:
    if len(sys.argv) > 1:
        given = Path(sys.argv[1])
        if given.suffix == ".txt":
            return given
        return given / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    target = output_path()
    if not target.parent.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
