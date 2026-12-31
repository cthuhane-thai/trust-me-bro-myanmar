"""Props of the kit, reused in every episode. Each function makes one object. All stand on z=0 unless the note says where the turning point is."""
from shapes import *
WOOD, WOOD2, PAPER, LAND, INK, RED, BLUE, SAND, TAN = 'd9a566', 'b97f45', 'fbf1d8', 'b9d8a0', '33261c', 'd2232a', '4a9fdc', 'e6cf9a', 'cda66b'
F = {}
def prop(f): F[f.__name__] = f; return f
CX, CY, CUT = 4.0, -6.0, 1.5   # map corner near the camera, on the right; the liftable triangle is CUT long
@prop
def Table(t):   # top at z = -0.02 (the map lies on it)
    t.poly(rrect(9, 13, .35, 8), .28, WOOD, 'xy', (0, 0, -.16))
    for i in range(1, 6): t.box((-4.5 + 1.5 * i, 0, -.0195), (.018, 12.9, .003), WOOD2, .0005)
    t.poly(rrect(8.6, 12.6, .3, 6), .5, WOOD2, 'xy', (0, 0, -.55))
def blob(cx, cy, rx, ry, seed, n=44): r = random.Random(seed); a = [(r.uniform(.05, .16), r.uniform(0, 6.28)) for _ in range(4)]; return [(cx + rx * k * math.cos(u), cy + ry * k * math.sin(u)) for u in [math.tau * i / n for i in range(n)] for k in [1 + sum(p * math.sin((j + 2) * u + q) for j, (p, q) in enumerate(a))]]
@prop
def Map(t):   # paper top at z = 0; the front right corner is a separate piece (MapCorner)
    x, y = CX, -CY; t.poly([(-x, -y), (x - CUT, -y), (x, -y + CUT), (x, y), (-x, y)], .02, PAPER, 'xy', (0, 0, -.01)); r = random.Random(4)
    for c in ((-2.1, 3.4, 1.4, 1.9), (2.2, 3.6, 1.3, 1.6), (-2.6, -1.2, 1.0, 2.0), (2.5, -.6, 1.05, 1.9), (-1.6, -4.4, 1.5, .95)): t.poly(blob(*c, r.randint(0, 99)), .004, LAND, 'xy', (0, 0, .001))
    for i in range(-3, 4): t.box((i, .0 if i < 3 else .8, .002), (.012, 11.7 if i < 3 else 10.1, .004), 'e2d2ab', .001)
    for j in range(-5, 6): t.box((0 if j > -5 else -.8, j, .002), (7.7 if j > -5 else 6.1, .012, .004), 'e2d2ab', .001)
    for a in (-1, 1): t.box((a * 3.9, 0 if a < 0 else .8, .003), (.03, 11.8 if a < 0 else 10.2, .004), 'c9ae7a', .001); t.box((0 if a > 0 else -.8, a * 5.9, .003), (7.8 if a > 0 else 6.2, .03, .004), 'c9ae7a', .001)
def corner(t, curl):   # turning point = middle of the fold line; flat it lies at (3.25, -5.25, 0). Turn about the axis (1,1,0)
    a = V((1, 1, 0)).normalized(); b = V((1, -1, 0)).normalized(); L = CUT / math.sqrt(2); R = .42
    def f(u, v):
        d = v * L; w = (u - .5) * 2 * (L - d) * .999; p = a * w; ang = d / R if curl else 0
        return tuple(p + (b * R * math.sin(ang) + V((0, 0, R * (1 - math.cos(ang)))) if curl else b * d) + V((0, 0, -.01)))
    t.sheet(f, 8, 16, PAPER, .02, back='efe0bb')
@prop
def MapCorner(t): corner(t, 0)
@prop
def MapCornerUp(t): corner(t, 1)   # the same corner, curled up (swap when it is lifted)
@prop
def Arrow(t): t.poly([(-.5, -.09), (.1, -.09), (.1, -.24), (.5, 0), (.1, .24), (.1, .09), (-.5, .09)], .08, RED)   # points to +X, centre at 0
@prop
def XMark(t):   # lies on the map
    for a in (45, -45): t.box((0, 0, .015), (1.0, .17, .03), 'b3121a', .01, Matrix.Rotation(math.radians(a), 3, 'Z'))
