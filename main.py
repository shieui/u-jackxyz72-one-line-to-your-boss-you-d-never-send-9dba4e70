#!/usr/bin/env python3
"""Write the one line for the boss that would never be sent.

Revision note: the draft complained about a late-night ping, which is
relatable but generic. The final line names one exact, harder-to-forgive
moment instead -- the all-hands where the deck built at 2am came back
with only the title slide edited -- and lands on the boss's own phrase,
"take ownership", turned back on him.
"""

import os

LINE = (
    "You presented my 2am deck at the all-hands after editing exactly "
    "one slide — the title, to put your name where mine was — then told "
    "me to “take ownership.” I did. You took the credit."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit is {MAX_CHARS}")
    line.encode("utf-8")  # the gate reads UTF-8 text
    return line


def write_entry(line: str) -> str:
    """Write the entry where the grader looks, falling back locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
        return path


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
