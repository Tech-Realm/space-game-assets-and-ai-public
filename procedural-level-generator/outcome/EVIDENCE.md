# Evidence: procedural-level-generator

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check procedural-level-generator`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: ten-seeds-reachable
    description: "10 seeds generate levels where every floor tile and the exit are reachable"
    run: "mkdir -p out && for s in 1 2 3 4 5 6 7 8 9 10; do python3 code/levelgen.py --seed $s --out out/l$s.json >/dev/null && python3 code/verify_level.py out/l$s.json | tail -1; done | sort | uniq -c"
    expect_exit: 0
    expect_regex: "^\\s*10 LEVEL OK\\s*$"
    timeout: 120
  - name: deterministic
    description: "same seed -> identical file"
    run: "mkdir -p out && python3 code/levelgen.py --seed 42 --out out/a.json >/dev/null && python3 code/levelgen.py --seed 42 --out out/b.json >/dev/null && cmp out/a.json out/b.json && echo SAME"
    expect_exit: 0
    expect_regex: "SAME"
    timeout: 120
rubric:
  - "Loads in Tiled and in game-dev-web/phaser-game-skeleton with a 2-tile tileset."
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:37:21 | local-python | default | darwin-a8f040c2 | PASS | 1.01 |
| 2026-12-04T10:12:46 | local-python | default | darwin-a8f040c2 | PASS | 1.84 |
| 2026-12-04T17:57:52 | local-python | default | darwin-a8f040c2 | PASS | 3.11 |
| 2026-12-04T17:57:55 | local-python | default | darwin-a8f040c2 | PASS | 2.57 |
| 2026-12-04T17:58:00 | local-python | default | darwin-a8f040c2 | PASS | 4.59 |
| 2026-12-04T18:09:28 | local-python | default | darwin-a8f040c2 | PASS | 2.66 |
| 2026-12-04T18:09:30 | local-python | default | darwin-a8f040c2 | PASS | 2.38 |
| 2026-12-04T18:09:32 | local-python | default | darwin-a8f040c2 | PASS | 1.98 |

