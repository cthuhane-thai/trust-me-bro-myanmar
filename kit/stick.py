"""The one stickman of the series: 1.0 unit = 100 cm, stands on z=0, looks to -Y. person('Mom') -> (rig, mesh).
Same skeleton for everybody; a costume is a colour and one thing worn. New costume = one line in CAST (and a dress function)."""
import math, bpy
from toon import *
HIP, SH, HEAD, HR, SX, HX, UA, FA, TH, SN, ANK = .415, .685, .872, .128, .062, .05, .165, .165, .19, .19, .035
R_LIMB = .029
CAST = dict(Detective=('1f3a7a', None), DeBrito=('8e1b22', 'hat'), Worker=('cf5512', 'helmet'), Mom=('6b2c91', 'bun'), TheoryFan=('0c7d7a', 'cone'),
            Historian=('6d4023', 'glasses'), Diver=('3a3f47', 'mask'), Townsfolk=('4d6a94', None),
            Merchant=('c8921a', 'cap'), Seller=('3b8a3f', 'apron'), Fisherman=('1c78a8', 'straw'), Crush=('e0458f', 'bow'), RecordKeeper=('a3acb8', 'visor'), Butcher=('5b4f8f', 'apron'), DetectiveDiver=('1f3a7a', 'mask'), DetectiveBoss=('1f3a7a', 'boss'))
DARKLINES = ('Merchant', 'RecordKeeper')   # light colours get dark brows and mouth
def tube(c, p, r, m, w, seg=14, **k):   # soft tube: weights by ring
    c.sweep(p, [(x, x) if not isinstance(x, tuple) else x for x in r], m, w, seg=seg, outline=False, **k)
