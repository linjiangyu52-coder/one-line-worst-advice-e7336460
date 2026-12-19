"""One line: the worst advice I ever actually followed.

Writes the single confession line to /output/entry.txt, after checking
it really is one line of at most 140 characters, as the bounty asks.
"""

import os
import sys

LINE = (
    "'Read the room,' my mentor said; at the funeral I praised "
    "the widow's playlist, and now I'm booked to DJ every family "
    "wake — mine included."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Fail loudly rather than submit an entry the gate would reject."""
    if not line.strip():
        raise ValueError("the line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the line is {len(line)} characters, over {MAX_CHARS}")


def write_entry(path: str = OUTPUT_PATH) -> str:
    validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return LINE


def main() -> int:
    line = write_entry()
    print(line)
    print(f"({len(line)} of {MAX_CHARS} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
