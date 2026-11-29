"""Entrypoint for the news-image-20261128 make.fun entry.

Copies the pre-rendered ``entry.png`` into the output directory and
verifies the copy is byte-identical to the source. Stdlib only: no
third-party imports, no network, no randomness, and nothing is written
into the repository directory.

Output directory: ``$MAKEFUN_OUTPUT_DIR`` when set, else ``/output``.
Exits non-zero on any failure (missing source, unwritable output
directory, or a hash mismatch after copying).
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fail(message):
    print("main.py: error: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        return fail("source image not found: " + source)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output dir %r: %s" % (output_dir, exc))
    destination = os.path.join(output_dir, SOURCE_NAME)
    try:
        shutil.copyfile(source, destination)
    except OSError as exc:
        return fail("cannot copy to %r: %s" % (destination, exc))
    try:
        source_hash, dest_hash = sha256_of(source), sha256_of(destination)
    except OSError as exc:
        return fail("cannot read back files for verification: %s" % exc)
    if source_hash != dest_hash:
        return fail("hash mismatch: source %s != dest %s"
                    % (source_hash, dest_hash))
    print("copied %s -> %s (sha256 %s)" % (source, destination, dest_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
