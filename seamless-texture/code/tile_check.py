#!/usr/bin/env python3
"""Seam score: mean |difference| across the wrap edges vs. the mean difference between neighbouring interior columns/rows.
usage: tile_check.py tile.png [--ratio 1.6]   TILE OK when seam <= ratio * interior"""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("L"); w, h = im.size; px = im.load()
ratio = float(sys.argv[sys.argv.index("--ratio") + 1]) if "--ratio" in sys.argv else 1.6
seam = (sum(abs(px[0, y] - px[w - 1, y]) for y in range(h)) / h + sum(abs(px[x, 0] - px[x, h - 1]) for x in range(w)) / w) / 2
inner = (sum(abs(px[w // 3, y] - px[w // 3 + 1, y]) for y in range(h)) / h + sum(abs(px[x, h // 3] - px[x, h // 3 + 1]) for x in range(w)) / w) / 2
print("seam=%.2f interior=%.2f pot=%s" % (seam, inner, (w & (w - 1)) == 0))
ok = seam <= ratio * max(inner, 1.0) and (w & (w - 1)) == 0
print("TILE OK" if ok else "TILE FAIL"); sys.exit(0 if ok else 1)
