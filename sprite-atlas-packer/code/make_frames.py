#!/usr/bin/env python3
"""Make N synthetic frames of varied sizes. usage: make_frames.py out-dir [N]"""
import os, random, sys
from PIL import Image, ImageDraw
random.seed(3); d = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 40; os.makedirs(d, exist_ok=True)
for i in range(n):
    w, h = random.randint(12, 90), random.randint(12, 90); im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse((0, 0, w - 1, h - 1), fill=(random.randint(50, 255), 120, 200, 255)); im.save(os.path.join(d, "f_%03d.png" % i))
