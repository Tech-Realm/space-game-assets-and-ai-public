#!/usr/bin/env python3
"""Check a SFX folder: 6 WAVs, 44.1k mono 16-bit, 0.05-2 s, peak between -3 and -0.5 dBFS, ends silent. usage: verify_sfx.py dir"""
import math, os, struct, sys, wave
bad = 0; files = sorted(f for f in os.listdir(sys.argv[1]) if f.endswith(".wav"))
for f in files:
    w = wave.open(os.path.join(sys.argv[1], f)); n = w.getnframes(); fr = w.readframes(n)
    s = struct.unpack("<%dh" % n, fr); peak = 20 * math.log10(max(abs(v) for v in s) / 32767); dur = n / w.getframerate()
    ok = w.getnchannels() == 1 and w.getsampwidth() == 2 and w.getframerate() == 44100 and 0.05 <= dur <= 2 and -3 <= peak <= -0.5 and abs(s[-1]) < 50
    print("%-14s %.2fs %.2fdBFS %s" % (f, dur, peak, "ok" if ok else "BAD")); bad += 0 if ok else 1
print("SFX OK %d" % len(files) if not bad and len(files) == 6 else "SFX FAIL"); sys.exit(1 if bad or len(files) != 6 else 0)
