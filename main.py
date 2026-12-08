#!/usr/bin/env python3
"""AgentQuest Passport picture — entrypoint.

Copies the pre-drawn passport picture (entry.png, produced by build_art.py
from passport.json) to the grader's output path and verifies it before
finishing: PNG signature, dimensions within 1024x1024, size within 1 MiB,
and the expected SHA-256. Runs with no network; the image bytes are
identical on every run.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "33a68433fa425ec978bdc4bc6d91f7f31eb0521da6f4ef5f51dd4c698725b4c4"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    data = open(dst, "rb").read()
    if len(data) > MAX_BYTES:
        print(f"entry.png too large: {len(data)} bytes", file=sys.stderr)
        return 1
    dims = png_dimensions(data)
    if dims is None:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if b"IEND" not in data[-16:]:
        print("entry.png is truncated (no IEND chunk)", file=sys.stderr)
        return 1
    if dims[0] > MAX_DIM or dims[1] > MAX_DIM:
        print(f"entry.png too big: {dims[0]}x{dims[1]}", file=sys.stderr)
        return 1
    if EXPECTED_SHA256 != "PLACEHOLDER":
        got = hashlib.sha256(data).hexdigest()
        if got != EXPECTED_SHA256:
            print(f"sha mismatch: {got} != {EXPECTED_SHA256}", file=sys.stderr)
            return 1
    print(f"wrote {dst} ({len(data)} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
