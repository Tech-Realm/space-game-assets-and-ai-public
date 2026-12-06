#!/usr/bin/env python3
"""Synthetic 'generated' image: magenta background, a character-ish shape with a hole. usage: make_fixture.py out.png"""
import sys
from PIL import Image, ImageDraw
im = Image.new("RGB", (300, 220), (255, 0, 255)); d = ImageDraw.Draw(im)
d.ellipse((90, 30, 210, 190), fill=(40, 160, 90)); d.rectangle((135, 80, 165, 110), fill=(250, 230, 60)); d.ellipse((120, 60, 140, 80), fill=(20, 20, 20))
im.save(sys.argv[1])
