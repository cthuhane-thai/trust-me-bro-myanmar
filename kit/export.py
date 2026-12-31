"""FBX for Unreal, made the same way as Yangon Cartoon House (its 01_import.py reads them; slots are called C_rrggbb).
export_person('Mom', folder)                    model with skeleton and face shapes
export_acting('Mom', [(first, last, Acting)], folder, name)   movement; frames at FPS; place, turn and size are inside the movement (put the actor at 0,0,0)"""
import bpy, os
from stick import person
OPT = dict(use_selection=True, object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False, mesh_smooth_type='FACE', use_mesh_modifiers=False); FPS = 30   # render rule of this laptop
def pick(rg, ob): bpy.ops.object.select_all(action='DESELECT'); rg.select_set(True); ob.select_set(True); bpy.context.view_layer.objects.active = rg
def export_person(who, folder): os.makedirs(folder, exist_ok=True); rg, ob = person(who); pick(rg, ob); bpy.ops.export_scene.fbx(filepath=f'{folder}/{who}.fbx', bake_anim=False, **OPT); return rg, ob
def export_acting(who, parts, folder, name=None):
    os.makedirs(folder, exist_ok=True); rg, ob = person(who); sc = bpy.context.scene; ks = ob.data.shape_keys; n = 0
    for b in rg.pose.bones: b.rotation_mode = 'QUATERNION'
    last = {}
    for f0, f1, act in parts:
        for f in range(f0, f1 + 1):
            act.apply(rg, ob, (f + .001) / FPS); n += 1
            for b in rg.pose.bones:
                if b.name in last and last[b.name].dot(b.rotation_quaternion) < 0: b.rotation_quaternion.negate()
                last[b.name] = b.rotation_quaternion.copy(); b.keyframe_insert('rotation_quaternion', frame=f); b.keyframe_insert('location', frame=f)
                if b.name in ('root', 'hand_l', 'hand_r'): b.keyframe_insert('scale', frame=f)
            for k in ks.key_blocks[1:]: k.keyframe_insert('value', frame=f)
    for d in (rg, ks):
        a = d.animation_data.action
        for c in (a.fcurves if hasattr(a, 'fcurves') else [c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]):
            for k in c.keyframe_points: k.interpolation = 'CONSTANT'
    sc.render.fps = FPS; sc.frame_start = parts[0][0]; sc.frame_end = parts[-1][1]; pick(rg, ob); p = f'{folder}/{name or who}.fbx'
    bpy.ops.export_scene.fbx(filepath=p, bake_anim=True, bake_anim_use_nla_strips=False, bake_anim_use_all_actions=False, bake_anim_simplify_factor=0, **OPT); return p, n
