#!/usr/bin/env python3
"""Shelf-pack PNG frames into a power-of-two atlas + TexturePacker-style JSON hash.
usage: pack_atlas.py <frames-dir> <out-prefix> [--pad 2] [--max 4096]"""
import argparse, json, os
from PIL import Image
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--pad", type=int, default=2); ap.add_argument("--max", type=int, default=4096)
a = ap.parse_args()
frames = [(f, Image.open(os.path.join(a.src, f)).convert("RGBA")) for f in sorted(os.listdir(a.src)) if f.lower().endswith(".png")]
frames.sort(key=lambda t: -t[1].height)
area = sum((im.width + a.pad) * (im.height + a.pad) for _, im in frames); size = 64
while size * size < area * 1.15 or size < max(im.width + a.pad for _, im in frames):
    size *= 2
while True:
    x = y = shelf = 0; place = {}; ok = True
    for name, im in frames:
        if x + im.width + a.pad > size:
            x, y, shelf = 0, y + shelf, 0
        if y + im.height + a.pad > size:
            ok = False; break
        place[name] = (x, y); x += im.width + a.pad; shelf = max(shelf, im.height + a.pad)
    if ok:
        break
    size *= 2
    if size > a.max:
        raise SystemExit("FAIL frames do not fit in %d px; split the atlas" % a.max)
atlas = Image.new("RGBA", (size, size), (0, 0, 0, 0)); data = {"frames": {}, "meta": {"image": os.path.basename(a.out) + ".png", "size": {"w": size, "h": size}, "scale": "1", "format": "RGBA8888"}}
for name, im in frames:
    x, y = place[name]; atlas.paste(im, (x, y))
    data["frames"][name] = {"frame": {"x": x, "y": y, "w": im.width, "h": im.height}, "rotated": False, "trimmed": False,
                            "spriteSourceSize": {"x": 0, "y": 0, "w": im.width, "h": im.height}, "sourceSize": {"w": im.width, "h": im.height}}
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
atlas.save(a.out + ".png"); json.dump(data, open(a.out + ".json", "w"), indent=1)
print("ATLAS %dx%d frames=%d" % (size, size, len(frames)))
