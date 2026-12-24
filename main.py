#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene — wordless picture entry.

Copies the bundled entry.png (1024x1024, palette PNG, <=1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png, falling back to /output/entry.png.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1_048_576  # gate: at most 1 MiB
MAX_SIDE = 1024        # gate: at most 1024x1024


def check_gate(path: Path) -> None:
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {len(data)} > {MAX_BYTES}")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png too big: {width}x{height}")


def main() -> None:
    src = HERE / "entry.png"
    check_gate(src)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
