#!/usr/bin/env python3
"""Loaf Achieved: write the entry image to /output/entry.png.

The picture ships in this repository as loaf.jpg (1024x1024 JPEG,
under the 1 MiB gate); this program copies it to the output path
the gate reads, honouring MAKEFUN_OUTPUT_DIR for local runs.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "loaf.jpg")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
