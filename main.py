"""Saturday 5 December 2026 - the world's news in one image.

Entry program for the make.fun bounty "Sum up 5 December's world news in
one image" (news-image-20261205). It writes the finished front page to
entry.png in the output directory ($MAKEFUN_OUTPUT_DIR, else /output).

The artwork is embedded below as base64 so the program is a single
self-contained file: standard library only, no network, no inputs.
Before writing, the program checks the bytes really are a complete PNG
inside the contest limits (at most 1024x1024, at most 1 MiB). Running
it twice produces byte-identical output.
"""

import base64
import os
import struct
import sys

# The front page: 38 stories from six continents, compiled Saturday
# 5 December 2026 from Reuters, WHO, FIFA, official statements and
# national weather services. Friday developments sit in an OVERNIGHT
# band with their true dates; stories that are not 5 December are
# listed in a DATE CHECK strip instead of being passed off as today's.
PNG_B64 = "__PNG_B64__"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_DIM = 1024


def check_png(png):
    """Raise ValueError unless png is a complete PNG within the limits."""
    if len(png) > MAX_BYTES:
        raise ValueError("image is larger than 1 MiB")
    if not png.startswith(PNG_SIGNATURE):
        raise ValueError("image does not start with the PNG signature")
    # Walk the chunks: the first must be IHDR, the last must be IEND,
    # and every chunk must fit inside the file.
    pos = len(PNG_SIGNATURE)
    width = height = None
    seen_iend = False
    while pos + 8 <= len(png):
        (length,) = struct.unpack(">I", png[pos:pos + 4])
        kind = png[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(png):
            raise ValueError("truncated PNG chunk")
        if width is None:
            if kind != b"IHDR" or length < 8:
                raise ValueError("first PNG chunk is not IHDR")
            width, height = struct.unpack(">II", png[pos + 8:pos + 16])
        if kind == b"IEND":
            seen_iend = True
            pos = end
            break
        pos = end
    if not seen_iend:
        raise ValueError("PNG has no IEND chunk")
    if width is None or width > MAX_DIM or height > MAX_DIM:
        raise ValueError("image dimensions exceed 1024x1024")


def main():
    png = base64.b64decode(PNG_B64)
    check_png(png)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(png)
    return 0


if __name__ == "__main__":
    sys.exit(main())
