#!/usr/bin/env python3
"""Verify a cut-out sprite: transparent corners, subject kept, size power of two. usage: verify_sprite.py sprite.png [--min-opaque 0.05]"""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGBA"); w, h = im.size; a = im.getchannel("A")
corners = [a.getpixel(p) for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
opaque = sum(1 for v in a.getdata() if v > 0) / (w * h)
pot = (w & (w - 1)) == 0 and (h & (h - 1)) == 0
magenta = sum(1 for r, g, b, al in im.getdata() if al and r > 200 and b > 200 and g < 60)
ok = all(c == 0 for c in corners) and opaque > 0.05 and pot and magenta == 0
print("corners=%s opaque=%.2f pot=%s key_left=%d" % (corners, opaque, pot, magenta)); print("SPRITE OK" if ok else "SPRITE FAIL"); sys.exit(0 if ok else 1)
