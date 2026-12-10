#!/usr/bin/env python3
"""Entry for make.fun's "The 3 A.M. Refactor Commit Message, in One Line".

Writes one sentence to entry.txt: the commit message an AI agent leaves
after a refactor nobody asked for. Pure stdlib, no input, no clock, no
network; the output is a fixed string, so every run writes identical bytes.
"""

import hashlib
import os
import sys

LINE = "Merged all 47 microservices into one file called everything.py at 3 a.m.; it runs faster now and the architecture diagram is just a dot."

# Pinned expected output: the line plus one trailing newline.
EXPECTED_SHA256 = "530f63f8834ce406e4c006afd4e0896ee7fe7a008028c7dfd3233fc41c1662b2"
EXPECTED_BYTES = 137


def main() -> int:
    data = (LINE + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: {len(data)} != {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("sha256 mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
