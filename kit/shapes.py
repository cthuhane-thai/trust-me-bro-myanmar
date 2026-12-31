"""Small modelling helpers. Thing(name) collects shapes, .done() makes one object with colours C_rrggbb. 1.0 = 100 cm."""
import bpy, bmesh, math, random, os
from mathutils import Vector as V, Matrix
from toon import Char, material, hexc
class Thing(Char):
    def __init__(s, name): super().__init__(name); s.flatf = set()
    def _mark(s, n0): s.flatf |= set(range(n0, len(s.F)))
    def ball(s, p, r, m, rot=None, seg=14, rings=9): s.ell(p, r if isinstance(r, tuple) else (r, r, r), m, 'x', rot=rot, seg=seg, rings=rings, outline=False)
    def tube(s, p, r, m, seg=12, ref=None):
        p = [V(q) for q in p]; r = [r] * len(p) if not isinstance(r, (list, tuple)) else r
        if ref is None: d = p[-1] - p[0]; ref = (0, 1, 0) if abs(d.normalized().y if d.length > .01 else 0) < .5 else (1, 0, 0)
        s.sweep(p, [(q, q) for q in r], m, lambda i, q: 'x', seg=seg, ref=ref, outline=False)
    def lathe(s, prof, m, at=(0, 0, 0), seg=28, sy=1, flat=False):
        n = len(s.F); s.sweep([(at[0], at[1], at[2] + z) for r, z in prof], [(r, r * sy) for r, z in prof], m, lambda i, p: 'x', seg=seg, flat=True, outline=False); flat and s._mark(n)
    def poly(s, pts, thick, m, plane='xz', at=(0, 0, 0), rot=None, smooth=False):   # flat shape with thickness; front = -y (xz) or top = +z (xy)
        n = len(pts); f0 = len(s.F); h = thick / 2; mk = (lambda a, b, c: (a, c, b)) if plane == 'xz' else (lambda a, b, c: (a, b, c)); v = [mk(x, z, -h) for x, z in pts] + [mk(x, z, h) for x, z in pts]
        if rot: v = [rot @ V(q) for q in v]
        v = [tuple(V(q) + V(at)) for q in v]; f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]; s.add(v, f, m, 'x', outline=False); s._mark(f0)
    def box(s, c, d, m, bev=.015, rot=None):   # box with cut edges
        f0 = len(s.F); x, y, z = [q / 2 for q in d]; b = min(bev, x * .9, y * .9, z * .9); v = []; 
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1): v += [(sx * x, sy * (y - b), sz * (z - b)), (sx * (x - b), sy * y, sz * (z - b)), (sx * (x - b), sy * (y - b), sz * z)]
        bm = bmesh.new(); [bm.verts.new(q) for q in v]; bmesh.ops.convex_hull(bm, input=bm.verts); bm.verts.ensure_lookup_table(); bm.verts.index_update(); f = [tuple(q.index for q in g.verts) for g in bm.faces]; v = [tuple(q.co) for q in bm.verts]; bm.free()
        if rot: v = [rot @ V(q) for q in v]
        s.add([tuple(V(q) + V(c)) for q in v], f, m, 'x', outline=False); s._mark(f0)
    def sheet(s, fn, nu, nv, m, thick=.012, back=None):   # cloth or paper: fn(u,v)->(x,y,z)
        P = [[V(fn(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]; w = nv + 1; v = []; f = []
        for side in (0, 1):
            for i in range(nu + 1):
                for j in range(nv + 1):
                    a = P[min(i + 1, nu)][j] - P[max(i - 1, 0)][j]; b = P[i][min(j + 1, nv)] - P[i][max(j - 1, 0)]; n = a.cross(b); n = n.normalized() if n.length > 1e-9 else V((0, 0, 1)); v.append(tuple(P[i][j] + n * thick * (side - .5)))
        o = (nu + 1) * w; q = lambda i, j, k: k * o + i * w + j; m2 = []
        for i in range(nu):
            for j in range(nv): f += [(q(i, j, 1), q(i + 1, j, 1), q(i + 1, j + 1, 1), q(i, j + 1, 1)), (q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0))]; m2 += [m, back or m]
        for i in range(nu): f += [(q(i, 0, 0), q(i + 1, 0, 0), q(i + 1, 0, 1), q(i, 0, 1)), (q(i, nv, 1), q(i + 1, nv, 1), q(i + 1, nv, 0), q(i, nv, 0))]; m2 += [m, m]
        for j in range(nv): f += [(q(0, j, 1), q(0, j + 1, 1), q(0, j + 1, 0), q(0, j, 0)), (q(nu, j, 0), q(nu, j + 1, 0), q(nu, j + 1, 1), q(nu, j, 1))]; m2 += [m, m]
        b0 = len(s.V); s.V += [V(q) for q in v]; s.F += [tuple(i + b0 for i in g) for g in f]; s.M += [s.mat(x) for x in m2]; s.W += [{}] * len(v)
    def strip(s, path, width, z, m, th=.02, n=40):   # flat river or road along a curve in the xy plane, round ends
        P = smooth(path, n); L = []; R = []; w = width if callable(width) else (lambda u: width)
        for i, p in enumerate(P): d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); k = V((-d.y, d.x, 0)) * w(i / (len(P) - 1)) / 2; L.append(p + k); R.append(p - k)
        f0 = len(s.F); q = L + R[::-1]; N = len(q); t = len(P); v = [(a.x, a.y, z) for a in q] + [(a.x, a.y, z - th) for a in q]; f = [(i, i + 1, N - 2 - i, N - 1 - i) for i in range(t - 1)] + [(i, i + N, (i + 1) % N + N, (i + 1) % N) for i in range(N)]
        b0 = len(s.V); s.V += [V(a) for a in v]; s.F += [tuple(i + b0 for i in g)[::-1] if k < t - 1 else tuple(i + b0 for i in g) for k, g in enumerate(f)]; s.M += [s.mat(m)] * len(f); s.W += [{}] * len(v); s._mark(f0)
    def done(s, smooth=True):
        me = bpy.data.meshes.new(s.name); me.from_pydata([tuple(v) for v in s.V], [], s.F)
        for h in s.mats: me.materials.append(material('C_' + h, hexc(h)))
        me.polygons.foreach_set('material_index', s.M); me.polygons.foreach_set('use_smooth', [smooth and i not in s.flatf for i in range(len(s.F))]); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bm.to_mesh(me); bm.free()
        me.validate(); me.update(); o = bpy.data.objects.new(s.name, me); bpy.context.collection.objects.link(o); return o
def tris(o): return sum(len(p.vertices) - 2 for p in o.data.polygons)
def smooth(path, n=40):   # soft curve through points
    p = [V((*q, 0)) if len(q) == 2 else V(q) for q in path]; p = [p[0] * 2 - p[1]] + p + [p[-1] * 2 - p[-2]]; o = []; k = len(p) - 3
    for i in range(n + 1): u = i / n * k; j = min(int(u), k - 1); t = u - j; a, b, c, d = p[j:j + 4]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o
def circle(r, n=32, at=(0, 0), sy=1): return [(at[0] + r * math.cos(math.tau * i / n), at[1] + r * sy * math.sin(math.tau * i / n)) for i in range(n)]
def rrect(w, h, r, n=5): return [(sx * (w / 2 - r) + r * math.cos(a), sy * (h / 2 - r) + r * math.sin(a)) for (sx, sy, a0) in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in [math.radians(a0 + 90 * i / n) for i in range(n + 1)]]
def dashed(t, pts, r, m, dash=.13, gap=.08):   # pts closed line in 3D
    pts = [V(p) for p in pts]; run = 0; cur = []; step = .045; P = []
    for a, b in zip(pts, pts[1:] + pts[:1]): n = max(1, int((b - a).length / step)); P += [a.lerp(b, i / n) for i in range(n)]
    for a, b in zip(P, P[1:] + P[:1]):
        if run < dash: cur.append(a)
        elif cur: t.tube(cur, r, m, 6); cur = []
        run += (b - a).length
        if run >= dash + gap: run = 0
    if len(cur) > 1: t.tube(cur, r, m, 6)
def export_static(o, folder):
    os.makedirs(folder, exist_ok=True); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.export_scene.fbx(filepath=f'{folder}/{o.name}.fbx', use_selection=True, object_types={'MESH'}, mesh_smooth_type='FACE')
