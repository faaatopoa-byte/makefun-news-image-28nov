#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261128 entry.

Delivers the committed front page to /output/entry.png. The bytes come
straight from the image file in this repository, so every run writes the
same bytes: no rendering, no network, no randomness, no font dependency.
"""
from pathlib import Path
import shutil
import sys


def main() -> Path:
    repo = Path(__file__).resolve().parent
    source = repo / "entry.png"
    target_dir = Path("/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    size = target.stat().st_size
    sys.stdout.write("wrote %s (%d bytes)\n" % (target, size))
    return target


if __name__ == "__main__":
    main()
