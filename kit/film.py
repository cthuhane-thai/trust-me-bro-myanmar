"""Puts shots together in Blender: people (Acting), things (Track), pictures on the screen (stamp, card), camera (Cam). All times in seconds of the film."""
import bpy, math, os; from stage import *; from poses import Acting, back, ss, rx, ry, rz; from stick import person; from shapes import Thing
EASE = dict(lin=lambda u: u, smooth=lambda u: u * u * (3 - 2 * u), out=lambda u: 1 - (1 - u) ** 3, drop=lambda u: u * u, pop=lambda u: back(u, 2.4), hold=lambda u: 0 if u < 1 else 1)
def mix(keys, t):   # keys (time, value or tuple, ease into this key)
    if t <= keys[0][0]: return keys[0][1]
    for a, b in zip(keys, keys[1:]):
        if t < b[0]: u = EASE[b[2] if len(b) > 2 else 'smooth']((t - a[0]) / (b[0] - a[0])); return tuple(x + (y - x) * u for x, y in zip(a[1], b[1])) if isinstance(a[1], tuple) else a[1] + (b[1] - a[1]) * u
    return keys[-1][1]
class Track:   # p place, r turn in degrees (x,y,z), s size; seen = (from, to)
    def __init__(s, p=(0, 0, 0), r=(0, 0, 0), s_=1., seen=None): s.p, s.r, s.s = [k if isinstance(k, list) else [(0, k)] for k in (p, r, s_)]; s.seen = seen
    def __call__(s, t):
        if s.seen and not s.seen[0] <= t < s.seen[1]: return None
        k = mix(s.s, t); k = k if isinstance(k, tuple) else (k,) * 3
        if min(k) < .003: return None
        a = mix(s.r, t); return Matrix.Translation(mix(s.p, t)) @ rz(a[2]) @ ry(a[1]) @ rx(a[0]) @ Matrix.Diagonal((*k, 1))
class Cam:   # keys (time, (aim x,y,z, width seen, pitch, yaw), ease)
    def __init__(s, *keys): s.keys = keys
    def at(s, t): x, y, z, w, p, a = mix(s.keys, t); return (x, y, z), w, p, a
def stamp(t, x, y, w, turn=-8, to=1e9, at=None): return dict(xy=(x, y), at=at, w=[(t, w * 2.6), (t + .11, w * .94, 'drop'), (t + .19, w, 'out')], turn=turn, seen=(t, to))
def card(t, w, to=1e9, x=540, y=325): return dict(xy=(x, y), at=None, w=[(t, w * .5), (t + .22, w, 'pop')], turn=0, seen=(t, to))
class Film:
    def __init__(s, pics): s.sc = setup(8); s.pics = pics; s.shots = []; s.mesh = {}; s.people = {}; s.models = {}; s.D = 4.0
    def model(s, n):
        if n not in s.mesh:   # 'Mound|8a5a34=6fae50,...' = same model in other colours
            b, *c = n.split('|'); t = Thing(n); s.models[b](t); m = dict(x.split('=') for x in c[0].split(',')) if c else {}; t.mats = [m.get(x, x) for x in t.mats]; o = t.done(); s.mesh[n] = o.data; bpy.data.objects.remove(o)
        return s.mesh[n]
    def thing(s, id_, n):
        if callable(n): return n(s, id_)
        if n.startswith('pic:'): return s.picture(id_, n[4:])   # 1 unit wide, lies flat, top to +Y
        o = bpy.data.objects.new(id_, s.model(n)); bpy.context.collection.objects.link(o); return o
    def picture(s, id_, n):
        im = bpy.data.images.load(f'{s.pics}/{n}.png', check_existing=True); m = bpy.data.materials.new('P_' + n); m.use_nodes = True; N = m.node_tree; N.nodes.clear(); a, e, b, x, o = [N.nodes.new('ShaderNode' + k) for k in ('TexImage', 'Emission', 'BsdfTransparent', 'MixShader', 'OutputMaterial')]; a.image = im; m.surface_render_method = 'BLENDED'
        for p, q in ((a.outputs[0], e.inputs[0]), (a.outputs[1], x.inputs[0]), (b.outputs[0], x.inputs[1]), (e.outputs[0], x.inputs[2]), (x.outputs[0], o.inputs[0])): N.links.new(p, q)
        r = im.size[1] / im.size[0] / 2; me = bpy.data.meshes.new(id_); me.from_pydata([(-.5, -r, 0), (.5, -r, 0), (.5, r, 0), (-.5, r, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); o = bpy.data.objects.new(id_, me); o.visible_shadow = False; bpy.context.collection.objects.link(o); return o
    def add(s, name, t0, t1, cam, men={}, things={}, pics={}):   # men id: (who, Acting) | things id: (model, Track or function) | pics id: (png, dict)
        men = {k: (w, a, *(s.people.get((k, w)) or s.people.setdefault((k, w), person(w, k + w)))) for k, (w, a) in men.items()}; s.shots.append(dict(name=name, t0=t0, t1=t1, cam=cam, men=men, things={k: (s.thing(name + k, n), f) for k, (n, f) in things.items()}, pics={k: (s.picture(name + k, n), q) for k, (n, q) in pics.items()}))
    def show(s, t):
        cur = next((h for h in s.shots if h['t0'] <= t < h['t1']), s.shots[-1]); live = set()
        for k, (w, a, rg, ob) in cur['men'].items(): 
            if getattr(a, 'seen', (-1e9, 1e9))[0] <= t < getattr(a, 'seen', (-1e9, 1e9))[1]: a.apply(rg, ob, t); live |= {rg, ob}
        aim, w, p, y = cur['cam'].at(t); look(s.sc, aim, w, p, y); C = s.sc.camera; M = Matrix.Translation(C.location) @ C.rotation_euler.to_matrix().to_4x4(); D = s.D * .1; pw = 2 * D * math.tan(C.data.angle / 2) / 1920
        for k, (o, f) in cur['things'].items():
            m = f(t)
            if m is not None: o.matrix_world = m; live.add(o)
        for i, (o, q) in enumerate(cur['pics'].values()):
            if not q['seen'][0] <= t < q['seen'][1]: continue
            x, yy = mix(q['xy'], t) if isinstance(q['xy'], list) else q['xy']
            if q['at'] is not None: v = M.inverted() @ V(q['at']); x = 540 + v.x / -v.z * D / pw; yy = 960 - v.y / -v.z * D / pw
            d = D - .0005 * i; k = d / D; o.matrix_world = M @ Matrix.Translation(((x - 540) * pw * k, (960 - yy) * pw * k, -d)) @ rz(q['turn']) @ Matrix.Scale(mix(q['w'], t) * pw * k, 4); live.add(o)
        for h in s.shots:
            for o in [q for m in h['men'].values() for q in m[2:]] + [q[0] for q in h['things'].values()] + [q[0] for q in h['pics'].values()]:
                if o.hide_render != (o not in live): o.hide_render = o.hide_viewport = o not in live
