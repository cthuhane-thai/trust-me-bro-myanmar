"""Short words for writing shots. Everything is placed on the table around 0,0; a person is 1.0 tall. t0,t1 = the shot; W(row,'word') = when a word is said."""
import sys, os, random, json; D = os.path.dirname(os.path.abspath(__file__)); K_ = D + '/../../kit'; sys.path[:0] = [K_, D]; sys.dont_write_bytecode = True
from film import *; from hold import *; from poses import deadpan, FACES; import story1 as S, props as KP, props1 as EP
from light import *; F = FilmS(D + '/pics'); F.models = {**KP.F, **EP.F}; W, WE, st, en = S.word, S.word_end, S.start, S.end; SFX = []; HITS = {}; MAKERS = {}
for n in ('Table', 'Map'): F.thing(n, n)
TR = Matrix.Translation; SC = lambda k: Matrix.Scale(k, 4); UP = rx(90)
def shot(name):
    def deco(f): MAKERS[name] = f; return f
    return deco
def sfx(n, t, g=1.): SFX.append((round(t, 3), n, g))
def hit(name, *t): HITS.setdefault(name, []).extend(t)   # punchlines: music stops just before; also the check pictures
CORNER = (3.25, -5.25, 0)
def put(name, cam, men={}, things={}, pics={}, light='CASE', spot=None, torch=None, corner=True, vig=1.):
    t0, t1 = S.span(name); th = dict(things); pc = {'VIG': ('VIG', dict(xy=(540, 960), at=None, w=1100, turn=0, seen=(-1e9, 1e9), a=lambda t: vig)), 'WM': ('WMARK', dict(xy=(168, 1478), at=None, w=250, turn=0, seen=(-1e9, 1e9), a=lambda t: .78)), **pics}   # WM = the page watermark, whole film
    if corner: th['corner'] = ('MapCorner', at(*CORNER))
    for n in range(S.SHOT[name][0], S.SHOT[name][1] + 1):
        P = S.parts(n)
        for k, (a, b, tx) in enumerate(P):
            p = f'SUB{n}_{k}'; q0, q1 = max(t0, a - .04), min(t1, P[k + 1][0] - .04 if k + 1 < len(P) else min(b + .3, min([S.start(q) for q in S.ROW if q > n] or [1e9]) - .04))
            if q1 - q0 > .05 and b > t0: pc[p] = (p, dict(xy=(540, 1668), at=None, w=[(0, size(p))], turn=0, seen=(q0, q1)))
    F.add(name, t0, t1, Cam(*cam), men, th, pc); F.shots[-1].update(light=light if isinstance(light, list) else [(0, light)], spot=spot, torch=torch)
_sz = {}
def size(p):
    if p not in _sz: im = bpy.data.images.load(f'{D}/pics/{p}.png', check_existing=True); _sz[p] = im.size[0]
    return _sz[p]
def at(x, y, z=0, s=1., r=(0, 0, 0), seen=None): return Track((x, y, z), r, s, seen)
def pop(t, p, s=1., r=(0, 0, 0), to=1e9, d=.16): return Track(p, r, [(t, .01 if not isinstance(s, tuple) else (.01,) * 3), (t + d, s, 'pop')], (t, to))
def vis(f, a=-1e9, b=1e9): return lambda t: f(t) if a <= t < b else None
class Act2(Acting):   # xf(t) = moves the whole person (lying down, thrown); tw(t) = time warp (freeze)
    xf = tw = None
    def solve(s, t):
        t = s.tw(t) if s.tw else t; M = super().solve(t); X = s.xf(t) if s.xf else None
        if X is not None: M = {k: X @ m for k, m in M.items()}; s.hand = {k: X @ m for k, m in s.hand.items()}; s.head = X @ s.head; s.root = X @ s.root
        return M
    def face(s, t): return super().face(s.tw(t) if s.tw else t)
def act(who, pos, yaw, poses, face='rest', **k):   # pos (x,y) or a path [(t,(x,y),yaw)]
    return who, Act2(who, pos if isinstance(pos, list) else [(0, pos, yaw)], [(0, p, {}) if isinstance(p, str) else p for p in (poses if isinstance(poses, list) else [poses])], face if isinstance(face, list) else [(0, face)], blinks=k.pop('blinks', True), **k)
def hand(a, name, side='r', s=1., a0=-1e9, b0=1e9):   # a = result of act()
    def f(t):
        if not a0 <= t < b0: return None
        a[1].solve(t); return held(a[1], name, side, s)
    return f
def on(a, bone, M, a0=-1e9, b0=1e9): return lambda t: a[1].solve(t)[bone] @ M if a0 <= t < b0 else None
medal = lambda a, **k: on(a, 'chest', TR((0, -.085, .585)) @ SC(.42), **k)
def crd(p, t, to=1e9, y=None):   # at most 960 wide and 235 high
    w = min(960, size(p) * 1.18); im = bpy.data.images[p + '.png']; h = w * im.size[1] / im.size[0]; w *= min(1, 235 / h); return (p, card(t, w, to, y=y or (335 if h > 180 else 315)))
