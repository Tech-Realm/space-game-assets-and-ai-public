#!/usr/bin/env python3
"""Procedural SFX (sfxr-style), stdlib only. usage: sfx.py <out-dir> [--seed N]"""
import math, os, random, struct, sys, wave
SR = 44100
PRESETS = {  # wave, f0, f1, dur, attack, decay, noise
    "coin": ("square", 988, 1319, 0.18, 0.002, 0.15, 0), "jump": ("square", 300, 700, 0.25, 0.005, 0.22, 0),
    "laser": ("saw", 1600, 300, 0.22, 0.001, 0.2, 0), "explosion": ("noise", 120, 40, 0.7, 0.005, 0.65, 1),
    "hit": ("noise", 400, 150, 0.12, 0.001, 0.11, 0.6), "powerup": ("triangle", 400, 1200, 0.5, 0.01, 0.45, 0)}
def osc(kind, ph, rnd):
    x = ph % 1.0
    return {"square": 1.0 if x < 0.5 else -1.0, "saw": 2 * x - 1, "triangle": 4 * abs(x - 0.5) - 1, "sine": math.sin(2 * math.pi * x), "noise": rnd.uniform(-1, 1)}[kind]
def render(name, seed):
    kind, f0, f1, dur, att, dec, noise = PRESETS[name]; rnd = random.Random(seed * 1000 + sum(map(ord, name)))
    n = int(SR * dur); ph = 0.0; out = []; held = 0.0
    for i in range(n):
        t = i / n; f = f0 * (f1 / f0) ** t; ph += f / SR
        env = min(1.0, i / max(1, att * SR)) * max(0.0, 1 - max(0, i - att * SR) / max(1, dec * SR))
        if kind == "noise":
            if i % max(1, int(SR / (f * 2))) == 0: held = rnd.uniform(-1, 1)
            s = held
        else:
            s = osc(kind, ph, rnd) * (1 - noise) + rnd.uniform(-1, 1) * noise
        out.append(s * env)
    out[-1] = 0.0
    peak = max(abs(v) for v in out) or 1.0; g = 10 ** (-1 / 20) / peak
    return [v * g for v in out]
d = sys.argv[1]; seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 1; os.makedirs(d, exist_ok=True)
for name in PRESETS:
    data = render(name, seed); p = os.path.join(d, name + ".wav")
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b"".join(struct.pack("<h", int(v * 32767)) for v in data))
    print("%s %.2fs peak=%.2fdBFS" % (name, len(data) / SR, 20 * math.log10(max(abs(v) for v in data))))
