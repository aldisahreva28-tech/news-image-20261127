"""Copy the bundled front-page image to the make.fun output directory.

Entry for the make.fun bounty "Sum up 27 November's world news in one
image" (news-image-20261127). The image is a pre-drawn 1024x1024 PNG
newspaper front page, bundled as entry.png next to this script.

Standard library only; no network access. The program validates the
bundled PNG (magic bytes and IHDR dimensions), copies it, then verifies
the output byte-for-byte against the source so a truncated or corrupted
write is caught instead of silently submitted.
"""

import hashlib
import os
import shutil
import struct
import sys

ENTRY = "entry.png"
OUTPUT = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def validate_png(path):
    """Check PNG magic and that IHDR declares 1024x1024."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != PNG_MAGIC:
        return "not a PNG file (bad magic bytes)"
    if len(header) < 33 or header[12:16] != b"IHDR":
        return "missing PNG IHDR chunk"
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return f"unexpected dimensions {width}x{height}, want 1024x1024"
    return None


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY)
    if not os.path.isfile(src):
        return fail(f"bundled image missing: {src}")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        return fail(f"bundled image is {size} bytes, over the 1 MiB limit")
    problem = validate_png(src)
    if problem:
        return fail(f"bundled image invalid: {problem}")
    dst = os.path.join(out_dir, OUTPUT)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    if sha256(src) != sha256(dst):
        return fail("output does not match the bundled image")
    print(f"Wrote {dst} ({size} bytes, sha256 {sha256(dst)[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