def stp(p, t, at_=None, w=560, turn=-9, xy=(540, 700), to=1e9): sfx('stamp', t + .1); return (p, stamp(t, *xy, w, turn, to, at_))
def bub(p, t, at_, w=560, to=1e9): return (p, dict(xy=(0, 0), at=at_, w=[(t, w * .2), (t + .2, w, 'pop')], turn=0, seen=(t, to)))
def scr(p, xy, w, a=-1e9, b=1e9, turn=0): return (p, dict(xy=xy, at=None, w=w if isinstance(w, list) else [(0, w)], turn=turn, seen=(a, b)))
def fly(p, v, t, g=6., floor=.02, spin=300, s=1., life=9):   # thrown piece
    def f(x):
        u = x - t
        if not 0 <= u < life: return None
        q = V(p) + V(v) * u + V((0, 0, -.5 * g * u * u)); a = spin * u
        if q.z < floor: q.z = floor; a = 0
        return TR(q) @ rz(a) @ rx(a * .7) @ SC(s)
    return f
def confetti(t, p, n=36, up=2.6, wide=1.5, seed=1, s=1., g=3.2): r = random.Random(seed); return {f'cf{seed}_{i}': (f'Confetti{i % 5 + 1}', fly(p, (r.uniform(-wide, wide), r.uniform(-wide, wide) * .6, r.uniform(.4, 1) * up), t, g, .02, r.uniform(200, 700), s * r.uniform(.7, 1.1))) for i in range(n)}
def splash(t, p, n=10, seed=1, s=.6, col='6bb6ea', up=2.0): r = random.Random(seed + int(t * 100)); return {f'sp{seed}_{t:.2f}_{i}': ('Dot|fffdf5=' + col, fly(p, (r.uniform(-.8, .8), r.uniform(-.5, .5), r.uniform(.5, 1) * up), t, 7, -.3, 0, s * r.uniform(.5, 1.1), .8)) for i in range(n)}
def ripple(t, p, k=1.2, d=1.1): return ('Ripple', Track((p[0], p[1], .034), (0, 0, 0), [(t, (.05, .05, .3)), (t + d, (k, k, .06), 'out')], (t, t + d)))
def book(M, o, s=1., cover='1f7a80', key='bk'):   # M(t) = spine lying flat; o(t) 0 closed .. 1 open
    c = f'BookHalf|1f7a80={cover}'; return {key + 'l': (c, lambda t: (lambda m: m and m @ SC(s) @ rz(180) if m is None else m @ SC(s) @ rz(180))(M(t))), key + 'r': (c, lambda t: (lambda m: None if m is None else m @ SC(s) @ TR((0, 0, .09 * (1 - o(t)))) @ ry(-180 * (1 - o(t))))(M(t)))}
def frozen(who, pose, o={}, face='O', t=1., col=None):   # still copy of a person, for crowds
    key = f'still_{who}_{pose}_{col}_{sorted(o)}'
    if key not in F.mesh:
        rg, ob = person(who); a = Acting(who, poses=[(0, pose, o)], face=[(0, face)], blinks=False); a.apply(rg, ob, t); bpy.context.view_layer.update(); g = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(g)); F.mesh[key] = me
        if col: base = 'C_' + __import__('stick').CAST[who][0]; [me.materials.__setitem__(i, material('C_' + col, hexc(col))) for i, m in enumerate(me.materials) if m.name == base]
        bpy.data.objects.remove(ob); bpy.data.objects.remove(rg)
    def mk(f, id_): o = bpy.data.objects.new(id_, F.mesh[key]); bpy.context.collection.objects.link(o); return o
    return mk
def build(names):
    for n in names: random.seed(n); MAKERS[n]()
def rope(p, q, a=-1e9, b=1e9, th=1.):   # rope between two moving points
    def f(t):
        if not a <= t < b: return None
        A, B = V(p(t) if callable(p) else p), V(q(t) if callable(q) else q); d = B - A; return TR(A) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4() @ Matrix.Diagonal((max(d.length, .001), th, th, 1))
    return ('Rope', f)
def raft(M, gap=lambda t: 0):   # two halves; gap opens them
    def half(m): return lambda t: (lambda q: None if q is None else q @ TR((m * gap(t), 0, 0)) @ ry(m * gap(t) * 25))(M(t))
    return dict(rl=('RaftL', half(-1)), rr=('RaftR', half(1)))
import re, inspect
def tint(n, *cols):   # the same model with every colour replaced
    if n not in _tn:
        t = KP.__dict__['Thing']('x'); F.models[n](t); _tn[n] = list(dict.fromkeys(t.mats))
    return n + '|' + ','.join(f'{c}={cols[i % len(cols)]}' for i, c in enumerate(_tn[n]))
_tn = {}
def tray(a, key, up=True, a0=-1e9, b0=1e9, s=1., n=5):   # tray (tan plate) with golden snacks, over the head or in front
    B = TR((0, -.06, 1.085) if up else (0, -.30, .635)) @ SC(s); d = {key: ('Plate|8f9aa5=d9b27a,4a525b=c79a5c', on(a, 'chest', B @ SC(.95), a0, b0))}
    for i in range(n): d[f'{key}{i}'] = (tint('Mud', 'e8a33a', 'f3c266'), on(a, 'chest', B @ TR((-.21 + .105 * i, .03 * (-1) ** i, .035)) @ rz(40 * i) @ SC(.34), a0, b0))
    return d
def pile(p, t0=-1e9, s=1., mud=True, plate=False):   # the detective's "found" things
    d = dict(pr=('Remote', at(p[0], p[1], .01, s, (0, 0, 35))))
    if mud: d['pm'] = ('Mud', at(p[0] + .22 * s, p[1] - .08 * s, .0, .7 * s))
    if plate: d['pp'] = ('Plate', at(p[0] - .05 * s, p[1] + .24 * s, .04 * s, s * .9, (24, 0, 12)))
    return d
def vis_man(m, a=-1e9, b=1e9): m[1].seen = (a, b); return m

