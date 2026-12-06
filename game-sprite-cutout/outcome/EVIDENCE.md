# Evidence: game-sprite-cutout

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check game-sprite-cutout`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: cutout-clean
    description: "synthetic generated image -> transparent, trimmed, power-of-two sprite with no key colour left"
    run: "mkdir -p out && python3 code/make_fixture.py out/raw.png && python3 code/sprite_cutout.py out/raw.png out/sprite.png && python3 code/verify_sprite.py out/sprite.png"
    expect_exit: 0
    expect_regex: "SPRITE \\d+x\\d+[\\s\\S]*SPRITE OK"
    timeout: 120
  - name: pixel-art-mode
    description: "pixel-art downscale to 64 px with a 16-colour palette still verifies"
    run: "mkdir -p out && python3 code/make_fixture.py out/raw.png && python3 code/sprite_cutout.py out/raw.png out/px.png --pixel 64 --colors 16 && python3 code/verify_sprite.py out/px.png"
    expect_exit: 0
    expect_regex: "SPRITE 64x64[\\s\\S]*SPRITE OK"
    timeout: 120
rubric:
  - "On a real Codex-generated sprite: no halo at normal zoom."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:37:13 | codex-image | default | darwin-a8f040c2 | PASS | 0.86 |
| 2026-12-04T10:12:43 | local-pillow | default | darwin-a8f040c2 | PASS | 1.99 |
| 2026-12-04T17:57:45 | mflux | default | darwin-a8f040c2 | PASS | 1.56 |
| 2026-12-04T17:57:46 | mflux | default | darwin-a8f040c2 | PASS | 1.37 |
| 2026-12-04T17:57:49 | mflux | default | darwin-a8f040c2 | PASS | 2.27 |
| 2026-12-04T18:09:16 | mflux | default | darwin-a8f040c2 | PASS | 1.22 |
| 2026-12-04T18:09:18 | mflux | default | darwin-a8f040c2 | PASS | 1.19 |
| 2026-12-04T18:09:20 | mflux | default | darwin-a8f040c2 | PASS | 2.24 |

