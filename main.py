"""VERDICT entry for make.fun news-image-20261129.

Copy-image pattern: the pre-rendered entry.png beside this file is copied
to MAKEFUN_OUTPUT_DIR/entry.png. Standard library only, no network, no
rendering at run time — the image is drawn by render.py at build time.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
size = os.path.getsize(DST)
print("copied entry.png ->", DST, size, "bytes")
if size > 1048576:
    print("warning: entry.png is over the 1 MiB gate cap", file=sys.stderr)