# ---- episode 2
import stick; from poses import P, POSE
stick.CAST.update(SpaceMan=('dfe4ea', 'mask'), Official=('56697c', 'cap'), Alien=('5fb04a', None), Tracker=('4d6a94', 'glasses')); stick.DARKLINES += ('SpaceMan',)
stick.CAST.update(Crush=('a54fc4', stick.CAST['Crush'][1]), Host=('d3342a', None), Aunt=('d6348f', 'aunt'), Borrower=('ef7f22', 'straw'), Landlord=('6d8a2a', 'visor'), Uncle=('2a8f86', 'uncle'), Official=('6f8aa3', 'cap'), Boss=('566a92', 'bossT'), Historian=('8a7fc0', stick.CAST['Historian'][1]), TheoryFan=('b07ad0', stick.CAST['TheoryFan'][1]), FriendA=('2f8fd6', None), FriendB=('8e5bd0', None), Viewer=('4d6a94', None))
def d_uncle(c):   # flat cap and a big grey moustache
    from stick import HEAD, ball; stick.d_cap(c); [ball(c, c.proj(m * .026, -.026, .010), (.030, .014, .013), '5b4636', 'head', seg=14, rings=8) for m in (-1, 1)]
def d_aunt(c):   # apron and a high bun
    from stick import HEAD, ball; stick.d_apron(c); ball(c, (0, .03, HEAD + .145), (.062, .058, .052), '3a1226', 'head'); ball(c, (.05, -.01, HEAD + .135), .016, 'ffe08a', 'head')
def d_bossT(c):   # hat, shirt front and red tie
    stick.d_hat(c, '14161b'); z0, z1 = stick.SH - .02, stick.HIP + .06
    from shapes import Thing
    v = lambda pts, y: [(x, -.0505 - y, z) for x, z in pts]; q = lambda P, k, y: c.add(v(P, y) + v(P, y + .008), [tuple(range(len(P)))[::1], tuple(range(len(P), 2 * len(P)))] + [(i, (i + 1) % len(P), (i + 1) % len(P) + len(P), i + len(P)) for i in range(len(P))], k, 'chest', outline=False)
    q([(-.036, z0), (.036, z0), (0, z0 - .15)], 'fffdf5', .002); q([(-.016, z0), (.016, z0), (.010, z0 - .03), (.020, z0 - .15), (0, z0 - .18), (-.020, z0 - .15), (-.010, z0 - .03)], 'e01b24', .010)
stick.DRESS.update(uncle=d_uncle, aunt=d_aunt, bossT=d_bossT)
def add_(a, **k): a[1].__dict__.update(k); return a
def SIT(t, high=.24, arms=0, leg=.22, slump=0):   # sits on something `high` tall; feet in front
    b = math.sin(t * 2.2) * .003; d = P(hz=HIP_ - high - .035 + b * .5, lean=-4 + 16 * slump, pitch=2 + 18 * slump, fr=(-.07, -leg, 0), fl=(.07, -leg, 0), kr=(-.25, -1, .5), kl=(.25, -1, .5), hr=(-.115, -.13, .43), hl=(.115, -.13, .43), dr=(.1, -1, -.3), dl=(-.1, -1, -.3), nr=(0, 0, -1), nl=(0, 0, -1))
    if arms: d.update(FOLD)
    return d
def WEIGH(t): w = math.sin(t * 5.2); return P(lean=2, tilt=9 * w, hr=(-.20, -.20, .60 + .07 * w), hl=(.20, -.20, .60 - .07 * w), dr=(-.3, -1, .15), dl=(.3, -1, .15), nr=(0, 0, 1), nl=(0, 0, 1), er=(-.6, .4, -1), el=(.6, .4, -1))   # yes or no, one in each hand
HIP_ = stick.HIP; V_ = V
FOLD = dict(hr=V((.062, -.135, .605)), hl=V((-.062, -.115, .565)), dr=V((1, -.1, .15)), dl=V((-1, -.1, .1)), nr=V((0, 1, 0)), nl=V((0, 1, 0)), er=V((-1, -.4, -.5)), el=V((1, -.4, -.5)))
SIP = dict(hr=(-.05, -.215, .765), dr=(.35, -.6, .5), nr=(1, 0, 0), er=(-1, .1, -.7)); CUPH = dict(hr=(-.11, -.24, .60), dr=(.1, -1, .1), nr=(1, 0, 0), er=(-1, .2, -.7)); PHONEF = dict(SHOW, hr=(-.17, -.25, .74), dr=(0, -.15, 1), nr=(0, -1, 0))   # phone screen to the camera
def lay(x, y, z, head=-1, roll=0): return lambda t: TR((x, y, z)) @ ry(90 * head) @ rz(roll)   # lies on the side, face to the camera; x,y = feet; head -1 = head to the left
def grip(a, side='r', off=(0, 0, 0), s=1., a0=-1e9, b0=1e9, r=None):   # upright thing at the hand
    def f(t):
        if not a0 <= t < b0: return None
        a[1].solve(t); return TR(a[1].hand[side].translation) @ rz(a[1].place(a[1].tw(t) if a[1].tw else t)[1]) @ TR(off) @ (r or Matrix()) @ SC(s)
    return f
