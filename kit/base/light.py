"""Four light setups (DAWN, NIGHT, CASE, SKY), a warm pool (spot), a torch light, and pictures that can fade. Only the key sun casts shadows."""
import bpy, math, film as FM, poses as PO; from film import *; from mathutils import Vector as V, Matrix
PO.SNAP = .65; PO.back = lambda u, s=0: ss(0, 1, u); FM.EASE['pop'] = FM.EASE['smooth']   # calm: slow pose changes, nothing overshoots
_c = lambda h, k=1.: tuple(x * k for x in lin(hexc(h)))
#            sky high / at the horizon / below it, soft light, key sun (energy, height, side), fill, rim, brightness of flat pictures
SET = dict(
 DAWN=dict(top=_c('2f3a60'), hor=_c('b98877'), gnd=_c('8a7a82'), amb=_c('7480a8', .50), key=_c('ffb878', 2.3), kh=17, kz=-68, fil=_c('7f98d0', .35), rim=_c('ffd9b8', .9), pic=(.90,)),
 NIGHT=dict(top=_c('10183a'), hor=_c('3b4a80'), gnd=_c('1d2647'), amb=_c('3a4a80', .60), key=_c('a9bdff', 1.3), kh=30, kz=55, fil=_c('7088c8', .35), rim=_c('dbe6ff', 1.6), pic=(.85,)),
 CASE=dict(top=_c('241d2c'), hor=_c('463a4a'), gnd=_c('2c2534'), amb=_c('5a4f64', .60), key=_c('ffe0b4', 1.7), kh=42, kz=-35, fil=_c('8fa6d8', .25), rim=_c('a9bdf0', 1.2), pic=(.85,)),
 SKY=dict(top=_c('0e1536'), hor=_c('2a3a78'), gnd=_c('141b40'), amb=_c('4a5a98', .55), key=_c('fff0d8', 2.6), kh=28, kz=-60, fil=_c('8fa6d8', .3), rim=_c('9db4ff', 1.6), pic=(.92,)))
