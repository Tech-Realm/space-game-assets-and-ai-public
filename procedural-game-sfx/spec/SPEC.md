# procedural-game-sfx

## Goal
A starter SFX set with no licensing questions, regenerated identically from a seed, normalised without clipping.

## Steps
1. Run `python3 code/sfx.py out/sfx --seed 1` -> six WAVs (44.1 kHz mono 16-bit).
2. Tweak presets in `PRESETS` (waveform, pitch slide, envelope, noise).
3. Convert for the web: `ffmpeg -i coin.wav -c:a libopus coin.ogg` (+ m4a for old Safari).
4. Music and voice: see `music-and-sound`.

## Edge cases
- Very short sounds click without a fade-out: the envelope always ends at 0.
- Same seed = same bytes: commit the seed, not just the WAV.

## Don'ts
- Don't normalise to 0 dBFS (no headroom); target peak -1 dBFS.
