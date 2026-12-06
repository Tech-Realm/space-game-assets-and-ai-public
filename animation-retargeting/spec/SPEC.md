# animation-retargeting

## Goal
Mocap or library animations (e.g. Mixamo-style rigs) play on our character rig, baked so the GLB has no constraints, verified numerically.

## Steps
1. Import source animation and target rig into one .blend (FBX import for Mixamo).
2. If bone names differ, write a map JSON `{"target_bone": "source_bone"}` (e.g. `mixamorig:Spine` -> `spine`).
3. Run `blender -b rig.blend --python code/retarget.py -- out.glb --src SourceArmature --tgt OurRig --map map.json`.
4. It adds Copy Rotation constraints (local space), bakes visual keys over the scene range, removes constraints, checks the mid-frame pose error, deletes the source and exports.
5. Gate: `python3 _shared/tools/glbtool.py inspect out.glb --need-anim --need-skin`.

## Edge cases
- Different rest poses (A-pose vs T-pose): fix the rest pose first or rotations come out offset.
- Root motion: copy location on the root/hips only, scaled by leg-length ratio.

## Don'ts
- Don't retarget onto rigs with different bone roll without checking a mid-frame pose.
- Don't ship Mixamo animations outside the terms of Adobe's licence.