SET['STORM'] = dict(top=_c('151b26'), hor=_c('4a5566'), gnd=_c('252d38'), amb=_c('4a5868', .55), key=_c('b9c8dc', 1.1), kh=38, kz=50, fil=_c('7088a8', .35), rim=_c('dbe6ff', 1.3), pic=(.80,))
SET['DAY'] = dict(top=_c('3f74ad'), hor=_c('d8d2bd'), gnd=_c('a58a68'), amb=_c('8f9cc0', .62), key=_c('ffe3b4', 2.9), kh=32, kz=-52, fil=_c('9fb4e0', .4), rim=_c('fff0d8', 1.2), pic=(.95,))
SET['FARM'] = dict(top=_c('3f7fc0'), hor=_c('cfdde0'), gnd=_c('7f8a66'), amb=_c('93a6cc', .62), key=_c('fff0d0', 2.8), kh=36, kz=-50, fil=_c('9fb4e0', .4), rim=_c('fff4e0', 1.2), pic=(.95,))
SET['FLASH'] = dict(SET['STORM'], top=_c('4a5670'), hor=_c('8f9db4'), amb=_c('90a0b8', .8), key=_c('e6efff', 2.2))
SET['DUSK'] = dict(top=_c('1c2546'), hor=_c('8c6f78'), gnd=_c('3a3f5a'), amb=_c('5a6590', .55), key=_c('ffc08a', 1.9), kh=20, kz=-58, fil=_c('7f98d0', .35), rim=_c('ffe0c4', 1.3), pic=(.88,))
SET = {k: {a: (b if isinstance(b, tuple) else (float(b),)) for a, b in v.items()} for k, v in SET.items()}
class FilmS(Film):
    def __init__(s, pics):
        super().__init__(pics); N = s.sc.world.node_tree; N.nodes.clear(); n = lambda k: N.nodes.new('ShaderNode' + k); L = N.links.new
        tc, sx, lp, o, bg = n('TexCoord'), n('SeparateXYZ'), n('LightPath'), n('OutputWorld'), n('Background'); L(tc.outputs['Generated'], sx.inputs[0]); s.col = {}
        def mixc(f, a, b):
            m = n('MixRGB'); L(f, m.inputs[0]); [L(q, m.inputs[i]) if not isinstance(q, str) else s.col.__setitem__(q, m.inputs[i]) for i, q in ((1, a), (2, b))]; return m.outputs[0]
        def rng(a, b): m = n('MapRange'); m.interpolation_type = 'SMOOTHSTEP'; m.inputs[1].default_value, m.inputs[2].default_value = a, b; L(sx.outputs[2], m.inputs[0]); return m.outputs[0]
        L(mixc(lp.outputs[0], 'amb', mixc(rng(-.22, 0), 'gnd', mixc(rng(.0, .42), 'hor', 'top'))), bg.inputs[0]); L(bg.outputs[0], o.inputs[0])
        s.key, s.fil = bpy.data.objects['Sun'], bpy.data.objects['Fill']; s.key.data.angle = .12
        def light(name, kind): l = bpy.data.lights.new(name, kind); l.use_shadow = False; q = bpy.data.objects.new(name, l); q.rotation_mode = 'QUATERNION'; bpy.context.collection.objects.link(q); return q
        s.rim = light('Rim', 'SUN'); s.rim.rotation_mode = 'XYZ'; s.rim.rotation_euler = (math.radians(-52), 0, math.radians(18)); s.pool = light('Pool', 'SPOT'); s.torch = light('TorchL', 'SPOT')
        for q in (s.pool, s.torch): q.data.spot_blend = 1.; q.data.shadow_soft_size = .3
    def picture(s, id_, n):
        o = super().picture(id_, n); N = o.data.materials[0].node_tree; g = lambda k: next(q for q in N.nodes if q.bl_idname == 'ShaderNode' + k); im, em, mx = g('TexImage'), g('Emission'), g('MixShader'); i = N.nodes.new('ShaderNodeObjectInfo'); m = N.nodes.new('ShaderNodeMixRGB'); m.blend_type = 'MULTIPLY'; m.inputs[0].default_value = 1; a = N.nodes.new('ShaderNodeMath'); a.operation = 'MULTIPLY'
        N.links.new(im.outputs[0], m.inputs[1]); N.links.new(i.outputs['Color'], m.inputs[2]); N.links.new(m.outputs[0], em.inputs[0]); N.links.new(im.outputs[1], a.inputs[0]); N.links.new(i.outputs['Alpha'], a.inputs[1]); N.links.new(a.outputs[0], mx.inputs[0]); o['pic'] = 1; return o
    def lights(s, cur, t):
        K = cur['light']; q = {a: mix([(k[0], SET[k[1]][a]) for k in K], t) for a in SET['DAWN']}
        for a in ('top', 'hor', 'gnd', 'amb'): s.col[a].default_value = (*q[a], 1)
        for o, a in ((s.key, 'key'), (s.fil, 'fil'), (s.rim, 'rim')): e = max(q[a]); o.data.energy = e; o.data.color = [x / e for x in q[a]]
        s.key.rotation_euler = (math.radians(90 - q['kh'][0]), 0, math.radians(q['kz'][0])); s.fil.rotation_euler = (math.radians(62), 0, math.radians(35))
        for o, f in ((s.pool, cur['spot']), (s.torch, cur['torch'])):   # (from, to, half width at the target, strength, colour)
            f = f(t) if callable(f) else f; o.hide_render = f is None
            if f: a, b, r, k, *c = f; d = V(b) - V(a); o.location = a; o.rotation_quaternion = d.to_track_quat('-Z', 'Y'); o.data.spot_size = min(3., 2 * math.atan(r / d.length)); o.data.energy = k * d.length ** 2 * 40; o.data.color = _c(c[0] if c else 'ffd39a')
        return q['pic'][0]
    def show(s, t):
        cur = next((h for h in s.shots if h['t0'] <= t < h['t1']), s.shots[-1]); live = set(); br = s.lights(cur, t)
        for k, (w, a, rg, ob) in cur['men'].items():
            if getattr(a, 'seen', (-1e9, 1e9))[0] <= t < getattr(a, 'seen', (-1e9, 1e9))[1]: a.apply(rg, ob, t); live |= {rg, ob}
        aim, w, p, y = cur['cam'].at(t); look(s.sc, aim, w, p, y); C = s.sc.camera; M = Matrix.Translation(C.location) @ C.rotation_euler.to_matrix().to_4x4(); D = s.D * .1; pw = 2 * D * math.tan(C.data.angle / 2) / 1920
        for k, (o, f) in cur['things'].items():
            m = f(t); al = 1.
            if isinstance(m, tuple): m, al = m
            if m is None or al < .004: continue
            o.matrix_world = m; live.add(o)
            if o.get('pic'): o.color = (br, br, br, al)
        for i, (o, q) in enumerate(cur['pics'].values()):
            if not q['seen'][0] <= t < q['seen'][1]: continue
            al = q['a'](t) if 'a' in q else 1.
            if al < .004: continue
            x, yy = mix(q['xy'], t) if isinstance(q['xy'], list) else q['xy']; d = D - .0005 * i; k = d / D; ww = mix(q['w'], t) if isinstance(q['w'], list) else q['w']
            o.matrix_world = M @ Matrix.Translation(((x - 540) * pw * k, (960 - yy) * pw * k, -d)) @ rz(q['turn']) @ Matrix.Scale(ww * pw * k, 4); o.color = (1, 1, 1, al); live.add(o)
        for h in s.shots:
            for o in [q for m in h['men'].values() for q in m[2:]] + [q[0] for q in h['things'].values()] + [q[0] for q in h['pics'].values()]:
                if o.hide_render != (o not in live): o.hide_render = o.hide_viewport = o not in live
