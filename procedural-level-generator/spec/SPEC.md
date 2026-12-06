# procedural-level-generator

## Goal
Endless playable layouts for a 2D game: deterministic from a seed, loadable by Phaser/Tiled, never with unreachable rooms.

## Steps
1. Run `python3 code/levelgen.py --seed 42 --w 64 --h 48 --out out/level.json` (Tiled JSON: one tile layer, 1 = floor, 2 = wall; plus an object layer with spawn and exit).
2. Load in Phaser: `this.load.tilemapTiledJSON('lvl', 'level.json')`.
3. Verify: `python3 code/verify_level.py out/level.json` (flood fill from spawn reaches all floor and the exit).
4. Tune room sizes/min split in the constants at the top.

## Edge cases
- Tiny maps can't fit the minimum rooms: the generator raises instead of making a broken map.
- Same seed + same version = same map: store the seed with the save game.

## Don'ts
- Don't place spawn and exit in the same room.
- Don't ship a level without running the reachability check.
