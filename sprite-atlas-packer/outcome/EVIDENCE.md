# Evidence: sprite-atlas-packer

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check sprite-atlas-packer`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: pack-40-frames
    description: "40 synthetic frames packed: no overlaps, all inside, POT"
    run: "rm -rf out && python3 code/make_frames.py out/frames 40 && python3 code/pack_atlas.py out/frames out/atlas && python3 code/verify_atlas.py out/atlas.json"
    expect_exit: 0
    expect_regex: "ATLAS \\d+x\\d+ frames=40[\\s\\S]*ATLAS OK"
    timeout: 120
rubric:
  - "Atlas loads in game-dev-web/phaser-game-skeleton with `this.load.atlas`."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:37:15 | local-pillow | default | darwin-a8f040c2 | PASS | 0.36 |
| 2026-12-04T10:12:47 | local-pillow | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T17:57:57 | local-pillow | default | darwin-a8f040c2 | PASS | 1.34 |
| 2026-12-04T17:57:58 | local-pillow | default | darwin-a8f040c2 | PASS | 1.2 |
| 2026-12-04T17:57:59 | local-pillow | default | darwin-a8f040c2 | PASS | 1.51 |
| 2026-12-04T18:09:33 | local-pillow | default | darwin-a8f040c2 | PASS | 0.43 |
| 2026-12-04T18:09:34 | local-pillow | default | darwin-a8f040c2 | PASS | 0.72 |
| 2026-12-04T18:09:34 | local-pillow | default | darwin-a8f040c2 | PASS | 0.65 |

