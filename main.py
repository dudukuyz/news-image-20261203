#!/usr/bin/env python3
"""Entry program for news-image-20261203: THE GLOBAL LEDGER front page.

Copies the front-page image beside this file to the output directory
(/output in the grader, $MAKEFUN_OUTPUT_DIR for a local run).
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def picture_refusals(path: Path) -> list[str]:
    """Gate limits the picture is past, as lines: byte cap, pixel size, format."""
    data = path.read_bytes()
    found: list[str] = []
    if len(data) > MAX_BYTES:
        found.append(f"picture cap: entry.png is {len(data):,} bytes (max {MAX_BYTES:,})")
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        if width > MAX_SIDE or height > MAX_SIDE:
            found.append(f"picture cap: entry.png is {width}x{height} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    else:
        found.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    return found


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT / "entry.png")
    for line in picture_refusals(HERE / "entry.png"):
        print(line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