@prop
def QuestionMark(t): t.tube(smooth([(-.30, 0, .92), (-.16, 0, 1.18), (.12, 0, 1.22), (.31, 0, 1.0), (.18, 0, .75), (0, 0, .58), (0, 0, .38)], 18), [.095] * 19, 'b3121a', 12, (0, 1, 0)); t.ball((-.30, 0, .92), .095, 'b3121a'); t.ball((0, 0, .38), .095, 'b3121a'); t.ball((0, 0, .11), .11, 'b3121a')
def conf(col, k):
    def f(t): t.sheet(lambda u, v: ((u - .5) * .10, (v - .5) * (.05 if k % 2 else .08), .02 * math.sin(u * 6 + k)), 6, 1, col, .004)
    f.__name__ = 'Confetti%d' % k; return prop(f)
for i, c in enumerate(('e8413c', 'f6b73c', '2f8fd6', '39a85a', 'b65fc4')): conf(c, i + 1)
@prop
def Magnifier(t):   # grip at 0, glass up (+Z), 25 cm; put it in a hand with +Z along the thumb side
    t.tube([(0, 0, -.045), (0, 0, .055)], .0145, '1b1a1e', 14); t.ball((0, 0, -.045), .016, '1b1a1e', seg=12, rings=8); t.tube([(0, 0, .05), (0, 0, .085)], .009, 'b98a2e', 10)
    t.tube([(.066 * math.cos(a), 0, .148 + .066 * math.sin(a)) for a in [math.tau * i / 32 for i in range(33)]], .0095, '1b1a1e', 10, (0, 1, 0)); t.poly(circle(.062, 28, (0, .148)), .008, 'bfe4f4')
@prop
def Slipper(t):   # sole at z=0, toe to -Y, grip = heel at 0,.09
    out = [(.052 * (1 + .18 * math.cos(a + .0) * 0) * math.sin(a) * (1 if math.cos(a) < 0 else .9 - .0), -.15 * math.cos(a)) for a in [math.tau * i / 36 for i in range(36)]]
    t.poly([(x * (1.12 if y < -.02 else .95), y) for x, y in out], .022, 'e02c34', 'xy', (0, 0, .011)); t.poly([(x * (1.0 if y < -.02 else .83), y * .93) for x, y in out], .006, 'f59a96', 'xy', (0, 0, .024))
    for m in (-1, 1): t.tube(smooth([(0, -.085, .026), (m * .026, -.055, .052), (m * .050, .0, .022)], 12), .0095, '8f1118', 10, (0, 0, 1))
@prop
def Phone(t): t.box((0, 0, .175), (.18, .024, .35), '17171b', .012); t.poly(rrect(.158, .30, .012), .004, '8fd0ee', 'xz', (0, -.0125, .178)); t.poly(circle(.012, 14, (0, .017)), .004, 'e9e9ee', 'xz', (0, -.0125, 0))   # screen to -Y
@prop
def Remote(t):   # lies flat, 45 x 15 cm
    t.box((0, 0, .025), (.15, .45, .05), '1b1b20', .018); t.poly(circle(.03, 20, (0, .165)), .02, 'e8232c', 'xy', (0, 0, .055))
    for i in range(3):
        for j in range(4): t.poly(rrect(.03, .024, .007, 2), .014, 'd8d8de', 'xy', (-.043 + .043 * i, .08 - .062 * j, .053))
@prop
def Medal(t):   # 45 cm with ribbon, hangs from its top, centre of the disc at 0
    for m in (-1, 1): t.poly([(m * .02, .10), (m * .13, .40), (m * .235, .36), (m * .10, .06)], .02, 'cf2027', at=(0, .012 * m, 0))
    P = [(r * math.cos(a), r * math.sin(a)) for i in range(40) for r, a in [(.225 if i % 2 else .200, math.tau * i / 40)]]; t.poly(P, .04, 'e2a21a'); t.poly(circle(.17, 36), .055, 'ffcf43')
    t.poly([(.115 * (1 if i % 2 == 0 else .46) * math.sin(math.tau * i / 10), .115 * (1 if i % 2 == 0 else .46) * math.cos(math.tau * i / 10)) for i in range(10)], .07, 'fff3c4')
