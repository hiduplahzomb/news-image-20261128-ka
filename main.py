#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to the grader output directory.

Stdlib only: the grader has no PIL, so this script must not import PIL
or any third-party package. It only copies the PNG rendered by draw.py
and verifies the copy is byte-identical to the source.

Output: $MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png when the
variable is unset. Exits non-zero on any failure.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(SRC):
        print("FAIL: source entry.png not found: %s" % SRC, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, dst)

    src_hash = sha256(SRC)
    dst_hash = sha256(dst)
    if src_hash != dst_hash:
        print("FAIL: copy mismatch: src %s != dst %s" % (src_hash, dst_hash),
              file=sys.stderr)
        return 1

    size = os.path.getsize(dst)
    if size > 1048576:
        print("FAIL: entry.png exceeds 1 MiB (%d bytes)" % size, file=sys.stderr)
        return 1

    print("OK: copied %s -> %s (%d bytes, sha256=%s)"
          % (SRC, dst, size, dst_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
