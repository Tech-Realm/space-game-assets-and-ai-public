#!/usr/bin/env python3
"""Check an atlas JSON: frames inside, no overlaps, POT size, image matches. usage: verify_atlas.py atlas.json"""
import json, os, sys
from PIL import Image
d = json.load(open(sys.argv[1])); W, H = d["meta"]["size"]["w"], d["meta"]["size"]["h"]; bad = []
img = Image.open(os.path.join(os.path.dirname(sys.argv[1]), d["meta"]["image"]))
if img.size != (W, H): bad.append("image size mismatch")
if W & (W - 1) or H & (H - 1): bad.append("not power of two")
R = [(n, f["frame"]) for n, f in d["frames"].items()]
for n, f in R:
    if f["x"] < 0 or f["y"] < 0 or f["x"] + f["w"] > W or f["y"] + f["h"] > H: bad.append("outside: " + n)
for i in range(len(R)):
    for j in range(i + 1, len(R)):
        a, b = R[i][1], R[j][1]
        if a["x"] < b["x"] + b["w"] and b["x"] < a["x"] + a["w"] and a["y"] < b["y"] + b["h"] and b["y"] < a["y"] + a["h"]: bad.append("overlap %s %s" % (R[i][0], R[j][0]))
print("frames=%d size=%dx%d" % (len(R), W, H)); [print("FAIL " + x) for x in bad[:10]]
print("ATLAS OK" if not bad else "ATLAS FAIL"); sys.exit(1 if bad else 0)
