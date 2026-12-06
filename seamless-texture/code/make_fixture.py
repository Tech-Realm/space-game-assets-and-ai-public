#!/usr/bin/env python3
"""A non-tiling test texture: smooth gradient + blobs (left edge != right edge). usage: make_fixture.py out.png"""
import random, sys
from PIL import Image, ImageDraw, ImageFilter
random.seed(7); im = Image.new("RGB", (700, 600)); d = ImageDraw.Draw(im)
for x in range(700):
    d.line((x, 0, x, 600), fill=(60 + x // 5, 90, 160 - x // 6))
for _ in range(60):
    x, y, r = random.randint(0, 700), random.randint(0, 600), random.randint(8, 40); d.ellipse((x - r, y - r, x + r, y + r), fill=(random.randint(80, 200),) * 3)
im.filter(ImageFilter.GaussianBlur(2)).save(sys.argv[1])
