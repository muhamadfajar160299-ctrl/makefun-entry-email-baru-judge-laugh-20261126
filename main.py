#!/usr/bin/env python3
"""Write the one-line entry to the grader output directory."""

import os

# The output directory comes from MAKEFUN_OUTPUT_DIR (the grader sets it).

LINE = "My password manager forgot my password, so now we just stare at each other like two strangers at a reunion."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