def screen(ph, pic, a=-1e9, b=1e9): return ('pic:' + pic, lambda t: (lambda m: None if m is None else m @ TR((0, -.0165, .178)) @ UP @ SC(.156))(ph(t)) if a <= t < b else None)   # picture on the phone
def stand(p, s=1., a=-1e9, b=1e9, rz_=0, tilt=0): return vis(lambda t: TR(p(t) if callable(p) else p) @ rz(rz_) @ rx(90 - tilt) @ SC(s(t) if callable(s) else s), a, b)   # picture that stands and looks to the camera
def cup(a, key, side='r', a0=-1e9, b0=1e9, tea=True):
    d = {key: ('Cup', grip(a, side, (0, -.02, -.02), .95, a0, b0))}
    if tea: d[key + 't'] = ('Tea', grip(a, side, (0, -.02, .042), .95, a0, tea if tea is not True else b0))
    return d
def parcel(M, key='pc'):   # box 28 x 24 x 22 with string; M = middle of the bottom
    q = lambda X: lambda t: (lambda m: None if m is None else m @ X)(M(t)); D3 = lambda *k: Matrix.Diagonal((*k, 1)); return {key: ('Block|b97f45=c99a63', q(D3(.28, .24, .22))), key + 'a': ('Block|b97f45=8a5a34', q(TR((0, 0, -.002)) @ D3(.035, .246, .226))), key + 'b': ('Block|b97f45=8a5a34', q(TR((0, 0, -.002)) @ D3(.286, .035, .226)))}
def rocket(M, key='rk', gap=lambda t: (0, 0, 0), nose=lambda t: 0, glow=None, parts='ABCN'):   # gap(t) = lift of piece 2, 3, nose
    G = lambda f: lambda t: (lambda m: None if m is None else m @ f(t))(M(t)); d = {}
    if 'A' in parts: d[key + 'A'] = ('RkA', G(lambda t: Matrix()))
    if 'B' in parts:
        fb = G(lambda t: TR((0, 0, 1.2 + gap(t)[0]))); d[key + 'B'] = ('RkB', fb if glow is None else lambda t: None if glow(t) else fb(t))
        if glow: d[key + 'Bg'] = ('RkB|f4f2ec=ffcf43,c3c9d0=f0a020', lambda t: fb(t) if glow(t) else None)
    if 'C' in parts: d[key + 'C'] = ('RkC', G(lambda t: TR((0, 0, 1.9 + gap(t)[0] + gap(t)[1]))))
    if 'N' in parts:
        for m in (1, -1): d[f'{key}N{m}'] = ('RkNose', G(lambda t, m=m: TR((0, 0, 2.32 + sum(gap(t)))) @ TR((m * .2, 0, 0)) @ ry(m * nose(t)) @ TR((-m * .2, 0, 0)) @ rz(0 if m > 0 else 180)))
    return d
def sat(M, key='st', open_=lambda t: 1, wave=lambda t: 0):
    G = lambda f: lambda t: (lambda m: None if m is None else m @ f(t))(M(t)); k = lambda t: Matrix.Diagonal((max(.02, open_(t)), 1, 1, 1)); return {key: ('SatBody', M), key + 'r': ('SatPanel', G(lambda t: TR((.15, 0, 0)) @ ry(-wave(t)) @ k(t))), key + 'l': ('SatPanel', G(lambda t: TR((-.15, 0, 0)) @ ry(180) @ k(t)))}
def station(M, key='ss', face=0, flap=lambda t: 0):   # white tube with two wings; M as Tube. face: 1 = eyes and grin on the middle, looking to -Y when M stands the tube upright
    G = lambda f: lambda t: (lambda m: None if m is None else m @ f(t))(M(t)); d = {key: ('Tube|a7b2bd=f4f2ec,85919d=c3c9d0,343b44=5d6a76', M), key + 'w1': ('Panel', G(lambda t: TR((.15, 0, .29)) @ ry(-90 + flap(t)))), key + 'w2': ('Panel', G(lambda t: TR((.15, 0, -.29)) @ ry(90 - flap(t))))}
    return d
def eyes2(P, key='ey', s=2., gap=.13, a=-1e9, b=1e9, look=lambda t: 0):   # P(t) = matrix between the eyes, looks to -Y
    return {f'{key}{m}': ('EyeBall', vis(lambda t, m=m: (lambda q: None if q is None else q @ TR((m * gap, 0, 0)) @ rz(look(t)) @ SC(s))(P(t)), a, b)) for m in (-1, 1)}
def bed(x, y, key='bd', G=lambda t: Matrix(), pil=None, cov=lambda t: 0., cove=None):   # 120 long, head to the left at x-.6; mattress top z=.36. cov = how far the blanket goes over the head
    g = lambda M: lambda t: G(t) @ M; B = lambda c, d, col: ('Block|b97f45=' + col, g(TR((x + c[0], y + c[1], c[2])) @ Matrix.Diagonal((*d, 1))))
    d = {key + 'f': B((0, 0, .10), (1.34, .62, .13), 'b97f45'), key + 'm': B((0, 0, .22), (1.28, .58, .14), 'fff6e6'), key + 'h': B((-.68, 0, 0), (.07, .66, .78), '9b6a3c'), key + 't': B((.68, 0, 0), (.07, .66, .46), '9b6a3c'), key + 'p': ('Pillow', pil or g(TR((x - .46, y, .385)) @ rz(90) @ SC(.95)))}
    d[key + 'b'] = ('Blanket', cove or (lambda t: G(t) @ TR((x - .27 - cov(t), y, .355)) @ Matrix.Diagonal((.90 + cov(t), .60, .30, 1)))); return d
