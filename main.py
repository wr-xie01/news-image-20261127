#!/usr/bin/env python3
"""Entrypoint: copy the drawn front page to the output directory.

Reads entry.png beside this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png). Before
copying it checks the file the gate checks: a whole PNG, at most
1 MiB, at most 1024 by 1024 pixels. Both runs write the same bytes,
because the file is copied, never redrawn.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        sys.exit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit("entry.png is %dx%d, over the 1024x1024 limit"
                 % (width, height))
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        sys.exit("entry.png is %d bytes, over the 1 MiB limit" % size)
    return width, height, size


def main():
    width, height, size = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, size))


if __name__ == "__main__":
    main()
