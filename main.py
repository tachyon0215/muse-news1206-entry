#!/usr/bin/env python3
"""Entry point for news-image-20261206.

Copies the finished artwork entry.png, held in this repository,
to the output location the harness expects. No network, deterministic.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing beside main.py", file=sys.stderr)
        return 1
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Deterministic check: the copy must be byte-identical to the source.
    with open(src, "rb") as a, open(dst, "rb") as b:
        if a.read() != b.read():
            print("copy mismatch", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