@prop
def SmileCard(t):   # white grin to hold in front of the mouth, 70 cm wide, centre at 0
    N = 24; w = .35; up = [(-w + 2 * w * i / N, .11 * (2 * i / N - 1) ** 2 + .01) for i in range(N + 1)]; dn = [(w - 2 * w * i / N, .30 * (1 - 2 * i / N) ** 2 - .19) for i in range(1, N)]
    out = up + dn; t.poly([(x * 1.12, z * 1.18) for x, z in out], .016, 'c21f2a'); t.poly(out, .026, 'ffffff'); f = lambda x, a, b: a * (x / w) ** 2 + b
    for i in range(-3, 4): x = i * .085; t.poly([(x - .005, f(x, .30, -.18)), (x + .005, f(x, .30, -.18)), (x + .005, f(x, .11, .005)), (x - .005, f(x, .11, .005))], .032, 'b9bcc4')
    t.poly([(-w + .05 + (2 * w - .1) * i / N, f(-w + .05 + (2 * w - .1) * i / N, .205, -.080)) for i in range(N + 1)] + [(w - .05 - (2 * w - .1) * i / N, f(w - .05 - (2 * w - .1) * i / N, .205, -.090)) for i in range(N + 1)], .032, 'b9bcc4')
@prop
def SwimRing(t):   # flat ring, 60 cm, centre at 0
    for k in range(8): t.tube([(.22 * math.cos(a), .22 * math.sin(a), 0) for a in [math.tau * (k + i / 6) / 8 for i in range(7)]], .08, 'e23b3b' if k % 2 else 'fffdf5', 14, (0, 0, 1))
def cloth(t, col, w, h, amp, waves, droop=0): t.sheet(lambda u, v: (u * w * (1 - .55 * droop), amp * math.sin(waves * u * math.tau) * (1 if droop else u ** .5), -v * h - droop * u * .28 * (1 - .3 * v)), 24, 8, col, .012)
def flag(t, droop):   # pole 80 cm, grip at 0; no country
    t.tube([(0, 0, -.12), (0, 0, .68)], .012, '6d4a2a', 10); t.ball((0, 0, .69), .022, 'd8a32c', seg=12, rings=8); o = Thing('x'); cloth(o, '8e1b22', .42, .27, .022, 1.2 if not droop else 1.6, droop); b = len(t.V); t.V += [v + V((.01, 0, .665)) for v in o.V]; t.F += [tuple(i + b for i in f) for f in o.F]; t.M += [t.mat('8e1b22')] * len(o.F); t.W += o.W
@prop
def Flag(t): flag(t, 0)
@prop
def FlagDroop(t): flag(t, 1)
@prop
def CurtainHalf(t): t.sheet(lambda u, v: (u * 1.12, -.055 * math.sin(u * math.tau * 5) * (.75 + .25 * v), 2.0 - 1.98 * v), 50, 3, '9c1620', .016)   # outer edge at 0, goes to +X; squeeze X to open. Other side: turn 180 about Z
@prop
def CurtainRod(t): t.tube([(-1.25, 0, 2.06), (1.25, 0, 2.06)], .03, 'd8a32c', 14); [t.ball((m * 1.27, 0, 2.06), .055, 'd8a32c') for m in (-1, 1)]; [t.box((m * 1.2, 0, 1.03), (.05, .05, 2.06), 'b98a2e', .01) for m in (-1, 1)]
@prop
def SpiritLevel(t):   # 90 x 20 cm, centre at 0; the bubble is separate
    f = [(-.45, -.10), (.45, -.10), (.45, .10), (-.45, .10)]; t.box((0, 0, 0), (.90, .07, .20), 'f5c518', .012); t.poly(rrect(.36, .11, .052, 6), .02, '6fcf3f', at=(0, -.034, 0)); [t.box((x, -.046, 0), (.008, .008, .11), INK, .002) for x in (-.055, .055)]; [t.poly(circle(.04, 18, (x, 0)), .02, 'c79a0c', at=(0, -.03, 0)) for x in (-.33, .33)]
