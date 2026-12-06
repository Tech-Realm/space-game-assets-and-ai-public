# Evidence: seamless-texture

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check seamless-texture`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: raw-does-not-tile
    description: "the synthetic source fails the seam test (the test can fail)"
    run: "mkdir -p out && python3 code/make_fixture.py out/raw.png && python3 -c \"from PIL import Image; Image.open('out/raw.png').resize((512,512)).save('out/raw512.png')\" && python3 code/tile_check.py out/raw512.png"
    expect_exit: 1
    expect_regex: "TILE FAIL"
    timeout: 120
  - name: tiled-passes
    description: "after make_tileable the texture tiles"
    run: "mkdir -p out && python3 code/make_fixture.py out/raw.png && python3 code/make_tileable.py out/raw.png out/tile.png --size 512 && python3 code/tile_check.py out/tile.png"
    expect_exit: 0
    expect_regex: "TILE 512x512[\\s\\S]*TILE OK"
    timeout: 120
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:37:14 | codex-image | default | darwin-a8f040c2 | PASS | 0.59 |
| 2026-12-04T10:12:47 | local-pillow | default | darwin-a8f040c2 | PASS | 1.18 |
| 2026-12-04T17:57:54 | mflux | default | darwin-a8f040c2 | PASS | 1.39 |
| 2026-12-04T17:57:55 | mflux | default | darwin-a8f040c2 | PASS | 1.17 |
| 2026-12-04T17:57:56 | mflux | default | darwin-a8f040c2 | PASS | 1.52 |
| 2026-12-04T18:09:32 | mflux | default | darwin-a8f040c2 | PASS | 1.07 |
| 2026-12-04T18:09:33 | mflux | default | darwin-a8f040c2 | PASS | 1.12 |
| 2026-12-04T18:09:35 | mflux | default | darwin-a8f040c2 | PASS | 1.26 |

