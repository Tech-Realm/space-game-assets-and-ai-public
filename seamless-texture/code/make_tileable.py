#!/usr/bin/env python3
"""usage: make_tileable.py in.png out.png [--size 1024] [--blend 0.25]
Overlap cross-fade: resize the source to (size+b), then fade the extra b columns/rows into the first b columns/rows
with a linear ramp. Column size-1 and the faded column 0 come from neighbouring source columns, so the wrap is continuous."""
import argparse
from PIL import Image
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("dst"); ap.add_argument("--size", type=int, default=1024); ap.add_argument("--blend", type=float, default=0.25)
a = ap.parse_args(); n = a.size; b = max(2, int(n * a.blend))
im = Image.open(a.src).convert("RGB"); s = min(im.size)
im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((n + b, n + b), Image.LANCZOS)
ramp = Image.new("L", (b, 1)); ramp.putdata([int(255 * x / (b - 1)) for x in range(b)])   # 0 at left -> 255 at right
def fade_x(img):
    w, h = img.size; base = img.crop((0, 0, n, h)); head = img.crop((0, 0, b, h)); tail = img.crop((n, 0, n + b, h))
    mask = ramp.resize((b, h), Image.NEAREST); base.paste(Image.composite(head, tail, mask), (0, 0)); return base
out = fade_x(im)                                               # n x (n+b)
out = fade_x(out.transpose(Image.TRANSPOSE)).transpose(Image.TRANSPOSE)  # n x n
out.save(a.dst); print("TILE %dx%d" % out.size)