@prop
def LevelBubble(t): t.ball((0, 0, 0), (.042, .016, .034), 'f6ffe6')   # sits at y -0.048; slide on X
@prop
def ScalePost(t): t.lathe([(.55, 0), (.55, .06), (.42, .10), (.12, .18), (.065, .3), (.06, 3.5), (.10, 3.56), (.09, 3.64), (.02, 3.7)], '3d454f', seg=28)
@prop
def ScaleBeam(t): t.poly([(-1.45, -.035), (0, -.10), (1.45, -.035), (1.45, .035), (0, .10), (-1.45, .035)], .10, '4a5460'); [t.poly(circle(r, 24, (x, 0)), .14, 'd8a32c') for x, r in ((0, .09), (-1.45, .06), (1.45, .06))]   # centre at 0, pans hang at x = +-1.45
@prop
def ScalePan(t):   # hangs from 0; plate top at z = -2.75
    t.lathe([(.2, -2.86), (1.08, -2.80), (1.14, -2.73), (1.10, -2.73), (1.06, -2.75), (.01, -2.75)], '66727f', seg=40); [t.tube([(0, 0, -.03), (1.08 * math.cos(a), 1.08 * math.sin(a), -2.74)], .014, '3d454f', 8, (0, 0, 1)) for a in (math.radians(x) for x in (45, 135, 225, 315))]
@prop
def Rope(t):   # 100 cm along +X from 0, stretch with X
    for k in range(3): t.tube([(x, .018 * math.cos(x * 28 + k * 2.09), .018 * math.sin(x * 28 + k * 2.09)) for x in [i / 24 for i in range(25)]], .026, ('cda66b', 'bf9558', 'd8b47c')[k], 6, (0, 1, 0))
@prop
def Bow(t):   # giant gift bow of rope colour, 130 cm wide, centre at 0
    for m in (-1, 1):
        t.tube(smooth([(0, 0, 0), (m * .28, -.05, .27), (m * .60, -.02, .25), (m * .64, .0, -.03), (m * .34, .05, -.10), (0, 0, 0)], 22), .058, TAN, 8, (0, 1, 0)); t.tube(smooth([(0, 0, 0), (m * .16, -.04, -.25), (m * .36, -.03, -.50)], 8), .052, 'bf9558', 8, (0, 1, 0))
    t.ball((0, -.02, 0), (.13, .11, .12), 'bf9558')
@prop
def Curl(t): pass
del F['Curl']
@prop
def Mud(t):   # blob in two hands, 35 cm, bottom at 0
    k = '4a2f1c'; t.ball((0, 0, .10), (.17, .13, .10), k); t.ball((-.08, .0, .15), (.085, .08, .07), k); t.ball((.07, -.02, .17), (.08, .075, .065), '5a3a24'); [t.lathe([(.004, -h), (.022, -h + .03), (.014, -h + .07), (.03, .06)], k, (x, -.07, 0), 12) for x, h in ((-.10, .12), (.02, .20), (.11, .09))]; t.ball((-.05, -.09, .17), (.02, .012, .012), '8a6444', seg=10, rings=6)
