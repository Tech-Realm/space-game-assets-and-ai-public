#!/usr/bin/env python3
"""BSP room levels -> Tiled JSON. usage: levelgen.py --seed N --w 64 --h 48 --out level.json"""
import argparse, json, random
MIN_LEAF, MIN_ROOM = 10, 4
ap = argparse.ArgumentParser(); ap.add_argument("--seed", type=int, default=1); ap.add_argument("--w", type=int, default=64); ap.add_argument("--h", type=int, default=48); ap.add_argument("--out", required=True)
a = ap.parse_args(); R = random.Random(a.seed)
if a.w < MIN_LEAF * 2 or a.h < MIN_LEAF * 2: raise SystemExit("map too small")
grid = [[2] * a.w for _ in range(a.h)]
def split(x, y, w, h, depth=0):
    if depth > 6 or (w < MIN_LEAF * 2 and h < MIN_LEAF * 2): return [(x, y, w, h)]
    horiz = h > w if abs(h - w) > 4 else R.random() < 0.5
    if horiz and h >= MIN_LEAF * 2:
        c = R.randint(MIN_LEAF, h - MIN_LEAF); return split(x, y, w, c, depth + 1) + split(x, y + c, w, h - c, depth + 1)
    if w >= MIN_LEAF * 2:
        c = R.randint(MIN_LEAF, w - MIN_LEAF); return split(x, y, c, h, depth + 1) + split(x + c, y, w - c, h, depth + 1)
    return [(x, y, w, h)]
rooms = []
for (x, y, w, h) in split(1, 1, a.w - 2, a.h - 2):
    rw, rh = R.randint(MIN_ROOM, w - 2), R.randint(MIN_ROOM, h - 2); rx, ry = x + R.randint(1, w - rw - 1), y + R.randint(1, h - rh - 1)
    for j in range(ry, ry + rh):
        for i in range(rx, rx + rw): grid[j][i] = 1
    rooms.append((rx + rw // 2, ry + rh // 2))
for (x1, y1), (x2, y2) in zip(rooms, rooms[1:]):          # L-shaped corridors in leaf order keep everything connected
    for i in range(min(x1, x2), max(x1, x2) + 1): grid[y1][i] = 1
    for j in range(min(y1, y2), max(y1, y2) + 1): grid[j][x2] = 1
spawn, exit_ = rooms[0], rooms[-1]
data = {"type": "map", "version": "1.10", "orientation": "orthogonal", "renderorder": "right-down", "width": a.w, "height": a.h, "tilewidth": 16, "tileheight": 16, "infinite": False,
        "layers": [{"type": "tilelayer", "name": "ground", "id": 1, "width": a.w, "height": a.h, "x": 0, "y": 0, "opacity": 1, "visible": True, "data": [v for row in grid for v in row]},
                   {"type": "objectgroup", "name": "markers", "id": 2, "opacity": 1, "visible": True, "x": 0, "y": 0, "objects": [
                       {"id": 1, "name": "spawn", "x": spawn[0] * 16, "y": spawn[1] * 16, "width": 0, "height": 0, "point": True, "rotation": 0, "type": "", "visible": True},
                       {"id": 2, "name": "exit", "x": exit_[0] * 16, "y": exit_[1] * 16, "width": 0, "height": 0, "point": True, "rotation": 0, "type": "", "visible": True}]}],
        "tilesets": [{"firstgid": 1, "name": "basic", "tilewidth": 16, "tileheight": 16, "tilecount": 2, "columns": 2, "image": "tiles.png", "imagewidth": 32, "imageheight": 16, "margin": 0, "spacing": 0}],
        "nextlayerid": 3, "nextobjectid": 3, "properties": [{"name": "seed", "type": "int", "value": a.seed}]}
json.dump(data, open(a.out, "w")); print("LEVEL seed=%d rooms=%d floor=%d" % (a.seed, len(rooms), sum(r.count(1) for r in grid)))
