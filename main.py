#!/usr/bin/env python3
"""Write the out-of-office reply entry to /output/entry.txt.

The entry is a single sentence, written as UTF-8 with no trailing
newline, so the file holds exactly the reply and nothing else.
"""

import os

ENTRY = "I'm out for New Year's Day, and this automatic reply is the only thing I've successfully scheduled for the entire year."


def write_entry(path="/output/entry.txt"):
    """Write ENTRY to path, creating its directory when needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The collector reads outputs as another user, so keep it readable.
    os.chmod(path, 0o644)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
