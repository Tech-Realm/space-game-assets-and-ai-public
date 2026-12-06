# sprite-atlas-packer

## Goal
One atlas image + JSON-hash data so a 2D game makes one texture bind for all its sprites.

## Steps
1. Put frames in a folder (`walk_0.png`, `walk_1.png`, ...).
2. Run `python3 code/pack_atlas.py frames/ out/atlas --pad 2` -> `atlas.png` + `atlas.json` (TexturePacker 'JSON hash' layout).
3. Phaser: `this.load.atlas('hero', 'atlas.png', 'atlas.json')`; Pixi 8: `Assets.load('atlas.json')`.
4. Verify: `python3 code/verify_atlas.py out/atlas.json` (no overlaps, all inside, POT).

## Edge cases
- Max texture size on old phones is 2048 or 4096: split into several atlases above that.
- Padding avoids bleeding with linear filtering; use 2 px.

## Don'ts
- Don't mix pixel-art (nearest) and smooth sprites in one atlas.
- Don't rotate frames unless the loader supports it (this packer never rotates).