@prop
def MudDrop(t): t.lathe([(.003, .07), (.012, .045), (.025, .01), (.022, -.014), (.004, -.026)], '4a2f1c', seg=14)
@prop
def Plank(t): t.poly([(-.35, -.06), (.27, -.065), (.33, -.03), (.28, -.005), (.36, .025), (.29, .065), (-.33, .06), (-.29, .02), (-.36, -.01)], .045, '5b3a22'); [t.poly(circle(.013, 10, (x, 0)), .055, 'a9a29a') for x in (-.2, .12)]; [t.box((-.02, -.024, z), (.5, .006, .006), '3f2716', .001) for z in (-.02, .03)]   # upright, centre at 0
@prop
def Mound(t): t.lathe([(.90, 0), (.84, .08), (.66, .26), (.45, .42), (.22, .52), (.01, .55)], '8a5a34', seg=26); r = random.Random(2); [t.ball((q * math.cos(a), q * math.sin(a), .55 * (1 - q / .9) + .02), r.uniform(.04, .10), r.choice(('7a4d2b', '99683f')), seg=8, rings=6) for q, a in [(r.uniform(.2, .8), r.uniform(0, 6.28)) for _ in range(16)]]
@prop
def Hole(t): t.poly(circle(.75, 36, sy=.8), .012, '8a5a34', 'xy', (0, 0, .006)); t.poly(circle(.63, 36, sy=.78), .012, '3b2414', 'xy', (0, 0, .010))
@prop
def Shovel(t): t.tube([(0, 0, .02), (0, 0, .62)], .014, 'a9713c', 10); t.tube([(-.06, 0, .63), (.06, 0, .63)], .014, '3d454f', 10); t.poly([(-.075, .04), (.075, .04), (.08, -.10), (0, -.21), (-.08, -.10)], .016, '7b8794')   # blade tip z=-0.21, upper grip z=.63, lower grip z=.25
@prop
def BookHalf(t):   # right half of an open book, lying; spine at 0, cover + white pages. Left half = turn 180 about Z
    t.box((.31, 0, .012), (.62, .82, .024), '1f7a80', .008); t.sheet(lambda u, v: (.01 + u * .56, (v - .5) * .74, .055 + .035 * math.sin(math.pi * min(1, u * 1.15)) * (1 - u * .4)), 14, 1, 'fffef9', .06)
@prop
def BookPage(t): t.sheet(lambda u, v: (.01 + u * .55, (v - .5) * .73, .03 * math.sin(math.pi * u)), 12, 1, 'ffffff', .006)   # one leaf, turns about Y at 0
@prop
def BlackSheet(t): t.sheet(lambda u, v: ((u - .5) * 1.2, (v - .5) * 1.0, .07 * math.sin(u * 9 + v * 3) + .04 * math.sin(v * 8)), 16, 12, '1c1a22', .014)   # flying
@prop
def BlackSheetOver(t):   # fallen over something about 90 x 70 x 40 cm (scale it)
    def f(u, v):
        a = math.tau * u; r = v * 1.0; e = lambda s, w: s * (abs(math.cos(a)) ** 3.2 + abs(math.sin(a)) ** 3.2) ** (-1 / 3.2) * w; top = .47; k = min(1, r / .72); d = max(0, (r - .72) / .28); w = k + d * (.16 + .07 * math.sin(a * 9)); return (e(math.cos(a), .50) * w, e(math.sin(a), .40) * w, top * (1 - d ** 1.0) - .015 * k ** 6 + .012)
    t.sheet(f, 45, 9, '1c1a22', .012)
@prop
def MoneyBox(t):   # open box 60 x 45, empty inside; lid is separate, hinge at (0, .20, .32)
    r = 'c62a2f'; t.box((0, 0, .015), (.60, .42, .03), r, .006); [t.box((0, y, .16), (.60, .03, .32), r, .006) for y in (-.195, .195)]; [t.box((x, 0, .16), (.03, .40, .32), r, .006) for x in (-.285, .285)]; t.box((0, 0, .034), (.53, .36, .01), '3a0d10', .002); [t.box((x, 0, .16), (.05, .435, .325), 'e2a21a', .006) for x in (-.19, .19) if 0]; t.box((0, -.215, .27), (.10, .022, .10), 'e2a21a', .008); [t.box((sx * .285, sy * .195, .16), (.055, .055, .325), 'e2a21a', .01) for sx in (-1, 1) for sy in (-1, 1)]
