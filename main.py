#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — make.fun bounty entry.

Writes one AI-generated cat picture to /output/entry.png.

The picture (cat.png, shipped in this repository) is a tiny cream-and-ginger
kitten wedged into a cardboard box that is clearly too small for it, caught
mid-yawn with one little paw raised to its face, a small ball of red yarn
beside the box, in warm golden-hour light. It was AI-generated for this
entry and then resized to fit the gate (1024x683 PNG, under 1 MiB).

Run:  python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def png_dimensions(path):
    """Return (width, height) of a PNG file, parsed from its IHDR chunk."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing shipped image: {SOURCE}", file=sys.stderr)
        return 1

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"shipped image too large: {size} > {MAX_BYTES} bytes",
              file=sys.stderr)
        return 1

    width, height = png_dimensions(SOURCE)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"shipped image too big: {width}x{height} > {MAX_DIM}x{MAX_DIM}",
              file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    out_size = os.path.getsize(OUTPUT)
    if out_size != size:
        print("copy size mismatch", file=sys.stderr)
        return 1
    with open(OUTPUT, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {OUTPUT}: {width}x{height} PNG, {out_size} bytes, "
          f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
