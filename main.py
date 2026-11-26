#!/usr/bin/env python3
"""The Printer Apology — one line, at most 120 characters.

An apology note from an office printer to the people who keep jamming it,
feeding it cheap paper and swearing at it. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt) and prints it.
Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "I apologise for jamming. I was fed 79gsm paper, yanked mid-print, "
    "and sworn at by people who can't even load a tray."
)


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 120:
        raise ValueError(
            f"line is {len(line)} characters, over the 120 limit"
        )


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