def ball(c, p, r, m, b, **k): c.ell(p, r if isinstance(r, tuple) else (r, r, r), m, b, outline=False, **k)
def lathe(c, prof, m, b, at=(0, 0, 0), seg=24, sy=1.0): c.sweep([(at[0], at[1], at[2] + z) for r, z in prof], [(r, r * sy) for r, z in prof], m, lambda i, p: b, seg=seg, flat=True, outline=False)
def person(who, name=None):
    col, wear = CAST[who]; c = Char(name or who); c.hc = (0, 0, HEAD); c.hr = (HR, HR, HR); mid = (HIP + SH) / 2
    c.bones += [('root', (0, 0, 0), (0, 0, .1), None), ('pelvis', (0, 0, HIP), (0, 0, mid), 'root'), ('chest', (0, 0, mid), (0, 0, SH), 'pelvis'), ('neck', (0, 0, SH), (0, 0, HEAD - HR * .85), 'chest'), ('head', (0, 0, HEAD - HR * .85), (0, 0, HEAD + HR), 'neck')]
    def tw(i, p): a = ss(mid - .07, mid + .07, p[2]); return {'pelvis': 1 - a, 'chest': a}
    prof = [(.010, HIP - .052), (.034, HIP - .044), (.052, HIP - .02), (.058, HIP + .01)] + [(.058 - .010 * math.sin(math.pi * i / 10) + .006 * i / 10, HIP + .01 + (SH - .03 - HIP - .01) * i / 10) for i in range(1, 11)] + [(.058, SH - .008), (.044, SH + .012), (.026, SH + .022)]
    c.sweep([(0, 0, z) for r, z in prof], [(r, r * .82) for r, z in prof], col, tw, seg=20, flat=True, outline=False)
    tube(c, [(0, 0, SH - .03), (0, 0, SH + .02), (0, 0, HEAD - HR * .7)], [.024] * 3, col, lambda i, p: 'neck')
    for n, m in (('l', 1), ('r', -1)):
        X = m * HX; K = (X, -.004, ANK + SN); H = (X, 0, HIP); A = (X, 0, ANK)
        c.bones += [('thigh_' + n, H, K, 'pelvis'), ('shin_' + n, K, A, 'thigh_' + n), ('foot_' + n, A, (X, -.09, .012), 'shin_' + n)]
        ts = [0, .15, .3, .4, .45, .5, .55, .6, .7, .85, 1]; lp = lambda t: Vector(H).lerp(Vector(K), t * 2) if t < .5 else Vector(K).lerp(Vector(A), t * 2 - 1)
        tube(c, [lp(t) for t in ts], [R_LIMB + .003 * (1 - t) for t in ts], col, lambda i, p, n=n: (lambda k: {'thigh_' + n: 1 - k, 'shin_' + n: k})(ss(.42, .58, ts[i])))
        ball(c, H, R_LIMB + .004, col, 'thigh_' + n, seg=12, rings=8); ball(c, K, R_LIMB + .0015, col, 'shin_' + n, seg=12, rings=8)
        # foot: round top, flat sole
        F = Char('f'); F.ell((X, -.035, .012), (.041, .078, .046), col, 'x', outline=False, seg=16, rings=10); v = [(x, y, max(z, 0)) for x, y, z in F.V]; c.add(v, F.F, col, 'foot_' + n, outline=False)
        S = Vector((m * SX, 0, SH - .012)); d = Vector((m * math.sin(math.radians(35)), 0, -math.cos(math.radians(35)))); E = S + d * UA + Vector((0, .004, 0)); W = S + d * (UA + FA)
        ap = lambda t: S.lerp(E, t * 2) if t < .5 else E.lerp(W, t * 2 - 1)
        hx = lambda x, y, z: W + d * x + Vector((0, 1, 0)) * y + Vector((-m * d.z, 0, m * d.x)) * z   # x along the arm, y front/back, z = back of the hand
        c.bones += [('clav_' + n, (m * .012, 0, SH - .012), S, 'chest'), ('upperarm_' + n, S, E, 'clav_' + n), ('forearm_' + n, E, W, 'upperarm_' + n), ('hand_' + n, W, hx(.08, 0, 0), 'forearm_' + n)]
        tube(c, [ap(t) for t in ts], [R_LIMB - .003 * t for t in ts], col, lambda i, p, n=n: (lambda k: {'upperarm_' + n: 1 - k, 'forearm_' + n: k})(ss(.42, .58, ts[i])))
        ball(c, S, R_LIMB + .004, col, 'upperarm_' + n, seg=12, rings=8); ball(c, E, R_LIMB, col, 'forearm_' + n, seg=12, rings=8)
        rot = Matrix((d, (0, 1, 0), (-m * d.z, 0, m * d.x))).transposed()
        ball(c, W, R_LIMB - .003, col, 'hand_' + n, seg=12, rings=8); ball(c, hx(.047, .004, 0), (.050, .042, .025), col, 'hand_' + n, rot=rot, seg=14, rings=9)
        tube(c, [hx(.018, -.022, 0), hx(.032, -.042, 0), hx(.05, -.055, 0), hx(.066, -.060, 0), hx(.074, -.061, 0)], [.014, .0145, .014, .012, .004], col, lambda i, p, n=n: 'hand_' + n, seg=12)
    ball(c, c.hc, HR, col, 'head', seg=32, rings=20)
    c.eyes(.045, .012, .031, .039, .0165); c.linecol = '2a1710' if who in DARKLINES else 'fffdf5'; c.brows(.047, .067, .028, .0062, c.linecol); c.mouth(-.058, .62)
    if wear: DRESS[wear](c)
    rg, ob = c.finish(); return rg, ob
def d_hat(c, k='1b1a1e'):   # wide hat, pushed back a little so the brows stay clear
    z = HEAD + .072
    lathe(c, [(.095, z - .004), (.185, z - .002), (.2, z + .006), (.195, z + .014), (.115, z + .016)], k, 'head', (0, .012, 0)); lathe(c, [(.116, z), (.115, z + .022), (.114, z + .035)], 'b98a2e', 'head', (0, .012, 0)); lathe(c, [(.112, z + .03), (.108, z + .10), (.096, z + .125), (.05, z + .132), (.01, z + .125)], k, 'head', (0, .012, 0))
