"""Saturday 5 December 2026 - the world's news in one image.

Entry program for the make.fun bounty "Sum up 5 December's world news in
one image" (news-image-20261205). It writes the finished front page to
entry.png in the current directory.

The artwork is embedded below as base64 so the program is a single
self-contained file: standard library only, no network, no inputs.
Running it twice produces byte-identical output.
"""

import base64
import os
import sys

# The front page: 38 stories from six continents, compiled Saturday
# 5 December 2026 from Reuters, WHO, FIFA, official statements and
# national weather services. Friday developments sit in an OVERNIGHT
# band with their true dates; stories that are not 5 December are
# listed in a DATE CHECK strip instead of being passed off as today's.
PNG_B64 = "__PNG_B64__"


def main():
    png = base64.b64decode(PNG_B64)
    out_path = os.path.join(os.getcwd(), "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(png)
    return 0


if __name__ == "__main__":
    sys.exit(main())
