# game-sprite-cutout

## Goal
A transparent PNG sprite ready for an atlas, from an AI image prompted onto a flat key colour.

## Steps
1. Generate on the free route with a flat key background: `~/gen-image.sh "<subject>, game sprite, centered, flat magenta #FF00FF background" raw.png`.
2. Cut out: `python3 code/sprite_cutout.py raw.png sprite.png --key auto --tol 40` (flood fill from the corners, so key-coloured pixels inside the subject survive).
3. Pixel art: add `--pixel 64 --colors 16`.
4. Pack many sprites with `sprite-atlas-packer`.

## Edge cases
- Soft shadows on the background leave a halo: raise --tol or ask for 'no shadow' in the prompt.
- Hair/fur edges: key-colour fringes; `--despill` pulls key colour out of edge pixels.

## Don'ts
- Don't use a background colour that appears in the subject.
- Don't ship sprites of characters/brands we don't own.