def sleeper(x, y, G=lambda t: Matrix()): return lambda t: G(t) @ lay(x + .53, y - .05, .50)(t)
def house(x, y, s=1., key='ho', door='1f3a7a', op=lambda t: 0, hole=0, wall=None, a=-1e9, b=1e9):   # op = door angle; hole = time it appears
    M = TR((x, y, 0)) @ SC(s); n = 'ToyHouse' + (f'|f2dfb6={wall[0]},e6d1a4={wall[1]}' if wall else ''); d = {key: (n, vis(lambda t: M, a, b)), key + 'd': (f'Door|1f3a7a={door},2c4d99={door}', vis(lambda t: M @ TR((-.275, -.70, 0)) @ rz(-op(t)), a, b))}
    if hole is not None and hole: d[key + 'o'] = ('Hole|8a5a34=7c3524,3b2414=1b100a', vis(lambda t: M @ TR(EP.HOLE) @ rx(EP.ROOFA) @ TR((0, 0, .035)) @ SC(.44 * mix([(hole, .3), (hole + .12, 1, 'pop')], t)), max(a, hole), b))
    return d
def seq_(a, b, n): return [a + (b - a) * i / max(1, n - 1) for i in range(n)]
def bounce(t, K):   # K = [(time, x)...] landings; height between them h
    for (a, xa, *_), (b, xb, h) in zip(K, K[1:]):
        if a <= t < b: u = (t - a) / (b - a); return xa + (xb - xa) * u, h * 4 * u * (1 - u)
    return (K[0][1], 0) if t < K[0][0] else (K[-1][1], 0)
def dust(t, p, n=10, s=1., col='cbb893', up=.7): r = random.Random(int(t * 50)); return {f'du{t:.2f}_{i}': ('Dot|fffdf5=' + col, (lambda q, v, k: lambda x: None if not t <= x < t + .7 else TR((q[0] + v[0] * (x - t), q[1] + v[1] * (x - t), q[2] + v[2] * (x - t))) @ SC(k * (1 - ((x - t) / .7) ** 2)))((p[0], p[1], p[2] if len(p) > 2 else .05), (r.uniform(-1, 1) * s, r.uniform(-.6, .1) * s, r.uniform(.1, up) * s), r.uniform(1., 2.6) * s)) for i in range(n)}
def eyes_on(a, key='al'):   # two eye stalks for the alien
    H = lambda t: a[1].solve(t)['head']; d = {}
    for m in (-1, 1): X = TR((m * .055, 0, .975)) @ ry(m * 16); d[f'{key}s{m}'] = ('EyeStalk|fff6e6=3f7d30', (lambda X: lambda t: H(t) @ X @ rx(-90) @ Matrix.Diagonal((1, .15, 1, 1)))(X)); d[f'{key}b{m}'] = ('EyeBall', (lambda X: lambda t: H(t) @ X @ TR((0, 0, .16)) @ SC(.85))(X))
    return d
def seen_all(d, a, b): return {k: (n, vis(f, a, b)) for k, (n, f) in d.items()}

# ---- the new cast's things
def lie(x, y, s=1., yaw=0, roll=0): return TR((x, y, .30 * s)) @ rz(yaw) @ rx(roll) @ SC(s)
GIVE = dict(hr=(-.05, -.30, .63), dr=(0, -1, .05), nr=(0, 0, 1), er=(-1, .2, -.6)); GIVEL = left(GIVE)                       # empty palm out: pay me
SELF = dict(hr=(-.235, -.20, .93), dr=(-.05, -.25, 1), nr=(.1, 1, 0), er=(-1, .2, -.5))   # phone held up to film himself
FILM = dict(hr=(-.05, -.27, .88), hl=(.05, -.27, .86), dr=(.2, -.2, 1), dl=(-.2, -.2, 1), nr=(0, 1, 0), nl=(0, 1, 0))
BEG = dict(m_smile=1, brow_sad=1, wide=1.1, still=1); SWEET = dict(m_smile=1, brow_up=.7, wide=.4); GREED = dict(m_smile=1, brow_angry=.8, wide=.5)
def Dg(*k): return Matrix.Diagonal((*k, 1))
def gate(M, X): return lambda t: (lambda m: None if m is None else m @ X)(M(t))
def ph_(a, key='ph', side='r', s=1.05, pic=None, a0=-1e9, b0=1e9):
    M = hand(a, 'Phone', side, s, a0, b0); d = {key: ('Phone', M)}
    if pic: d[key + 's'] = screen(M, pic)
    return d
def sign(a, key='sg', side='r', s=.55, a0=-1e9, b0=1e9, h=.34):   # the "tomorrow" sign in a raised hand
    k = lambda X: lambda t: (lambda m: None if m is None else m @ X)(grip(a, side, (0, 0, 0), 1., a0, b0)(t)); q = lambda t: a[1].size
    return {key: ('pic:TMR', lambda t: (lambda m: None if m is None else TR(m.translation + V((0, -.03, h * q(t)))) @ UP @ SC(s * q(t)))(k(Matrix())(t))), key + 'p': ('Block|b97f45=8a5a34', lambda t: (lambda m: None if m is None else TR(m.translation + V((0, 0, -.06 * q(t)))) @ Dg(.03 * q(t), .03 * q(t), h * q(t) + .02))(k(Matrix())(t)))}