def d_helmet(c):
    z = HEAD + .058; w = 'f4f3ee'; pr = [(.141 * math.cos(a), z + .108 * math.sin(a)) for a in [i * math.pi / 2 / 9 for i in range(9)]] + [(.008, z + .108)]
    lathe(c, [(.125, z - .006)] + pr, w, 'head'); c.ell((0, -.105, z + .004), (.095, .062, .009), w, 'head', outline=False); tube(c, [(0, -.128 * math.cos(a), z + .114 * math.sin(a)) for a in [i * math.pi / 10 for i in range(1, 10)]], [.013] * 9, 'd9d6cb', lambda i, p: 'head', seg=10, ref=(1, 0, 0))
def d_bun(c):   # small dark bun and a flower, so Mom also reads without the slipper
    k = '2b1238'; ball(c, (0, .06, HEAD + .125), (.058, .055, .048), k, 'head'); 
    for i in range(5): t = 2 * math.pi * i / 5; ball(c, (.058 + .004 * math.cos(t), .02 + .015 * math.cos(t), HEAD + .122 + .015 * math.sin(t)), .0105, 'fff6ec', 'head', seg=10, rings=8)
    ball(c, (.062, .012, HEAD + .122), .0085, 'f6b73c', 'head', seg=10, rings=8)
def d_cone(c):
    z = HEAD + .075; lathe(c, [(.108, z - .008), (.112, z), (.106, z + .012), (.075, z + .085), (.040, z + .17), (.012, z + .232), (.003, z + .238)], 'c3cad2', 'head'); lathe(c, [(.0905, z + .05), (.0885, z + .055), (.086, z + .06)], '98a2ad', 'head')
def d_glasses(c):
    k = '141216'
    for m in (-1, 1):
        q = [c.proj(m * .047 + .0405 * math.cos(t), .012 + .0445 * math.sin(t), .013) for t in [2 * math.pi * i / 28 for i in range(29)]][::2]; tube(c, q, [.0062] * 15, k, lambda i, p: 'head', seg=6)
        a = c.proj(m * .087, .016, .012); tube(c, [a, (m * .128, -.05, HEAD + .018), (m * .131, .01, HEAD + .012)], [.0055] * 3, k, lambda i, p: 'head', seg=8, ref=(0, 0, 1))
    tube(c, [c.proj(x, .018, .014) for x in (-.012, 0, .012)], [.0062] * 3, k, lambda i, p: 'head', seg=8)
def d_mask(c):   # mask pushed up on the forehead (the eyes must act), tank on the back
    k = '17181b'; q = [c.proj(.074 * math.cos(t) * (1 if abs(math.cos(t)) < .8 else .97), .088 + .024 * math.sin(t), .010) for t in [2 * math.pi * i / 32 for i in range(33)]]
    tube(c, q, [.0095] * 33, k, lambda i, p: 'head', seg=10); P = [(.068 * x, .088 + .02 * z) for x, z in [(math.cos(2 * math.pi * i / 28), math.sin(2 * math.pi * i / 28)) for i in range(28)]]; c.draw([(0, .088)] + P, [(0, 1 + i, 1 + (i + 1) % 28) for i in range(28)], '9fd8ea', .010)
    tube(c, [(.128 * math.sin(t), -.128 * math.cos(t), HEAD + .07 - .0 * t) for t in [math.radians(a) for a in range(45, 316, 15)]], [.008] * 19, k, lambda i, p: 'head', seg=8, ref=(0, 0, 1))
    o = 'ef7d14'; lathe(c, [(.012, -.185), (.04, -.178), (.05, -.15), (.05, .10), (.04, .13), (.016, .142), (.014, .165)], o, 'chest', (0, .105, .60), 24); ball(c, (0, .105, .768), (.024, .016, .012), '9aa0a6', 'chest', seg=12, rings=8)
    lathe(c, [(.0515, -.09), (.0525, -.085), (.0525, -.065), (.0515, -.06)], k, 'chest', (0, .105, .60), 24)
    for m in (-1, 1): tube(c, [(m * .035, .07, .70), (m * .036, .03, .715), (m * .036, -.03, .705), (m * .036, -.056, .67), (m * .034, -.055, .58), (m * .045, .0, .55), (m * .03, .06, .55)], [.0085] * 7, k, lambda i, p: 'chest', seg=8, ref=(1, 0, 0))