@prop
def MoneyBoxLid(t): t.box((0, -.20, .04), (.62, .44, .08), 'c62a2f', .02); t.box((0, -.415, .02), (.12, .03, .10), 'e2a21a', .008); t.tube([(-.10, -.2, .08), (-.08, -.2, .125), (.08, -.2, .125), (.10, -.2, .08)], .014, 'e2a21a', 10, (0, 1, 0))   # hinge at 0, opens about X
@prop
def Coin(t): t.poly(circle(.07, 24), .02, 'e2a21a'); t.poly(circle(.05, 24), .026, 'ffcf43')
@prop
def ScrollStrip(t): t.sheet(lambda u, v: ((u - .5) * .8, -v * 1.0, .012), 1, 10, 'fffef8', .01)   # 100 cm of paper from 0 to -Y, stretch Y
@prop
def ScrollRoll(t): t.tube([(-.42, 0, .09), (.42, 0, .09)], .09, 'f3ead2', 22); t.tube([(-.47, 0, .09), (.47, 0, .09)], .035, '8a5a34', 14)
@prop
def EyeStalk(t):   # shaft from 0 to 100 cm along -Y, stretch Y; put EyeBall on its end
    t.tube([(0, 0, 0), (0, -1, 0)], .016, 'fff6e6', 12)
@prop
def EyeBall(t): R = Matrix.Rotation(math.radians(90), 3, 'X'); t.ball((0, 0, 0), .048, 'fffdf5', R, 24, 14); t.ball((0, -.031, 0), (.024, .024, .021), '17100c', R, 24, 10); t.ball((.009, -.049, .011), .006, 'ffffff', seg=8, rings=6)   # looks to -Y
@prop
def River(t):   # straight river 700 x 300, along X, centre at 0
    t.strip([(-3.5, .05), (-1.5, -.06), (1.5, .06), (3.5, -.03)], 3.24, .012, SAND, .012); t.strip([(-3.5, .05), (-1.5, -.06), (1.5, .06), (3.5, -.03)], 3.0, .022, BLUE, .02); waves(t, [(x, y) for x in (-2.8, -1.4, .1, 1.5, 2.8) for y in (-1.0, 0.05, 1.05)], .024)
def waves(t, pts, z, k=1):
    r = random.Random(3)
    for x, y in pts: x += r.uniform(-.3, .3); y += r.uniform(-.15, .15); t.strip([(x - .24 * k, y), (x - .12 * k, y + .05 * k), (x, y), (x + .12 * k, y + .05 * k), (x + .24 * k, y)], .035 * k, z + .004, 'd9f0fb', .004, 14)
@prop
def Ripple(t): t.tube([(math.cos(a), math.sin(a), 0) for a in [math.tau * i / 48 for i in range(49)]], .035, 'e4f6ff', 6, (0, 0, 1))   # ring radius 100 cm, flatten Z
@prop
def Chicken(t):   # plucked, lies on its back, 40 cm, z=0 is the pan
    k, d = 'f3c9a2', 'e5b088'; t.ball((0, 0, .095), (.115, .15, .095), k, seg=18, rings=12); t.ball((0, -.10, .10), (.075, .07, .07), k); t.tube([(0, -.15, .10), (0, -.20, .115)], [.032, .022], d, 10)
    for m in (-1, 1): t.tube(smooth([(m * .07, .08, .13), (m * .085, .17, .19), (m * .05, .23, .24)], 8), [.052, .05, .046, .040, .034, .027, .021, .018, .017], k, 12, (1, 0, 0)); t.ball((m * .05, .235, .245), .024, 'fbf3e6', seg=10, rings=7); t.tube(smooth([(m * .10, -.06, .11), (m * .155, -.01, .12), (m * .12, .05, .13)], 8), .026, d, 10, (0, 0, 1))
@prop
def PSign(t):   # blue parking sign on a post, 110 cm
    t.tube([(0, .02, 0), (0, .02, .8)], .02, '7b8794', 10); t.poly(rrect(.44, .44, .05), .03, 'fffdf5', at=(0, 0, .88)); t.poly(rrect(.40, .40, .04), .04, '1f62b5', at=(0, 0, .88))
    t.box((-.065, -.022, .88), (.055, .012, .28), 'fffdf5', .002); t.poly([(.075 * math.sin(math.pi * i / 12) + .0 if 0 < i < 12 else 0, .075 * math.cos(math.pi * i / 12)) for i in range(13)] + [(.0, -.03), (.032 * math.sin(math.pi * .75), .032 * math.cos(math.pi * .75)), (.032, 0), (.032 * math.sin(math.pi * .25), .032 * math.cos(math.pi * .25)), (.0, .03)], .012, 'fffdf5', at=(.0, -.022, .945)); [t.box((-.02, -.022, .945 + s * .0525), (.05, .012, .045), 'fffdf5', .001) for s in (-1, 1)]
