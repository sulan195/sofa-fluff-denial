"""Sofa Fluff Denial: writes the entry image to /output/entry.png.

The picture is an original editorial cartoon: a golden retriever sitting
proudly amid an exploded sofa cushion, one paw raised in a solemn oath of
innocence, fluff on its head like a judge's wig and a tuft stuck to its nose.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else HERE
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
