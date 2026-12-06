# Evidence: procedural-game-sfx

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check procedural-game-sfx`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: sfx-set-valid
    description: "six SFX generated, format/duration/peak/ending verified"
    run: "rm -rf out/sfx && python3 code/sfx.py out/sfx --seed 1 && python3 code/verify_sfx.py out/sfx"
    expect_exit: 0
    expect_regex: "SFX OK 6"
    timeout: 120
  - name: seed-reproducible
    description: "same seed gives identical bytes"
    run: "rm -rf out/s1 out/s2 && python3 code/sfx.py out/s1 --seed 4 >/dev/null && python3 code/sfx.py out/s2 --seed 4 >/dev/null && cmp out/s1/explosion.wav out/s2/explosion.wav && echo SAME"
    expect_exit: 0
    expect_regex: "SAME"
    timeout: 120
rubric:
  - "Each sound reads as its name when played in a game."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:37:19 | local-python | default | darwin-a8f040c2 | PASS | 0.41 |
| 2026-12-04T10:12:45 | local-python | default | darwin-a8f040c2 | PASS | 0.78 |
| 2026-12-04T17:57:49 | local-python | default | darwin-a8f040c2 | PASS | 1.35 |
| 2026-12-04T17:57:51 | local-python | default | darwin-a8f040c2 | PASS | 1.36 |
| 2026-12-04T17:57:52 | local-python | default | darwin-a8f040c2 | PASS | 1.0 |
| 2026-12-04T18:09:23 | local-python | default | darwin-a8f040c2 | PASS | 1.58 |
| 2026-12-04T18:09:24 | local-python | default | darwin-a8f040c2 | PASS | 1.46 |
| 2026-12-04T18:09:25 | local-python | default | darwin-a8f040c2 | PASS | 0.97 |

