#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun bounty entry.

Writes exactly one funny one-line excuse for being late to work
to <output_dir>/entry.txt (MAKEFUN_OUTPUT_DIR, else /output).
Deterministic: the same line every run, byte-identical output.
Standard library only.
"""

import os

LINE = "Sorry I'm late \u2014 the GPS routed me straight into a parade I never signed up for."


def main():
    # One line, no trailing spaces, single trailing newline.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