def d_boss(c): d_hat(c, '13254f')
def d_cap(c): z = HEAD + .085; k = '6b3d14'; lathe(c, [(.096, z - .004), (.108, z + .012), (.106, z + .035), (.085, z + .052), (.01, z + .056)], k, 'head', (0, .008, 0)); ball(c, (0, 0, z + .062), .012, k, 'head', seg=10, rings=6)
def d_apron(c):
    mid = (HIP + SH) / 2; N, M = 10, 9; v = []; w = []
    for off in (.007, .013):
        for j in range(M + 1):
            z = HIP - .085 + (SH - .055 - HIP + .085) * j / M; hw = 1.25 if z < mid else 1.25 - .75 * (z - mid) / (SH - .055 - mid)
            for i in range(N + 1): a = (i / N * 2 - 1) * hw; r = .061 + off + (.012 if z < HIP - .03 else 0); v.append((r * math.sin(a), -r * .86 * math.cos(a), z)); k = ss(mid - .07, mid + .07, z); w.append({'pelvis': 1 - k, 'chest': k})
    q = lambda i, j, k: k * (N + 1) * (M + 1) + j * (N + 1) + i; f = [(q(i, j, 1), q(i + 1, j, 1), q(i + 1, j + 1, 1), q(i, j + 1, 1)) for i in range(N) for j in range(M)] + [(q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0)) for i in range(N) for j in range(M)]
    f += [(q(i, 0, 0), q(i + 1, 0, 0), q(i + 1, 0, 1), q(i, 0, 1)) for i in range(N)] + [(q(i, M, 1), q(i + 1, M, 1), q(i + 1, M, 0), q(i, M, 0)) for i in range(N)]; c.add(v, f, 'f6f1e4', w, outline=False)
def d_straw(c): z = HEAD + .070; k = 'e6c566'; lathe(c, [(.10, z - .004), (.205, z - .012), (.212, z - .004), (.20, z + .008), (.112, z + .016)], k, 'head', (0, .01, 0)); lathe(c, [(.110, z + .012), (.108, z + .036)], 'b5432f', 'head', (0, .01, 0)); lathe(c, [(.106, z + .03), (.098, z + .085), (.07, z + .108), (.01, z + .114)], k, 'head', (0, .01, 0))
def d_bow(c):
    x, y, z = .055, -.035, HEAD + .118; k = 'fff3b0'; [ball(c, (x + m * .042, y, z + .004), (.040, .018, .030), k, 'head', seg=14, rings=9) for m in (-1, 1)]; ball(c, (x, y - .006, z), .017, 'f0b429', 'head', seg=12, rings=8)
def d_visor(c):
    z = HEAD + .082; lathe(c, [(.101, z - .016), (.105, z - .014), (.102, z + .012), (.096, z + .013)], '2f7d4f', 'head'); N = 14; v = []; R = lambda i, r0: .098 + r0 * (1 - .35 * abs(i / N * 2 - 1) ** 3)
    for off in (0, .007):
        for r0 in (0, .085): v += [(R(i, r0) * math.sin((i / N * 2 - 1) * 1.25), -R(i, r0) * math.cos((i / N * 2 - 1) * 1.25), z - .010 - r0 * .22 + off) for i in range(N + 1)]
    n = N + 1; f = [(n + i, n + i + 1, i + 1, i) for i in range(N)] + [(2 * n + i, 2 * n + i + 1, 3 * n + i + 1, 3 * n + i) for i in range(N)] + [(n + i, 3 * n + i, 3 * n + i + 1, n + i + 1) for i in range(N)]; c.add(v, f, '4fae74', 'head', outline=False)
DRESS = dict(boss=d_boss, cap=d_cap, apron=d_apron, straw=d_straw, bow=d_bow, visor=d_visor, hat=d_hat, helmet=d_helmet, bun=d_bun, cone=d_cone, glasses=d_glasses, mask=d_mask)
