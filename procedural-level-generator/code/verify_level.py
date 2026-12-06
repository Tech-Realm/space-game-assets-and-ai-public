#!/usr/bin/env python3
"""Reachability check for a generated Tiled level: all floor reachable from spawn, exit reachable, spawn != exit."""
import json, sys
from collections import deque
d = json.load(open(sys.argv[1])); W, H = d["width"], d["height"]; g = d["layers"][0]["data"]
obj = {o["name"]: (int(o["x"] // 16), int(o["y"] // 16)) for o in d["layers"][1]["objects"]}
s, e = obj["spawn"], obj["exit"]; floor = {(i % W, i // W) for i, v in enumerate(g) if v == 1}
seen = {s}; q = deque([s])
while q:
    x, y = q.popleft()
    for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if n in floor and n not in seen: seen.add(n); q.append(n)
ok = s in floor and e in seen and seen == floor and s != e
print("floor=%d reached=%d exit_reached=%s" % (len(floor), len(seen), e in seen)); print("LEVEL OK" if ok else "LEVEL FAIL"); sys.exit(0 if ok else 1)
