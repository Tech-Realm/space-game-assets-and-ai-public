"""Blender headless retarget: copy a source armature's animation onto a target rig with matching bone names, bake it,
check the pose matches, export the target as an animated, skinned GLB.
usage: blender -b [file.blend] --python retarget.py -- out.glb [--demo] [--src NAME --tgt NAME] [--map map.json]
--map: JSON {"target_bone": "source_bone"} when names differ (e.g. Mixamo -> our rig)."""
import bpy, json, math, sys
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = argv[0] if argv else "retargeted.glb"
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
BONES = [("root", None, 0.5), ("spine", "root", 1.0), ("head", "spine", 0.5)]


def make_rig(name, scale, with_mesh):
    arm = bpy.data.armatures.new(name); ob = bpy.data.objects.new(name, arm); bpy.context.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob; bpy.ops.object.mode_set(mode="EDIT"); z = 0
    for b, parent, ln in BONES:
        eb = arm.edit_bones.new(b); eb.head = (0, 0, z); z += ln * scale; eb.tail = (0, 0, z)
        if parent:
            eb.parent = arm.edit_bones[parent]; eb.use_connect = True
    bpy.ops.object.mode_set(mode="OBJECT")
    if with_mesh:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.2 * scale, depth=z, location=(0, 0, z / 2), vertices=12)
        me = bpy.context.active_object; me.name = name + "_body"
        me.select_set(True); ob.select_set(True); bpy.context.view_layer.objects.active = ob
        bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    return ob


if "--demo" in argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    src = make_rig("src", 1.0, False); tgt = make_rig("tgt", 1.5, True)
    sc = bpy.context.scene; sc.frame_start, sc.frame_end = 1, 24
    for f, ang in ((1, 0), (12, 40), (24, 0)):
        pb = src.pose.bones["spine"]; pb.rotation_mode = "XYZ"; pb.rotation_euler = (math.radians(ang), 0, 0)
        pb.keyframe_insert("rotation_euler", frame=f)
else:
    src, tgt = bpy.data.objects[opt("--src", "src")], bpy.data.objects[opt("--tgt", "tgt")]
mapping = json.load(open(opt("--map"))) if opt("--map") else {b.name: b.name for b in tgt.pose.bones if b.name in src.pose.bones}
for tb, sb in mapping.items():
    c = tgt.pose.bones[tb].constraints.new("COPY_ROTATION"); c.target = src; c.subtarget = sb
    c.target_space = c.owner_space = "LOCAL"
sc = bpy.context.scene
bpy.ops.object.select_all(action="DESELECT"); tgt.select_set(True); bpy.context.view_layer.objects.active = tgt
bpy.ops.object.mode_set(mode="POSE"); bpy.ops.pose.select_all(action="SELECT")
bpy.ops.nla.bake(frame_start=sc.frame_start, frame_end=sc.frame_end, only_selected=True, visual_keying=True, clear_constraints=True, bake_types={"POSE"})
bpy.ops.object.mode_set(mode="OBJECT")
sc.frame_set(12)
worst = max((src.pose.bones[s].matrix_basis.to_quaternion().rotation_difference(tgt.pose.bones[t].matrix_basis.to_quaternion()).angle) for t, s in mapping.items())
moved = max(src.pose.bones[s].matrix_basis.to_quaternion().angle for s in mapping.values())
print("RETARGET source rotation at mid frame: %.3f rad" % moved)
print("RETARGET max rotation error at mid frame: %.4f rad" % worst)
bpy.data.objects.remove(src)
for o in bpy.context.scene.objects:
    o.select_set(True)
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", export_animations=True, export_skins=True)
print("EXPORTED", out, "OK" if worst < 0.01 and moved > 0.1 else "POSE MISMATCH")