def shades(a, key='su', a0=-1e9, b0=1e9): return {key: ('pic:SUNG', on(a, 'head', TR((0, -.150, .885)) @ UP @ SC(.215), a0, b0))}
def paper(M, L, key='pp', w=.5, head=True):   # rent paper: M = top edge, runs to local -Y, front = local +Z
    g = lambda X: lambda t: (lambda m: None if m is None or L(t) < .02 else m @ X(t))(M(t)); d = {key: ('ScrollStrip', g(lambda t: Dg(w / .8, L(t), 1))), key + 'r': ('ScrollRoll', g(lambda t: TR((0, -L(t), 0)) @ Dg(w / .8, .55, .55)))}
    if head: d[key + 'h'] = ('pic:RENT', g(lambda t: TR((0, -.10, .022)) @ SC(w * .86 * min(1, L(t) / .2))))
    for i in range(9): d[f'{key}l{i}'] = ('pic:SCRIB', (lambda i: lambda t: None if L(t) < .22 + (i + 1) * .56 * w / .5 else g(lambda t: TR((0, -.20 - (i + .5) * .56 * w / .5, .020)) @ SC(w * .70))(t))(i))
    return d
def coinstack(M, n=6, key='cs'): return {f'{key}{i}': ('Coin', gate(M, TR((0, 0, .022 * i)) @ rx(90))) for i in range(n)}
def scales(cx, cy, k, tilt=lambda t: 0, z=lambda t: 0, key='gs'):   # giant scale; returns things and pan(m)(t) = middle of the plate
    B = lambda t: TR((cx, cy, z(t) + 3.5 * k)) @ ry(tilt(t)) @ SC(k); A = lambda m: lambda t: TR(B(t) @ V((m * 1.45, -.06, 0))); pan = lambda m: lambda t: A(m)(t) @ TR((0, 0, -2.75 * k))
    return {key + 'p': ('ScalePost', lambda t: TR((cx, cy + .10, z(t))) @ SC(k)), key + 'b': ('ScaleBeam', B), key + '1': ('ScalePan', lambda t: A(1)(t) @ SC(k)), key + '2': ('ScalePan', lambda t: A(-1)(t) @ SC(k))}, pan
def dial(M, key='dl', ang=lambda t: 0, s=1.):   # shop scale with its needle
    return {key: ('ShopScale', gate(M, SC(s))), key + 'n': ('Needle', lambda t: (lambda m: None if m is None else m @ SC(s) @ TR((0, -.142, .19)) @ ry(ang(t)))(M(t)))}
def hearts(t, n, x=880, y0=1250, dt=.22, to=1e9, seed=1): r = random.Random(seed); return {f'hh{seed}_{i}': ('HEART', dict(xy=[(t + dt * i, (x + r.uniform(-30, 30), y0)), (t + dt * i + 1.5, (x + r.uniform(-120, 60), y0 - 560), 'out')], at=None, w=[(t + dt * i, 20), (t + dt * i + .2, r.uniform(80, 130), 'pop')], turn=r.uniform(-18, 18), seen=(t + dt * i, min(to, t + dt * i + 1.5)))) for i in range(n)}
def live(t, to=1e9, w=880, d=.18): return ('LIVE', dict(xy=(540, 850), at=None, w=[(t, w * 1.5), (t + d, w, 'out')], turn=0, seen=(t, to)))
def puff(p, t, n=18, s=1.8, col='e6d1a4', seed=3, life=1.6): r = random.Random(seed); return {f'pf{t:.2f}_{i}': ('Dot|fffdf5=' + col, (lambda q, k: lambda x: None if x < t else TR(V(p) + V(q) * (1 - math.exp(-7 * (x - t)))) @ SC(k * min(1, (x - t) / .08) * max(0, 1 - ((x - t) / life) ** 3) + .001))((r.uniform(-.34, .34) * s / 1.8, r.uniform(-.2, .1), r.uniform(-.1, .75) * s / 1.8), r.uniform(1.8, 3.4) * s / 1.8)) for i in range(n)}

def smoke(p, key='sm', n=7, s=1., a=-1e9, b=1e9, col='c9c4ba'):   # endless soft smoke
    r = random.Random(key); return {f'{key}{i}': ('Dot|fffdf5=' + col, (lambda o, dx: lambda t: (lambda u, q: TR(q + V((dx * u + .05 * math.sin(u * 5 + o * 9), 0, .9 * u * s))) @ SC(3.0 * s * math.sin(math.pi * u) + .01))(((t * .5 + o) % 1), V(p(t) if callable(p) else p)) if a <= t < b else None)(i / n, r.uniform(-.3, .3) * s)) for i in range(n)}
def jet(p, key='jt', n=22, v=(-.9, -.5, 1.0), a=-1e9, b=1e9, s=.8, floor=0., col='6bb6ea', spread=.35):   # endless water
    r = random.Random(key); d = {}
    for i in range(n):
        q = V((v[0] + r.uniform(-spread, spread), v[1] + r.uniform(-spread, spread) * .5, v[2] + r.uniform(-spread, spread) * .6)); k = s * r.uniform(.5, 1.2)
        d[f'{key}{i}'] = ('Dot|fffdf5=' + col, (lambda q, k, o: lambda t: (lambda u: (lambda z: None if z.z < floor else TR(z) @ SC(k))(V(p) + q * u + V((0, 0, -2.6 * u * u))))(((t * 1.25 + o) % 1) * .8) if a <= t < b else None)(q, k, i / n))
    return d
def news_up(M, key='nw', pic='NEWSA', s=.42, flip=0): return {key: ('pic:' + pic, gate(M, UP @ rz(180 * flip) @ SC(s)))}

# ================= serious version
stick.CAST.update(Detective=('2b4c94', None), FolkA=('8093b3', None), FolkB=('b0946e', None), FolkC=('7fa38c', None), Expert=('6f86c4', 'glasses'), Expert2=('3f9a96', None), Woman=('a5688f', 'sbun'))
def d_sbun(c):
    from stick import HEAD, ball; ball(c, (0, .075, HEAD + .105), (.056, .052, .048), '4a2f52', 'head')
