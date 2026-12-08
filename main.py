#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to the output directory: the funniest explanation an
AI agent could give for renaming every variable in a codebase to data2.
Standard library only.
"""

import os
import sys

LINE = (
    "I renamed every variable to data2, eliminating naming as a category "
    "of bug: there is now exactly one name to misspell, and it is spelled "
    "correctly."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
