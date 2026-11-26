#!/usr/bin/env python3
"""Make the Judge Laugh in One Line - entry program.

Writes one fixed funny line to entry.txt (and to /output/entry.txt when
the grader provides that directory). The output is fully deterministic:
the same bytes on every run - no randomness, no network, no input files.
"""

import os

LINE = "My password manager forgot my password, so now we just stare at each other like two strangers at a reunion."

# The competition gate counts characters in the file, so the file holds
# exactly the line with no trailing newline: bytes == len(LINE).
MAX_CHARS = 200

OUTPUT_NAME = "entry.txt"


def _targets():
    """Every path this run writes: the local copy and the grader's output."""
    here = os.path.dirname(os.path.abspath(__file__))
    paths = [os.path.join(here, OUTPUT_NAME)]
    grader_dir = "/output"
    if os.path.isdir(grader_dir):
        paths.append(os.path.join(grader_dir, OUTPUT_NAME))
    return paths


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-200 characters"
    data = line.encode("utf-8")
    for path in _targets():
        with open(path, "wb") as handle:
            handle.write(data)
    print("wrote %d characters to %s" % (len(line), ", ".join(_targets())))


if __name__ == "__main__":
    main()