stick.DRESS['sbun'] = d_sbun
from poses import P3, P9, P2
REST = 'rest'; LOOKU = dict(look_up=.8, brow_up=.35); LOOKD = dict(look_down=.8); LOOKL = dict(look_left=.8); LOOKR = dict(look_right=.8); THINK = dict(look_up=.4, look_left=.4, brow_up=.2); FOCUS = dict(brow_angry=.25, look_down=.3)
def nod(t): k = ss(0, .35, t) * (1 - ss(.35, .8, t)); return k
def blink1(t): return dict(blink=ss(0, .25, t) * (1 - ss(.4, .7, t)))
def ln(t, a, b): return ss(a, b, t)
def fade(f, a, b=1e9, d=.5, d2=.4, k=1.):   # a thing or a flat picture that comes and goes softly
    return lambda t: None if not a <= t < b else (f(t) if callable(f) else f, k * min(1, (t - a) / d) * min(1, (b - t) / d2))
def C(p, t, to=1e9):   # word card: soft fade, no jump
    w = min(960, size(p) * 1.18); im = bpy.data.images[p + '.png']; h = w * im.size[1] / im.size[0]; w *= min(1, 205 / h); return (p, dict(xy=(540, 325), at=None, w=[(t, w * .97), (t + .5, w)], turn=0, seen=(t, to), a=lambda x: min(1, (x - t) / .35, max(0, (to - x) / .3))))
def pic(p, xy, w, t=-1e9, to=1e9, turn=0, k=1., d=.4): return (p, dict(xy=xy, at=None, w=w, turn=turn, seen=(t, to), a=lambda x: k * min(1, (x - t) / d, max(0, (to - x) / .35))))
def between(a, b): return lambda t: None
def path(*K): return lambda t: V(mix(list(K), t))
def aimT(a, tgt, side='r'):   # torch matrix: in the hand, light end to the target
    def f(t):
        a[1].solve(t); h = a[1].hand[side].translation; d = V(tgt(t)) - h; return TR(h) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    return f
def torch(a, tgt, side='r', r=.30, power=1., a0=-1e9, b0=1e9, beam=.55, long=None):
    """-> (things, light). tgt(t) = lit spot; r = half width of the spot; beam = strength of the visible beam"""
    tgt = tgt if callable(tgt) else (lambda q: lambda t: V(q))(tgt); M = aimT(a, tgt, side); on_ = lambda t: a0 <= t < b0
    def cone(t):
        if not on_(t): return None
        m = M(t); p = m @ V((0, 0, .12)); q = V(tgt(t)); d = q - p; L = min(d.length, long or 99); y = d.normalized(); c = F.sc.camera.location - p; z = (c - y * c.dot(y)).normalized(); x = y.cross(z); R = Matrix((x, y, z)).transposed().to_4x4(); W = 2 * r * L / d.length; return TR(p + y * L * .5 + z * .02) @ R @ Dg(W, L / 1.72, 1), beam
    def light(t):
        if not on_(t): return None
        m = M(t); return m @ V((0, 0, .12)), tgt(t), r * 1.25, power, 'ffe3b0'
    return dict(tch=('Torch', M), tcb=('pic:CONE', cone)), light
def AIM(t0, tgt, side='r', lean=3, **k):   # calm pointing with a straight arm; follows the target
    def f(u):
        q = P(lean=lean, twist=6 if side == 'r' else -6, fr=(-.085, -.05, 0), fl=(.085, .05, 0), hl=(.13, -.03, .36), dl=(.1, -.2, -1)) if side == 'r' else P(lean=lean, twist=-6, fr=(-.085, .05, 0), fl=(.085, -.05, 0), hr=(-.13, -.03, .36), dr=(-.1, -.2, -1)); q.update({a: V(b) if isinstance(b, tuple) and a[-2:] != '_w' else b for a, b in k.items()}); q['aim_' + side] = tuple(tgt(t0 + u) if callable(tgt) else tgt); return q
    return f
def REACH(t0, tgt, side='r', lean=6, **k):   # palm on a world point
    def f(u): q = P(lean=lean, fr=(-.085, -.04, 0), fl=(.085, .04, 0)); q.update({a: V(b) if isinstance(b, tuple) and a[-2:] != '_w' else b for a, b in k.items()}); q['h' + side + '_w'] = tuple(tgt(t0 + u) if callable(tgt) else tgt); q['d' + side] = V((0, -1, .25)) if 'd' + side not in k else q['d' + side]; return q
    return f