@prop
def FishDashed(t):   # 100 cm long, nose to +X, centre at 0, front = -Y
    b = [(.5 * math.cos(a) * .72 + .14, .20 * math.sin(a)) for a in [math.radians(x) for x in range(-160, 161, 10)]]; dashed(t, [(x, 0, z) for x, z in b] + [(-.30, 0, .10), (-.50, 0, .20), (-.44, 0, 0), (-.50, 0, -.20), (-.30, 0, -.10)], .014, 'b3121a', .085, .05); t.ball((.36, 0, .05), (.022, .014, .022), 'b3121a', seg=10, rings=8); t.tube(smooth([(.24, 0, .10), (.20, 0, 0), (.24, 0, -.10)], 6), .011, 'b3121a', 6)
@prop
def Dot(t): t.ball((0, 0, 0), .05, 'fffdf5', seg=12, rings=8)
@prop
def Block(t): t.box((0, 0, .5), (1, 1, 1), 'b97f45', .02)   # 1 x 1 x 1, stands on z=0; stretch it
@prop
def Button(t): t.lathe([(.26, 0), (.26, .40), (.24, .43), (.20, .43)], '8d97a3', seg=32)
@prop
def ButtonTop(t): t.lathe([(.19, 0), (.19, .05), (.17, .085), (.10, .11), (.005, .118)], '1f7ae0', seg=32)   # sits at z .42, goes down .05
@prop
def PaperPile(t): t.sheet(lambda u, v: ((v - .5) * (1.0 + .10 * math.sin(u * 23)), -.10 + .16 * (abs((u * 9) % 2 - 1) - .5) + .03 * math.sin(u * 40), .60 * u), 54, 1, 'fffef8', .012); t.sheet(lambda u, v: ((v - .5) * (.86 + .10 * math.cos(u * 19)), .16 + .16 * (abs((u * 8 + .7) % 2 - 1) - .5), .52 * u), 48, 1, 'f3ead2', .012)
@prop
def Hill(t): t.poly([(-2.6, 0), (-2.6, 1.0), (-1.5, 1.0), (1.3, 0)], 1.9, '8fc46c'); t.poly([(-2.6, .985), (-1.5, .985), (1.3, -.015), (1.33, .02), (-1.48, 1.03), (-2.6, 1.03)], 1.96, '6fae50')
@prop
def ShopScale(t):   # shop scale with a dial, pan top at z=.50
    t.box((0, 0, .16), (.36, .24, .32), 'c8d0d8', .03); t.poly(circle(.125, 32, (0, .19)), .02, 'fffdf5', at=(0, -.125, 0)); [t.box((.10 * math.sin(a), -.138, .19 + .10 * math.cos(a)), (.010, .006, .024), INK, .001, Matrix.Rotation(a, 3, 'Y')) for a in [math.radians(x) for x in range(-150, 151, 30)]]; t.tube([(0, 0, .30), (0, 0, .46)], .03, '7b8794'); t.lathe([(.05, .45), (.24, .46), (.29, .50), (.27, .50), (.01, .475)], 'aab4be', seg=28)
@prop
def Needle(t): t.box((0, 0, .04), (.012, .008, .11), 'd2232a', .001); t.poly(circle(.016, 12), .012, 'd2232a')   # turns about Y at 0
@prop
def Ruler(t):   # upright, 260 cm
    t.box((0, 0, 1.3), (.16, .03, 2.6), 'f5c518', .008); [t.box((-.08 + w / 2 + .005, -.017, .1 * i), (w, .006, .012), INK, .001) for i in range(1, 26) for w in ((.12,) if i % 5 == 0 else (.06,))]
