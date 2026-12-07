#!/usr/bin/env python3
"""Honest job rejection email, one line.

Translates "We decided to move forward with other candidates" into the
brutally honest sentence it was hiding.
"""

import os

LINE = "We already picked the internal candidate before we posted the job \u2014 your application just made the hiring process look fair."


def main():
    # The gate requires 1-240 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
