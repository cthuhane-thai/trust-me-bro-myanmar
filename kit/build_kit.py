"""After --: props (all props -> FBX + sheet_props.png + props.json) | cast (8 models + pose test movement -> FBX, then read back)"""
import sys, os, json, math; D = os.path.dirname(os.path.abspath(__file__)); E1 = D + '/../01 Dhammazedi Bell/build'; sys.path[:0] = [D, E1]; sys.dont_write_bytecode = True; W = sys.argv[-1]
PICS = E1 + '/pics/'
from stage import *
if W.startswith('props'):
    import props as K, props1 as P1; from shapes import *; sc = setup(8); fl = floor(); info = {}; pics = []; only = W[6:].split(',') if ':' in W else None
    for mod, out in ((K, D + '/fbx'), (P1, E1 + '/fbx')):
        for n, f in mod.F.items():
            if only and n not in only: continue
            t = Thing(n); f(t); o = t.done(); c = [V(q) for q in o.bound_box]; lo = V([min(q[i] for q in c) for i in range(3)]); hi = V([max(q[i] for q in c) for i in range(3)]); s = hi - lo; info[n] = dict(cm=[round(q * 100) for q in s], tris=tris(o), file=('kit' if mod is K else 'episode'))
            export_static(o, out); flat = s.z < .25 * max(s.x, s.y); fl.location.z = lo.z - .002; m = (lo + hi) / 2; w = max(s.x, s.y * (.9 if flat else .6), s.z * 1.0) * 1.35; x = write(n, (m.x, m.y, 0), w * .085); look(sc, m, w, 50 if flat else 14, 0 if flat else 28, aspect=1.0)
            cam = sc.camera; x.matrix_world = Matrix.Translation(cam.location) @ cam.rotation_euler.to_matrix().to_4x4() @ Matrix.Translation((0, w * .43 * .5, -w / 2 / math.tan(math.radians(15)) * .5)) @ Matrix.Scale(.5, 4); pics.append(shot(sc, 200, 200)); bpy.data.objects.remove(o); bpy.data.objects.remove(x)
    grid(pics, 9, E1 + ('/sheet_props.png' if not only else '/_props_part.png'))
    if not only: json.dump(info, open(E1 + '/props.json', 'w'), indent=0)
    print({n: (i['cm'], i['tris']) for n, i in info.items()})
if W == 'cast':
    from export import *; from poses import Acting, POSE; from stick import CAST
    setup(8); clear = lambda: [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type in ('MESH', 'ARMATURE')]
    for w in CAST: rg, ob = export_person(w, D + '/fbx/people'); print(w, sum(len(p.vertices) - 2 for p in ob.data.polygons), 'tris', len(ob.data.materials), 'colours'); clear()
    ps = [(i * 1.0, n, dict(P2=dict(style='run'), P6=dict(yaw=-40)).get(n, {})) for i, n in enumerate(POSE)]; act = Acting('Detective', [(0, (0, 0), 0), (1, (0, 0), 0), (2, (0, -1.2), 0)], ps, [(0, 'smile'), (5, 'O'), (9, 'laugh')]); print(export_acting('Detective', [(0, 419, act)], D + '/fbx/people', 'PoseTest'))
    # planted feet must not slide while running
    a = Acting('x', [(0, (0, 0), 0), (3, (0, -4), 0)], [(0, 'P2', {})]); prev = {}; worst = 0
    for f in range(15, 75):
        M = a.solve(f / 30)
        for s in 'lr':
            p = M['foot_' + s] @ V((0, 0, .035)); z = a.low[-1 if s == 'r' else -2][2:]
            if max(z) < .003 and s in prev: worst = max(worst, abs(p.y - prev[s]))
            prev[s] = p.y if max(z) < .003 else None
            if prev[s] is None: del prev[s]
    print('largest foot slide per frame (100 cm units)', round(worst, 4)); clear(); bpy.ops.import_scene.fbx(filepath=D + '/fbx/people/PoseTest.fbx')
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.data.shape_keys: print('read back', o.name, 'shapes', len(o.data.shape_keys.key_blocks), 'size', [round(q, 3) for q in o.dimensions])
        if o.type == 'ARMATURE': bpy.context.scene.frame_set(0); h0 = (o.matrix_world @ o.pose.bones['head'].head); bpy.context.scene.frame_set(75); h1 = (o.matrix_world @ o.pose.bones['head'].head); print('bones', len(o.data.bones), 'head at 0 s', [round(q, 2) for q in h0], 'at 2.5 s', [round(q, 2) for q in h1])
