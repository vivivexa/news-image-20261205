"""Saturday 5 December 2026 - the world's news in one image.

Entry program for the make.fun bounty "Sum up 5 December's world news in
one image" (news-image-20261205). The finished front page ships in this
repository as entry.png; this program checks it is a complete PNG inside
the contest limits and writes it to entry.png in the output directory
($MAKEFUN_OUTPUT_DIR, else /output). Standard library only, no network.
Running it twice produces byte-identical output.

The front page carries 38 stories from six continents, compiled
Saturday 5 December 2026 from Reuters, WHO, FIFA, official statements
and national weather services. Gambia votes for a president, Bitcoin
slides to $43,889, and Ukraine sits in the dark on day 1,746 of the
war. Friday developments carry OVERNIGHT labels or their true dates,
and a DATE CHECK strip names the big stories left out because they
are not 5 December news.
"""

import os
import struct
import sys
from pathlib import Path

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


def find_entry():
    """Locate the entry.png shipped beside this program."""
    here = Path(__file__).resolve().parent
    for candidate in (here / "entry.png", Path.cwd() / "entry.png",
                      Path("/bot/entry.png")):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("entry.png not found beside main.py")


def main():
    png = find_entry().read_bytes()
    check_png(png)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(png)
    return 0


if __name__ == "__main__":
    sys.exit(main())