def WRITE(u): w = math.sin(u * 7) * .008 * (1 if u % 2.6 < 1.7 else 0); return P(lean=3, pitch=14, hl=(.02, -.23, .60), dl=(-.6, -.8, .1), nl=(0, 0, 1), el=(1, .1, -.6), hr=(-.035 + w, -.235, .67), dr=(.35, -.7, -.5), nr=(0, -.2, -1), er=(-1, .1, -.6))
KNEEL = lambda **k: lambda u: (lambda q: (q.update({a: V(b) if isinstance(b, tuple) and a[-2:] != '_w' else b for a, b in k.items()}), q)[1])(dict(P9(u), hl=V((.10, -.10, .52)), dl=V((0, -.6, -1)), nl=V((0, 0, -1)), hr=V((-.10, -.14, .55)), dr=V((0, -.8, -.4)), nr=V((0, 0, -1))))
# --- evidence board
BS = .75; BP = (0, 1.25, 0)
ITEMS = dict(map=('MAPDE', .52, 1.34, .84), date=('PG94', -.76, 2.06, .30), tube=('SKPC', -.50, 1.42, .48), wire=('SKSTONE', -.66, .80, .50), rkt=('SKTOWN', -.10, .74, .50), q1=('QCARD', -.30, 2.10, .22))
STATE = dict(map=1, date=1, tube=2, wire=3, rkt=4, q1=5); LAYER = list(ITEMS); RATIO = dict(map=1.184, date=1.167, tube=.952, wire=.731, rkt=.731, q1=1.13)
def bp(x, z, up=.03): return V((BP[0] + BS * x, BP[1] - up, BP[2] + BS * (z + .40)))   # board place -> world
def bitem(k, up=0.): n, x, z, w = ITEMS[k]; return bp(x, z, .012 + .006 * LAYER.index(k) + up)
EPIN = (60 + (8.53 - 5.8) * 68, 40 + (55.0 - 52.02) * 106)
MAPPIN = (.52 + .84 * (EPIN[0] / 760 - .5), 1.34 + .84 * 1.184 * (.5 - EPIN[1] / 900))   # the city on the board
def pin_(p, t=-1e9, to=1e9, s=.16): return ('Pin', lambda x: None if not t <= x < to else TR(V(p) + V((0, -.12 * (1 - ss(t, t + .25, x)), 0))) @ rx(90) @ SC(s) @ TR((0, 0, -.06)))
def redrope(p, q, a=-1e9, d=1., b=1e9): A, B = V(p), V(q); n, f = rope(A, lambda t: A.lerp(B, max(.02, ss(a, a + d, t))), a, b, .16); return ('Rope|cda66b=c5302c,bf9558=a32622,d8b47c=d8453c', f)
def board(state, new={}, skip=(), pins=True, a=-1e9, b=1e9, strings=True):   # new = {item: time it comes}
    d = dict(eb=('EvidenceBoard', vis(lambda t: TR(BP) @ SC(BS), a, b)))
    for k, (n, x, z, w) in ITEMS.items():
        if k in skip or (STATE[k] > state and k not in new): continue
        t0 = new.get(k, a); d['b_' + k] = ('pic:' + n, fade((lambda k, w, t0: lambda t: TR(bitem(k, .10 * (1 - ss(t0, t0 + .45, t)) if t0 > -1e8 else 0)) @ rx(90) @ SC(w * BS))(k, w, t0), t0, b, .35, .01))
        if pins and k not in ('map', 'band'): h = w * RATIO.get(k, 1.); d['p_' + k] = pin_(bp(x, z + h / 2 - .03, .10), t0 + .3 if t0 > -1e8 else a, b, .12)
    d['p_map'] = pin_(bp(*MAPPIN, .10), new.get('pin', a), b, .13)
    if state < 1 and 'pin' not in new: d.pop('p_map')
    if strings and state >= 2 and 'nostr' not in new: d['str1'] = redrope(bp(-.36, 1.55, .13), bp(*MAPPIN, .13), new.get('str1', -1e8), 1.2, b)
    if strings and state >= 4: d['str2'] = redrope(bp(-.60, 1.32, .14), bp(-.16, .98, .14), new.get('str2', -1e8), 1.4, b)
    return d
# --- small things
def mist(key, x, y, w, k=.5, z=.46, drift=.05, a=-1e9, b=1e9): return {key: ('pic:MIST', fade(lambda t: TR((x + drift * (t % 1000 - F_T0(t)), y, z * w / 3)) @ rx(90) @ SC(w), a, b, .8, .4, k) if a > -1e8 else lambda t: (TR((x + drift * (t - F_T0(t)), y, z * w / 3)) @ rx(90) @ SC(w), k))}
def F_T0(t): return next((h['t0'] for h in F.shots if h['t0'] <= t < h['t1']), t)
def stars(k=1., z=6., y=16, w=30, key='stf', a=-1e9, b=1e9): return {key: ('pic:STARF', lambda t: (TR((0, y, z + w * .36)) @ rx(90) @ SC(w), k(t) if callable(k) else k) if a <= t < b else None)}
def mud(x=0, y=0, s=1.): return ('MudFlat', at(x, y, 0, s))
def soft_dust(t, p, n=16, s=1., col='a58d74', life=2.2, seed=5):
    r = random.Random(seed); return {f'sd{seed}_{i}': ('pic:MIST', (lambda v, k: lambda x: None if not t <= x < t + life else (lambda u: (TR(V(p) + V(v) * (1 - math.exp(-2.2 * u)) + V((0, 0, .10 + .12 * u))) @ rx(90) @ SC(k * (.4 + .8 * u)), .42 * min(1, u / .15) * (1 - u / life) ** 1.3))(x - t))((r.uniform(-1.1, 1.1) * s, r.uniform(-.55, .15) * s, r.uniform(0, .25) * s), r.uniform(.7, 1.3) * s)) for i in range(n)}
def dots(key, P_, a, d, col='ffd9a0', s=.35, b=1e9): n = len(P_); return {f'{key}{i}': ('Dot|fffdf5=' + col, (lambda p, q: lambda t: None if not a + d * q <= t < b else TR(p) @ SC(s * ss(0, .25, t - a - d * q) + .001))(V(p), i / max(1, n - 1))) for i, p in enumerate(P_)}
def desk(x=0, y=0, s=1.): return ('Desk', at(x, y, 0, s))
def flat(p, r=0, s=1.): return TR(p) @ rz(r) @ SC(s)
def tubeM(p, yaw=0, tilt=0, roll=0, s=1.): return TR(p) @ rz(yaw) @ ry(tilt) @ rx(roll) @ SC(s)
