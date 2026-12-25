#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene — wordless picture entry.

Copies the bundled 1024x1024 illustration to /output/entry.png.
The picture: a smug tuxedo cat sitting proudly beside an overturned
coffee mug, coffee river and paw-prints giving the game away, while
the cat's raised chin and half-closed eyes insist nothing happened.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    # Gate guard: the sealed scorer wants a whole PNG/JPEG, 1024x1024,
    # at most 1 MiB. Fail loudly here rather than ship a broken picture.
    with open(src, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, want 1024x1024")
    if os.path.getsize(src) > 1048576:
        raise SystemExit("entry.png exceeds 1 MiB")
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
