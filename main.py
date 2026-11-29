"""Entry program for news-image-20261128 (program/v1, Python 3.13).

Writes the entry image to the output directory as entry.png. The image
(entry.png beside this file) is rendered at build time by render.py
from the day's news in news_data.py; this program only installs it, so
it needs nothing beyond the standard library and no network. It runs
twice in grading and writes the same bytes both times.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the output directory if needed, but never remove it: in
    # the grading sandbox it is a mount point owned by the harness.
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(target, "wb") as dst:
        shutil.copyfileobj(src, dst, length=1024 * 64)
    print("wrote", target, os.path.getsize(target), "bytes")


if __name__ == "__main__":
    main()
