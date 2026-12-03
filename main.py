#!/usr/bin/env python3
"""Write the cat's one-star review to /output/entry.txt.

Reads entry.txt shipped next to this script and copies it verbatim to
the output directory (MAKEFUN_OUTPUT_DIR, or /output by default).
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.txt"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DST = OUT_DIR / "entry.txt"


def main() -> int:
    raw = SRC.read_bytes()
    text = raw.decode("utf-8")
    if not text.strip():
        print("entry.txt is empty", file=sys.stderr)
        return 1
    # Fail fast: the gate requires 1-130 UTF-8 characters.
    if not 1 <= len(text) <= 130:
        print(f"entry.txt is {len(text)} chars, outside the 1-130 gate", file=sys.stderr)
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Verify the copy is byte-identical to the source before exiting.
    if hashlib.sha256(DST.read_bytes()).hexdigest() != hashlib.sha256(raw).hexdigest():
        print("output does not match entry.txt", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
