#!/usr/bin/env python3
"""Write the v2 one-line late excuse to the output file.

Entry: a 12-minute delay caused by mediating a dispute between a
cactus and a fern, with the fern as the aggressor.
"""

import os

ENTRY = "I'm 12 minutes late because I mediated a dispute between a cactus and a fern, and the fern was the aggressor."


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
