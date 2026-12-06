<!-- lp:generated:start -->
# Game assets and AI (public packs): pack index

Space `game-assets-and-ai-public` · category xr-games · visibility public-approved · owner waleed

## xr-games

### animation-retargeting 1.0.0

Retarget an animation from one armature to another in Blender headless (bone-name map, bake, pose verified at mid-clip) and export an animated, skinned GLB

Goal: Mocap or library animations (e.g. Mixamo-style rigs) play on our character rig, baked so the GLB has no constraints, verified numerically.

- path: `animation-retargeting/`
- keys: none
- tools: blender, python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via local-blender · reliability 8/8

### game-sprite-cutout 1.0.0

Turn a generated image on a flat background into a clean game sprite: background removed, trimmed, optional pixel-art downscale and palette, padded to a power of two

Goal: A transparent PNG sprite ready for an atlas, from an AI image prompted onto a flat key colour.

- path: `game-sprite-cutout/`
- keys: none
- tools: python3, Pillow
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via mflux · reliability 8/8

### procedural-game-sfx 1.0.0

Generate game sound effects (coin, jump, laser, explosion, hit, power-up) procedurally as WAV files with seeds, so they are royalty-free and reproducible

Goal: A starter SFX set with no licensing questions, regenerated identically from a seed, normalised without clipping.

- path: `procedural-game-sfx/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via local-python · reliability 8/8

### procedural-level-generator 1.0.0

Generate dungeon/room levels procedurally (BSP rooms + corridors) from a seed, export Tiled-compatible JSON, and verify every floor tile is reachable

Goal: Endless playable layouts for a 2D game: deterministic from a seed, loadable by Phaser/Tiled, never with unreachable rooms.

- path: `procedural-level-generator/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via local-python · reliability 8/8

### seamless-texture 1.0.0

Make a texture tile seamlessly (offset + cross-blend of the seams) and prove the edges match, for generated or photographed materials

Goal: A square, power-of-two texture whose left/right and top/bottom edges continue into each other, ready for repeat wrapping.

- path: `seamless-texture/`
- keys: none
- tools: python3, Pillow
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via mflux · reliability 8/8

### sprite-atlas-packer 1.0.0

Pack many sprite PNGs into one texture atlas plus a JSON frame map that Phaser and PixiJS load directly (shelf packing, padding, power-of-two)

Goal: One atlas image + JSON-hash data so a 2D game makes one texture bind for all its sprites.

- path: `sprite-atlas-packer/`
- keys: none
- tools: python3, Pillow
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via local-pillow · reliability 8/8
<!-- lp:generated:end -->
