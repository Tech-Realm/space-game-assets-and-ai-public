#!/usr/bin/env python3
"""Background-key cut-out for game sprites.
usage: sprite_cutout.py in.png out.png [--key auto|#RRGGBB] [--tol 40] [--pixel N] [--colors K] [--despill] [--no-pot]"""
import argparse
from collections import deque
from PIL import Image
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("dst"); ap.add_argument("--key", default="auto")
ap.add_argument("--tol", type=int, default=40); ap.add_argument("--pixel", type=int); ap.add_argument("--colors", type=int)
ap.add_argument("--despill", action="store_true"); ap.add_argument("--no-pot", action="store_true"); a = ap.parse_args()
im = Image.open(a.src).convert("RGBA"); w, h = im.size; px = im.load()
key = px[0, 0][:3] if a.key == "auto" else tuple(int(a.key.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
near = lambda c: sum((c[i] - key[i]) ** 2 for i in range(3)) <= a.tol * a.tol * 3
seen = bytearray(w * h); q = deque((x, y) for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)))
while q:
    x, y = q.popleft()
    if not (0 <= x < w and 0 <= y < h) or seen[y * w + x] or not near(px[x, y]):
        continue
    seen[y * w + x] = 1; px[x, y] = (0, 0, 0, 0)
    q.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
if a.despill:
    for y in range(h):
        for x in range(w):
            r, g, b, al = px[x, y]
            if al and (x and not px[x - 1, y][3] or y and not px[x, y - 1][3]):
                px[x, y] = (min(r, max(g, b)) if key[0] > 200 else r, g, min(b, max(r, g)) if key[2] > 200 else b, al)
bbox = im.getbbox()
if not bbox:
    raise SystemExit("FAIL everything was background")
im = im.crop(bbox)
if a.pixel:
    s = a.pixel / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.NEAREST)
if a.colors:
    alpha = im.getchannel("A"); im = im.convert("RGB").quantize(a.colors).convert("RGBA"); im.putalpha(alpha)
if not a.no_pot:
    p = 1
    while p < max(im.size):
        p *= 2
    canvas = Image.new("RGBA", (p, p), (0, 0, 0, 0)); canvas.paste(im, ((p - im.width) // 2, (p - im.height) // 2)); im = canvas
im.save(a.dst); print("SPRITE %dx%d key=%s" % (im.width, im.height, "#%02x%02x%02x" % key))
