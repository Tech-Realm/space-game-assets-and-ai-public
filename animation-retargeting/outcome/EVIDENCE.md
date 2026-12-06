# Evidence: animation-retargeting

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check animation-retargeting`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: demo-retarget
    description: "demo source anim retargeted onto a 1.5x rig: mid-frame pose error < 0.01 rad, animated skinned GLB exported"
    run: "mkdir -p out && blender -b --python code/retarget.py -- out/rt.glb --demo && python3 _shared/tools/glbtool.py inspect out/rt.glb --need-anim --need-skin"
    expect_exit: 0
    expect_regex: "max rotation error at mid frame: 0\\.00[\\s\\S]*EXPORTED .* OK[\\s\\S]*GLB OK"
    timeout: 300
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:37:19 | local-blender | default | darwin-a8f040c2 | PASS | 4.23 |
| 2026-12-04T10:12:49 | local-blender | default | darwin-a8f040c2 | PASS | 7.53 |
| 2026-12-04T17:57:43 | local-blender | default | darwin-a8f040c2 | PASS | 2.81 |
| 2026-12-04T17:57:45 | local-blender | default | darwin-a8f040c2 | PASS | 1.92 |
| 2026-12-04T17:57:47 | local-blender | default | darwin-a8f040c2 | PASS | 2.38 |
| 2026-12-04T18:09:23 | local-blender | default | darwin-a8f040c2 | PASS | 7.98 |
| 2026-12-04T18:09:28 | local-blender | default | darwin-a8f040c2 | PASS | 5.17 |
| 2026-12-04T18:09:31 | local-blender | default | darwin-a8f040c2 | PASS | 3.22 |

