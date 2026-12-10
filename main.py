#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt.

Bounty: The Funniest One-Line Excuse for Being Late
(u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

Entry (107 characters, one sentence, first person): the morning's
hold-up is a mediation between two office plants, and the fern
is the aggressor. Deterministic: same output on every run,
standard library only, no network, no clock, no randomness.
"""

import os

ENTRY = "I'm 12 minutes late because I mediated a dispute between two office plants, and the fern was the aggressor."


def write_entry(out_dir):
    """Write ENTRY as the single line of entry.txt; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
