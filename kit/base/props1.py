"""Models of episode 2 only. No flag, logo or letters on anything."""
import sys, os; D1 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D1 + '/../../kit'); from shapes import *; import props as K
import toon; F = {}; ME, ME2, DK, WH, GR = 'a7b2bd', '85919d', '343b44', 'f4f2ec', 'c3c9d0'; toon.SHINY |= {'C_' + c for c in (ME, ME2, WH)}
def prop(f): F[f.__name__] = f; return f
def ringx(t, x, r, w, m): t.tube([(x, r * math.cos(a), r * math.sin(a)) for a in [math.tau * i / 32 for i in range(33)]], w, m, 8, (1, 0, 0))
@prop
def Tube(t):   # 220 long along X, 60 wide, centre at 0; tail (open end) at +X
    dents = [(.30, .62, .10, .35, .055), (.62, .80, .08, .30, .045), (.80, .52, .06, .22, .035), (.16, .90, .07, .3, .04)]
    def f(u, v):
        a = v * math.tau; r = .295 - sum(d * math.exp(-((u - p) / w) ** 2 - ((((v - q + .5) % 1) - .5) * math.tau / b / 1.6) ** 2) for p, q, w, b, d in dents); return (-1.08 + 2.16 * u, r * math.cos(a), r * math.sin(a))
    t.sheet(f, 40, 48, ME, .02); [ringx(t, x, .297, .016, ME2) for x in (-.98, -.35, .42, 1.0)]
    t.tube([(-1.09, 0, 0), (-1.075, 0, 0)], .285, ME2, 32, (0, 1, 0)); t.tube([(-1.10, 0, 0), (-1.08, 0, 0)], .15, ME, 28, (0, 1, 0)); t.tube([(1.0, 0, 0), (1.02, 0, 0)], .28, DK, 32, (0, 1, 0)); ringx(t, 1.08, .285, .022, ME2)
    for i in range(10): a = math.tau * i / 10; [t.ball((x, .305 * math.cos(a), .305 * math.sin(a)), .014, ME2, seg=8, rings=5) for x in (-.90, .92)]
@prop
def TubeDashed(t):   # lies on the ground, seen from above
    p = [(x, -.3) for x in (-1.1, 1.1)] + [(x, .3) for x in (1.1, -1.1)]; dashed(t, [(x, y, .02) for x, y in p], .018, 'b3121a', .12, .075); dashed(t, [(1.1 + .10 * math.cos(a), .3 * math.sin(a), .02) for a in [math.tau * i / 24 for i in range(24)]], .012, 'b3121a', .095, .05)
@prop
def MudFlat(t): t.poly(K.blob(0, 0, 1.7, .95, 11), .012, '7a5636', 'xy', (0, 0, .008)); t.poly(K.blob(.05, 0, 1.45, .75, 12), .012, '8d6642', 'xy', (0, 0, .013)); [t.poly(K.blob(x, y, r, r * .5, 3 + i, 20), .006, '5f4229', 'xy', (0, 0, .020)) for i, (x, y, r) in enumerate(((-1.1, .3, .16), (1.0, -.4, .2), (.4, .5, .12), (-.6, -.5, .13)))]
W_, D_, H_, RD = 1.9, 1.4, 1.16, 1.95   # house: wide, deep, wall, ridge. Front wall y=-.70, door hole x -.28..28 z 0..1.04
@prop
def ToyHouse(t):   # door is separate (Door), hole decal goes at HOLE below
    w, w2 = 'f2dfb6', '9b6a3c'; y = -D_ / 2; t.box((-.615, y, H_ / 2), (.67, .06, H_), w, .005); t.box((.615, y, H_ / 2), (.67, .06, H_), w, .005); t.box((0, y, 1.10), (.60, .06, .12), w, .004)
    t.box((0, -y, H_ / 2), (W_, .06, H_), 'd9c396', .005); [t.box((s * W_ / 2, 0, H_ / 2), (.06, D_, H_), 'e6d1a4', .005) for s in (-1, 1)]; [t.poly([(-D_ / 2, 0), (D_ / 2, 0), (0, .74)], .06, 'e6d1a4', 'xz', (0, 0, 0), None) if 0 else t.add([(s * .95 + a, p, q) for a in (-.03, .03) for p, q in ((-D_ / 2, H_ - .01), (D_ / 2, H_ - .01), (0, RD - .06))], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], 'e6d1a4', 'x', outline=False) for s in (-1, 1)]
    L = math.hypot(.87, .92); a = math.atan2(.92, .87)
    for s in (-1, 1): t.box((0, s * .435, RD - .46 + .01), (W_ + .30, L + .02, .06), 'b5543a', .01, Matrix.Rotation(-s * a, 3, 'X')); [t.box((x, s * .435 + s * .028 * math.sin(a), RD - .45 + .03 * math.cos(a)), (.03, L, .025), '98432d', .003, Matrix.Rotation(-s * a, 3, 'X')) for x in [(-1.0 + .25 * i) for i in range(9)]]
    t.tube([(-1.1, 0, RD + .02), (1.1, 0, RD + .02)], .045, '98432d', 10); [t.box((x, y - .035, .52), (.05, .04, 1.08), w2, .004) for x in (-.305, .305)]; t.box((0, y - .035, 1.065), (.66, .04, .05), w2, .004)
    for x in (-.64, .64): t.box((x, y - .035, .66), (.36, .03, .36), w2, .004); t.box((x, y - .045, .66), (.29, .03, .29), '9fd0e6', .003); t.box((x, y - .062, .66), (.02, .02, .30), w2, .002); t.box((x, y - .062, .66), (.30, .02, .02), w2, .002)
ROOFA = math.degrees(math.atan2(.92, .87)); HOLE = (.42, -.47, 1.505)
@prop
def Door(t): t.box((.275, 0, .515), (.54, .045, 1.02), '1f3a7a', .006); [t.box((.275, -.026, z), (.38, .012, h), '2c4d99', .003) for z, h in ((.78, .34), (.30, .40))]; t.ball((.47, -.05, .52), .028, 'e2a21a', seg=12, rings=8); t.ball((.47, .05, .52), .028, 'e2a21a', seg=12, rings=8)   # hinge at 0, goes to +X
@prop
def RkA(t): t.lathe([(.10, -.16), (.13, -.17), (.09, -.05), (.05, 0)], DK, seg=24); t.lathe([(.20, 0), (.22, .03), (.22, 1.2), (.05, 1.2)], WH, seg=32); [t.lathe([(.222, z), (.224, z + .01), (.224, z + .05), (.222, z + .06)], GR, seg=32) for z in (.10, .60, 1.08)]; [t.poly([(.20, .02), (.38, -.10), (.38, .08), (.20, .38)], .025, GR, 'xz', (0, 0, 0), Matrix.Rotation(math.radians(a), 3, 'Z')) for a in (20, 110, 200, 290)]
@prop
def RkB(t): t.lathe([(.08, -.10), (.10, -.11), (.07, -.02), (.04, 0)], DK, seg=20); t.lathe([(.19, 0), (.218, .02), (.218, .68), (.18, .70), (.04, .70)], WH, seg=32); [t.lathe([(.220, z), (.222, z + .01), (.222, z + .04), (.220, z + .05)], GR, seg=32) for z in (.08, .55)]
@prop
def RkC(t): t.lathe([(.06, -.08), (.08, -.09), (.05, -.01), (.03, 0)], DK, seg=20); t.lathe([(.16, 0), (.20, .03), (.20, .40), (.17, .42), (.03, .42)], WH, seg=32); t.lathe([(.202, .20), (.204, .21), (.204, .25), (.202, .26)], GR, seg=32)
@prop
def RkNose(t):   # right half of the nose, foot at 0, opens about Y
    pr = [(.20, 0), (.215, .10), (.21, .25), (.17, .42), (.10, .55), (.02, .62)]; P = smooth(pr, 14); t.sheet(lambda u, v: (max(.004, P[round(u * 14)].x) * math.sin(math.pi * v), -max(.004, P[round(u * 14)].x) * math.cos(math.pi * v), P[round(u * 14)].y), 14, 16, WH, .02, back=GR)
@prop
def SatBody(t): t.box((0, 0, 0), (.30, .26, .34), 'e2b04a', .015); [t.box((0, -.135, z), (.24, .01, .02), 'c08f2c', .002) for z in (-.10, 0, .10)]; t.tube([(0, 0, .17), (0, 0, .25)], .02, ME2, 8); t.lathe([(.01, .25), (.10, .28), (.15, .345), (.135, .345), (.01, .285)], WH, seg=24); t.tube([(0, 0, .27), (0, 0, .39)], .008, DK, 6); t.ball((0, 0, .39), .02, 'd2232a', seg=10, rings=7)
@prop
def SatPanel(t):   # from 0 to +X
    t.box((.06, 0, 0), (.12, .03, .03), ME2, .004); t.box((.42, 0, 0), (.62, .025, .28), GR, .005); [t.box((.18 + .16 * i, s * .014, z), (.14, .008, .12), '2f5fa8', .003) for i in range(4) for z in (-.066, .066) for s in (-1, 1)]
@prop
def Saucer(t):
    t.lathe([(.12, .02), (.30, .0), (.55, .08), (.74, .16), (.76, .19), (.72, .22), (.45, .29), (.30, .31)], ME, seg=40); t.lathe([(.76, .175), (.775, .19), (.76, .205)], ME2, seg=40); t.lathe([(.31, .30), (.30, .40), (.25, .50), (.15, .57), (.01, .59)], 'a8e0ea', seg=30); [t.ball((.63 * math.cos(a), .63 * math.sin(a), .245), .035, ('f6b73c', 'e8413c', '39a85a')[i % 3], seg=10, rings=7) for i, a in enumerate([math.tau * i / 12 + .26 for i in range(12)])]; [t.tube([(.35 * math.cos(a), .35 * math.sin(a), .06), (.44 * math.cos(a), .44 * math.sin(a), -.12)], .02, ME2, 8) for a in (math.radians(q) for q in (30, 150, 270))]
@prop
def Pin(t): t.tube([(0, 0, 0), (0, 0, .30)], [.006, .014], ME2, 8); t.ball((0, 0, .38), .11, 'd2232a', seg=18, rings=12); t.ball((-.03, -.07, .43), .025, 'f7a7a0', seg=8, rings=6)
@prop
def Cup(t): t.lathe([(.03, 0), (.042, .01), (.052, .075), (.046, .075), (.036, .02), (.004, .015)], 'fffdf5', seg=18); t.tube([(.05 + .024 * math.sin(a), 0, .04 + .022 * math.cos(a)) for a in [math.pi * i / 8 for i in range(9)]], .007, 'fffdf5', 7, (0, 1, 0)); t.lathe([(.0485, .045), (.0515, .05), (.0525, .06), (.051, .065)], 'd2232a', seg=18)
@prop
def Tea(t): t.poly(circle(.043, 16), .004, '9c5a22', 'xy')
@prop
def Blanket(t): t.sheet(lambda u, v: (u + .0, -.5 * math.cos(math.pi * v) * (1 + .03 * math.sin(u * 25)), (math.sin(math.pi * v) ** .55) * (1 - .05 * math.sin(u * 14 + v * 3))), 24, 18, '6f8fc9', .03); [t.sheet(lambda u, v, x=x: (x + .05 * u, -.505 * math.cos(math.pi * v), 1.02 * math.sin(math.pi * v) ** .55), 2, 18, 'f1ead8', .03) for x in (.04, .16)]   # 1 x 1 x 1 tunnel from 0 to +X; stretch
@prop
def Pillow(t): t.ball((0, 0, 0), (.17, .20, .07), 'fffdf5', seg=20, rings=12)
@prop
def Telescope(t):   # 90 high on three legs, looks to -X and up
    R = Matrix.Rotation(math.radians(25), 3, 'Y'); c = V((0, 0, .72)); [t.tube([c, (.24 * math.cos(a), .24 * math.sin(a), 0)], .014, '7a4a22', 8, (0, 1, .1)) for a in (.5, 2.6, 4.7)]; t.tube([c + R @ V((x, 0, .05)) for x in (-.40, .12)], .065, '2f5fa8', 18, (0, 1, 0)); t.tube([c + R @ V((x, 0, .05)) for x in (.12, .34)], .045, 'e2a21a', 16, (0, 1, 0)); t.tube([c + R @ V((x, 0, .05)) for x in (-.43, -.38)], .078, 'e2a21a', 18, (0, 1, 0)); t.ball(c, .035, DK)
@prop
def Wires(t):   # copper wires out of 0 to +X
    r = random.Random(4)
    for i in range(5): a = math.tau * i / 5; y, z = .11 * math.cos(a), .11 * math.sin(a); t.tube(smooth([(0, y, z), (.14, y * 1.5, z * 1.5), (.26, y * 2.0 + .05, z * 1.6 + .06), (.30, y * 1.5 - .05, z * 2.0 + .10), (.40, y * 2.3, z * 2.2 + (.05 if z > 0 else -.02))], 14), .013, ('c8692c', 'dd8443')[i % 2], 7, (.1, .3, 1))
@prop
def Roller(t): t.tube([(0, -.95, .09), (0, .95, .09)], .09, 'bd8c54', 14, (1, 0, 0))
@prop
def Plate(t): t.box((0, 0, .02), (.60, .30, .035), '8f9aa5', .008)
@prop
def Panel(t): t.box((.36, 0, 0), (.72, .03, .34), GR, .005); [t.box((.09 + .18 * i, s * .017, z), (.16, .008, .15), '2f5fa8', .003) for i in range(4) for z in (-.08, .08) for s in (-1, 1)]   # station wing 0 to +X
@prop
def Moth(t): [t.poly([(0, 0), (m * .10, .09), (m * .14, .02), (m * .08, -.03), (m * .09, -.09), (0, -.03)], .006, 'a89c8c') for m in (-1, 1)]; t.tube([(0, -.01, -.05), (0, -.01, .05)], .012, '6f6456', 8)
@prop
def Radio(t): t.box((0, 0, .32), (.95, .34, .64), '8a4b2a', .05); t.box((-.20, -.175, .32), (.44, .02, .46), 'e8d3a2', .02); [t.box((-.20, -.19, .16 + .08 * i), (.40, .012, .02), 'b99a63', .003) for i in range(5)]; t.poly(circle(.13, 24, (.26, .42)), .03, 'fffdf5', at=(0, -.18, 0)); t.box((.26, -.20, .46), (.012, .01, .10), 'd2232a', .001); [t.ball((x, -.19, .16), .045, 'e2a21a') for x in (.17, .35)]; t.tube([(.40, .05, .62), (.62, .05, 1.25)], .012, ME2, 8); t.ball((.62, .05, 1.25), .025, 'd2232a')

@prop
def Fist(t):   # thumbs-up of the person's left hand, seen from -Y: round fist, four folded fingers, one upright thumb; middle of the fist at 0, about 21 high
    C, L = '1f3a7a', '10204a'; t.ball((.004, .012, 0), (.056, .046, .058), C, seg=26, rings=16)
    for i in range(4):
        z = .039 - .026 * i; w = (.046, .050, .048, .040)[i]; t.tube(smooth([(.034, -.020, z), (.006, -.044, z), (-.030, -.040, z), (-w - .004, -.012, z)], 14), .0145, C, 12, (0, 0, 1)); t.ball((-w - .002, -.012, z), .0145, C, seg=12, rings=8)
    [t.tube(smooth([(.030, -.036, z), (.004, -.053, z), (-.030, -.048, z), (-.050, -.026, z)], 14), .0032, L, 8, (0, 0, 1)) for z in (.026, .0, -.026)]
    t.tube([(.012, -.006, .030), (.007, -.009, .060), (.004, -.009, .085), (.007, -.007, .110), (.014, -.004, .134)], [.030, .027, .025, .0235, .022], C, 18, (0, 1, 0)); t.ball((.014, -.004, .134), .022, C, seg=16, rings=10)
@prop
def Prawn(t):   # giant river prawn, side view from -Y, about 1.5 tall with claws, grip (middle of the body) at 0, head up
    B, B2, C_, E_ = '6f9fe0', 'a9c8f2', '2456c8', 'f08a4b'; P = smooth([(.42, 0, -.60), (.16, 0, -.60), (-.06, 0, -.42), (-.13, 0, -.12), (-.10, 0, .14), (.02, 0, .40), (.16, 0, .60)], 36)
    for i in range(7): p = P[3 + i * 3]; t.ball(p, (.085 + .011 * i,) * 3, B if i % 2 else B2, seg=16, rings=10)
    t.tube([P[k] for k in range(21, 37)], [.150, .158, .162, .162, .160, .156, .150, .142, .132, .120, .106, .090, .072, .052, .034, .012], B, 16, (0, 1, 0)); t.tube([(.13, 0, .56), (.24, 0, .74), (.30, 0, .92)], [.03, .018, .004], E_, 8)
    [t.poly([(0, 0), (.20, a), (.24, a + .09), (.02, .05)], .02, E_, at=(.40, .03 * s, -.62)) for s, a in ((-1, -.10), (1, .02), (0, .10))]
    for s in (-1, 1):
        t.tube(smooth([(.10, s * .09, .36), (.36, s * .15, .34), (.52, s * .16, .60), (.50, s * .15, .92)], 16), .030, C_, 9, (0, 1, 0)); t.tube([(.50, s * .15, .90), (.47, s * .15, 1.02), (.50, s * .15, 1.18)], [.045, .042, .006], C_, 9, (0, 1, 0)); t.tube([(.50, s * .15, .94), (.57, s * .15, 1.04), (.54, s * .15, 1.17)], [.03, .028, .005], C_, 9, (0, 1, 0))
        t.tube([(.14, s * .10, .58), (.17, s * .15, .63)], .016, '17100c', 7); t.ball((.17, s * .16, .64), .052, 'fffdf5'); t.ball((.19, s * .200, .645), .030, '17100c'); t.tube(smooth([(.20, s * .04, .66), (.02, s * .10, 1.0), (-.34, s * .14, 1.12), (-.62, s * .15, .86)], 16), .008, E_, 6, (0, 1, 0))
        for i in range(4): q = P[14 + i * 4]; t.tube([(q.x + .06, s * .08, q.z), (q.x + .24, s * .12, q.z - .03), (q.x + .29, s * .12, q.z - .15)], [.018, .014, .005], E_, 7, (0, 1, 0))

# ---- serious version
@prop
def EvidenceBoard(t):   # cork 2.0 x 2.4, foot of the cork at z=.40; front at y=0
    t.box((0, .035, 1.60), (2.0, .05, 2.4), 'c39a68', .004); [t.box((s * 1.03, .03, 1.60), (.07, .09, 2.54), '6b4a2c', .012) for s in (-1, 1)]; [t.box((0, .03, z), (2.13, .09, .07), '6b4a2c', .012) for z in (.37, 2.83)]; [t.box((s * .80, .09, .55), (.08, .08, 1.10), '573b22', .01) for s in (-1, 1)]; [t.box((s * .80, .09, .03), (.10, .62, .06), '573b22', .01) for s in (-1, 1)]
@prop
def Torch(t):   # grip at 0, light end at +Z, 19 long
    t.tube([(0, 0, -.07), (0, 0, .055)], .0165, '343b44', 16); t.lathe([(.0165, .05), (.030, .085), (.031, .115), (.026, .118), (.004, .112)], 'c79a45', seg=22); t.poly(circle(.026, 20), .004, 'fff3cf', 'xy', (0, 0, .117)); t.box((0, -.017, .02), (.010, .008, .026), 'c79a45', .002)
@prop
def Desk(t): t.box((0, 0, .40), (1.5, .72, .05), '6b4a2c', .01); [t.box((x, y, .19), (.06, .06, .38), '573b22', .006) for x in (-.68, .68) for y in (-.30, .30)]   # top at z=.425
@prop
def Pencil(t): t.tube([(0, 0, -.05), (0, 0, .09)], .0075, 'd9a441', 8); t.tube([(0, 0, -.05), (0, 0, -.075)], [.0075, .001], 'e8d3a2', 8)

# ================= episode 3: ships. 1 unit = 50 m on the big ship: 3.54 long (177 m), .54 wide; bow to +X; z=0 is the water line
def half(x, z, L=1.77, B=.27):   # half width of the hull at length x and height z (sharp flared bow, round stern)
    u = (x + L) / (2 * L); b = B; f = max(0, (u - (.80 + .05 * max(0, z) / .3)) / (1 - (.80 + .05 * max(0, z) / .3))); b *= max(.02, 1 - f ** 1.8 * (1.0 if z > .12 else 1.04)); return b * (1 - .30 * max(0, 1 - u / .06) ** 2) * (1 if z > -.05 else .92)
def hull(t, zs, cols, L, B, n=60, sheer=lambda u: 0, rake=.16):   # bands between the heights zs; cols[i] = colour of band i
    xs = [-1 + 2 * (i / n) for i in range(n + 1)]; H = zs[-1]
    P = lambda i, z, s: (xs[i] * L + rake * L * .35 * max(0, xs[i]) ** 6 * (z / H) , s * half(xs[i] * 1.77, z * .3 / H, 1.77, B), z + sheer(i / n) * (z / H if z > 0 else 0))
    for k, (a, b) in enumerate(zip(zs, zs[1:])):
        for s in (-1, 1):
            v = [P(i, z, s) for i in range(n + 1) for z in (a, b)]; f = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]; f = f if s < 0 else [q[::-1] for q in f]; b0 = len(t.V); t.V += [V(q) for q in v]; t.F += [tuple(j + b0 for j in q) for q in f]; t.M += [t.mat(cols[k])] * n; t.W += [{}] * len(v)
        v = [P(0, z, s) for z in (a, b) for s in (-1, 1)]; b0 = len(t.V); t.V += [V(q) for q in v]; t.F += [tuple(j + b0 for j in (0, 2, 3, 1))]; t.M += [t.mat(cols[k])]; t.W += [{}] * 4
    return P, xs
def deck(t, P, xs, z, m, i0=0, i1=None):
    i1 = i1 or len(xs) - 1; v = [P(i, z, s) for i in range(i0, i1 + 1) for s in (-1, 1)]; b0 = len(t.V); t.V += [V(q) for q in v]; n0 = len(t.F); t.F += [tuple(j + b0 for j in (2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))[::-1] for i in range(i1 - i0)]; t.M += [t.mat(m)] * (i1 - i0); t.W += [{}] * len(v); t._mark(n0)
@prop
def BigShip(t):
    H1, H2, RU, WB, DKc = '3d4f63', '46596e', '7c4a34', 'cfcabd', '6e4a3c'; sh = lambda u: .10 * max(0, (u - .80) / .20) ** 1.5; r = random.Random(12)
    P, xs = hull(t, [-.16, .03, .06, .34], ['6d2f2a', '8a4034', H1], 1.77, .27, 72, sh); deck(t, P, xs, .335, DKc)
    for s in (-1, 1):   # rim, rust streaks and holes for the anchor
        t.tube([P(i, .345, s) for i in range(0, 73, 2)], .009, '8d98a3', 6)
        for i in range(34):
            k = r.randint(4, 60); x, y, z = P(k, .335, s); h = r.uniform(.05, .22); w = r.uniform(.006, .02); t.box((x, y + s * .001, z - h / 2 - .012), (w, .006, h), RU if i % 3 else '5f3626', .001)
        x, y, z = P(66, .25, s); t.ball((x, y, z), (.03, .014, .03), '1d232b'); t.box((x - .005, y + s * .012, z - .05), (.02, .012, .08), RU, .002)
    for i in range(7):   # empty hatch covers, no containers
        x = -.86 + .33 * i; w = .40 if x < .85 else .30; t.box((x, 0, .362), (.27, w, .05), '7f8a86' if i % 2 else '78837f', .006); [t.box((x + q, 0, .391), (.012, w - .03, .008), '5e6764', .001) for q in (-.09, 0, .09)]; t.box((x + .165, 0, .37), (.022, w, .10), '59636d', .003)
    # white house at the stern, bridge, funnel, mast
    for z, (lx, ly) in zip((.40, .52, .64, .76), ((.40, .46), (.36, .44), (.34, .42), (.32, .40))):
        t.box((-1.36, 0, z), (lx, ly, .115), WB, .006); t.box((-1.36, 0, z + .058), (lx + .03, ly + .03, .012), '9c988c', .002); [t.box((-1.36 + lx / 2 + .002, -ly / 2 + .05 + (ly - .10) * j / 5, z), (.008, .030, .036), '20262e', .001) for j in range(6)]; [t.box((-1.36 - lx / 2 + .05 + (lx - .1) * j / 3, s * (ly / 2 + .002), z), (.030, .008, .036), '20262e', .001) for j in range(4) for s in (-1, 1)]
    t.box((-1.34, 0, .88), (.24, .56, .10), WB, .006); t.box((-1.218, 0, .89), (.008, .50, .044), '20262e', .001); t.box((-1.34, 0, .935), (.27, .59, .012), '9c988c', .002); t.box((-1.62, 0, .56), (.15, .18, .42), '5b4a44', .02); t.box((-1.62, 0, .70), (.156, .186, .06), '9a6a4a', .015)
    t.tube([(-1.36, 0, .94), (-1.36, 0, 1.20)], .012, '8d98a3', 8); t.box((-1.36, 0, 1.08), (.02, .22, .014), '8d98a3', .002); t.tube([(1.42, 0, .38), (1.42, 0, .74)], .012, '8d98a3', 8); t.box((1.42, 0, .62), (.016, .10, .016), '8d98a3', .002)
    [t.box((1.30, s * .07, .41), (.09, .06, .07), '4a5560', .01) for s in (-1, 1)]; [t.tube([(1.62, s * .035, .42), (1.62, s * .035, .47)], .016, '4a5560', 10) for s in (-1, 1)]
@prop
def Tug(t):   # 3.0 long; people of size .5 stand on the back deck at z=.32
    O, W = '2f5b73', 'd9d5c8'; sh = lambda u: .16 * max(0, (u - .55) / .45) ** 1.6; P, xs = hull(t, [-.20, .04, .09, .36], ['6d2f2a', '20262e', O], 1.40, .46, 48, sh, .10); deck(t, P, xs, .32, '7a5a48')
    for s in (-1, 1): t.tube([P(i, .37, s) for i in range(0, 49, 2)], .035, '20262e', 8); [t.lathe([(.05, -.03), (.10, -.03), (.10, .03), (.05, .03)], '20262e', seg=16) if 0 else t.ball((P(i, .22, s)[0], P(i, .22, s)[1] + s * .02, .22), (.075, .035, .085), '20262e') for i in (10, 17, 24, 31)]
    t.box((.42, 0, .55), (.86, .56, .46), W, .02); t.box((.46, 0, .90), (.54, .48, .30), W, .02); t.box((.735, 0, .93), (.012, .40, .13), '20262e', .002); [t.box((.46 + q, s * .243, .93), (.14, .012, .13), '20262e', .002) for q in (-.15, .06, .20) for s in (-1, 1)]; t.box((.46, 0, 1.06), (.62, .56, .03), O, .006)
    [t.ball((.12 + .25 * i, s * .283, .58), (.05, .012, .05), '20262e') for i in range(4) for s in (-1, 1)]; t.tube([(.02, 0, .78), (.0, 0, 1.12)], .09, 'b5683c', 16); t.tube([(.0, 0, 1.06), (-.002, 0, 1.13)], .094, '20262e', 16)
    t.tube([(.46, 0, 1.06), (.46, 0, 1.55)], .015, '8d98a3', 8); t.box((.46, 0, 1.34), (.02, .26, .02), '8d98a3', .002); t.ball((.46, 0, 1.56), .03, 'ffe9b0'); t.tube([(-.62, -.10, .42), (-.62, .10, .42)], .09, '59636d', 16); [t.box((-.62, s * .13, .40), (.24, .03, .22), '4a5560', .01) for s in (-1, 1)]
@prop
def FishBoat(t):   # wooden boat 2.6 long, benches at z=.20
    P, xs = hull(t, [-.14, .05, .24], ['6b4a2c', '8a5f3a'], 1.25, .40, 40, lambda u: .26 * abs(2 * u - 1) ** 2.6, .12); deck(t, P, xs, .06, '9b7348')
    for s in (-1, 1): t.tube([P(i, .245, s) for i in range(0, 41)], .022, '573b22', 8)
    for s in (-1, 1): b0 = 0; v = [P(i, z, s * .94) for i in range(41) for z in (.05, .24)]; f = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(40)]; b0 = len(t.V); t.V += [V(q) for q in v]; t.F += [tuple(j + b0 for j in (q if s > 0 else q[::-1])) for q in f]; t.M += [t.mat('a57a4c')] * 40; t.W += [{}] * len(v)
    [t.box((x, 0, .18), (.16, .66, .04), 'b98a58', .006) for x in (-.62, .52)]; t.box((-1.02, 0, .30), (.18, .22, .16), '59636d', .02)
def sea(t, amp, m, seed, n=120, w=40.):   # rolling water, w x w, soft waves
    r = random.Random(seed); K = [(r.uniform(-1, 1), r.uniform(.4, 1.6), r.uniform(0, 6.3), r.uniform(.4, 1)) for _ in range(9)]; v = []
    for i in range(n + 1):
        for j in range(n + 1): x, y = w * (i / n - .5), w * (j / n - .5); v.append((x, y, amp * sum(h * math.sin(a * x * 2.2 + b * y * 2.2 + p) for a, b, p, h in K) / 3))
    b0 = len(t.V); t.V += [V(q) for q in v]; f = [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)]; t.F += [tuple(k + b0 for k in q) for q in f]; t.M += [t.mat(m)] * len(f); t.W += [{}] * len(v)
@prop
def SeaA(t): sea(t, .055, '2b4d72', 3)
@prop
def SeaB(t): sea(t, .055, '34597f', 8)
@prop
def Rod(t): t.tube([(0, 0, 0), (0, 0, 1)], 1., '2a2622', 8)
@prop
def Pitch(t): t.poly([(-.336, -.519), (.336, -.519), (.336, .519), (-.336, .519)], .012, '4f9a55', 'xy', (0, 0, .006)); [t.box((0, y, .014), (.64, .010, .004), 'f4f2ec', .001) for y in (-.505, 0, .505)]; [t.box((x, 0, .014), (.010, 1.01, .004), 'f4f2ec', .001) for x in (-.322, .322)]; t.tube([(.09 * math.cos(a), .09 * math.sin(a), .014) for a in [math.tau * i / 24 for i in range(25)]], .005, 'f4f2ec', 5, (0, 0, 1)); [t.box((x, s * .40, .014), (w, h, .004), 'f4f2ec', .001) for s in (-1, 1) for x, w, h in ((0, .40, .008), (-.196, .008, .20), (.196, .008, .20))]
@prop
def PitchHalf(t): t.poly([(-.336, 0), (.336, 0), (.336, .519), (-.336, .519)], .012, '4f9a55', 'xy', (0, 0, .006)); [t.box((0, y, .014), (.64, .010, .004), 'f4f2ec', .001) for y in (.005, .505)]; [t.box((x, .26, .014), (.010, .5, .004), 'f4f2ec', .001) for x in (-.322, .322)]; [t.box((x, .40, .014), (w, h, .004), 'f4f2ec', .001) for x, w, h in ((0, .40, .008), (-.196, .008, .20), (.196, .008, .20))]
@prop
def RingM(t): t.tube([(.5 * math.cos(a), .5 * math.sin(a), 0) for a in [math.tau * i / 40 for i in range(41)]], .007, 'ffe2aa', 6, (0, 0, 1))
# ---- the Emu War: emu in five pieces (faces +X, 1.05 high), gun, truck, crates, wheat, fence
E1_, E2_, E3_, SK_ = '7b624b', '977c60', '58453a', '6a7078'
@prop
def EmuBody(t):
    t.ball((0, 0, .66), (.30, .185, .175), E1_, seg=22, rings=14); t.ball((-.17, 0, .62), (.20, .165, .16), E2_, seg=18, rings=12); t.ball((.17, 0, .67), (.16, .135, .14), E1_, seg=18, rings=12); r = random.Random(4)
    for i in range(64):
        a = r.uniform(-1.9, 1.9); x = r.uniform(-.27, .20); k = math.sqrt(max(.05, 1 - (x / .33) ** 2)); y, z = .185 * k * math.sin(a), .66 + .165 * k * math.cos(a); t.tube([(x, y, z), (x - .07, y * 1.10, z - .035), (x - .13, y * 1.13, z - .10)], [.018, .015, .002], (E1_, E2_, E3_)[i % 3], 6)
    for i in range(14): y = -.10 + .20 * i / 13; t.tube([(-.27, y, .64), (-.37, y * 1.3, .56), (-.41, y * 1.4, .42)], [.026, .02, .003], (E2_, E3_)[i % 2], 6)
@prop
def EmuNeck(t):   # turning point at the shoulder
    P = smooth([(-.05, 0, -.06), (.03, 0, .08), (.045, 0, .22), (.03, 0, .36), (.06, 0, .44)], 16); t.tube(P, [.095 - .062 * min(1, i / 9) for i in range(17)], E3_, 14); t.tube(P[8:14], [.034] * 6, '5d7c94', 12)
    t.ball((.075, 0, .465), (.062, .046, .046), E3_, seg=16, rings=10); t.tube([(.11, 0, .465), (.155, 0, .455), (.195, 0, .438)], [.030, .020, .004], '2e2a28', 10); [t.ball((.092, s * .040, .478), (.015, .010, .015), 'd9862f', seg=10, rings=7) for s in (-1, 1)]; [t.ball((.096, s * .047, .479), (.007, .006, .008), '14110f', seg=8, rings=6) for s in (-1, 1)]
    for i in range(9): a = -1 + 2 * i / 8; t.tube([(.06, .02 * a, .505), (.03, .035 * a, .54), (.0, .045 * a, .535)], [.008, .006, .001], '241c17', 5)
@prop
def EmuThigh(t): t.tube([(.01, 0, .03), (.0, 0, -.07), (-.035, 0, -.17), (-.05, 0, -.23)], [.075, .07, .038, .022], E2_, 12)
@prop
def EmuShin(t):
    t.tube([(0, 0, .01), (.03, 0, -.15), (.045, 0, -.275)], [.022, .017, .019], SK_, 10); [t.tube([(.035, 0, -.275), (.085, y * .6, -.283), (.135, y, -.286)], [.018, .015, .006], SK_, 7) for y in (-.05, 0, .05)]
@prop
def Gun(t):   # Lewis gun on a stand, turning point = 0, barrel to +X; stand separate
    K, W = '2c3138', '6b4a2c'; t.tube([(-.10, 0, 0), (.46, 0, 0)], .042, K, 16); t.tube([(.46, 0, 0), (.62, 0, 0)], .018, K, 12); t.box((-.18, 0, -.005), (.22, .06, .085), K, .01); t.lathe([(.005, .05), (.125, .05), (.125, .085), (.11, .10), (.005, .10)], '3b424b', at=(-.12, 0, 0), seg=30); t.poly([(-.28, .03), (-.28, -.03), (-.50, -.10), (-.52, .02)], .045, W); t.box((-.24, 0, -.08), (.035, .035, .10), W, .008); t.box((.55, 0, .035), (.012, .010, .035), K, .002)
@prop
def GunStand(t): [t.tube([(0, 0, .56), (.26 * math.cos(a), .26 * math.sin(a), 0)], .014, '4a4336', 8) for a in (0, 2.1, 4.2)]; t.tube([(0, 0, .50), (0, 0, .60)], .022, '2c3138', 10)
@prop
def Truck(t):   # 1930s open truck, 2.8 long, nose +X; bed top z=.52
    G, D_, B = '6f7a4e', '555f3b', '7a5a3a'; t.box((-.62, 0, .47), (1.42, .92, .08), B, .01); [t.box((-.62, s * .45, .62), (1.42, .03, .20), B, .006) for s in (-1, 1)]; t.box((-1.32, 0, .62), (.03, .92, .20), B, .006); t.box((.34, 0, .62), (.50, .84, .46), G, .03); [t.tube([(x, s * .39, .82), (x, s * .39, 1.22)], .018, D_, 8) for x in (.12, .55) for s in (-1, 1)]; t.box((.33, 0, 1.25), (.62, .90, .05), D_, .02)
    t.box((.92, 0, .64), (.70, .56, .38), G, .06); t.box((1.28, 0, .62), (.03, .50, .38), '2c3138', .01); [t.box((1.30, y, .62), (.015, .02, .34), '8d98a3', .003) for y in (-.18, -.09, 0, .09, .18)]; [t.ball((1.27, s * .34, .72), (.05, .07, .07), 'f0e2b8') for s in (-1, 1)]; [t.tube(smooth([(.60, s * .42, .42), (.74, s * .43, .56), (.96, s * .43, .60), (1.18, s * .43, .50), (1.28, s * .43, .34)], 12), .055, D_, 8) for s in (-1, 1)]; t.box((.0, 0, .36), (2.4, .40, .10), '2c3138', .01)
@prop
def Wheel(t): f = lambda r, w, m: t.tube([(0, -w, 0), (0, w, 0)], r, m, 26, (1, 0, 0)); f(.25, .06, '23262b'); f(.17, .064, '8a8468'); f(.05, .08, '2c3138'); [t.box((.11 * math.cos(a), 0, .11 * math.sin(a)), (.03, .135, .03), '4a4a3a', .004) for a in [math.tau * i / 6 for i in range(6)]]
@prop
def Crate(t): t.box((0, 0, .15), (.46, .30, .28), 'a57a4c', .01); [t.box((0, s * .153, z), (.46, .012, .05), '7a5a3a', .003) for s in (-1, 1) for z in (.04, .26)]; [t.box((x, s * .153, .15), (.05, .013, .26), '7a5a3a', .003) for s in (-1, 1) for x in (-.2, .2)]
@prop
def Rounds(t): [t.tube([(-.17 + .049 * i, y, .28), (-.17 + .049 * i, y, .36), (-.17 + .049 * i, y, .40)], [.016, .016, .003], 'c79a45', 8) for i in range(8) for y in (-.09, -.03, .03, .09)]
@prop
def Wheat(t):   # 1.6 x 1.6 patch, about .42 high
    r = random.Random(7)
    for i in range(150): x, y, h, a = r.uniform(-.8, .8), r.uniform(-.8, .8), r.uniform(.30, .44), r.uniform(-.05, .09); c = ('d9b25a', 'c99c44', 'e4c376')[i % 3]; t.tube([(x, y, 0), (x + a * .4, y, h * .7), (x + a, y, h)], [.006, .005, .005], c, 4); t.tube([(x + a, y, h - .01), (x + a * 1.3, y, h + .05), (x + a * 1.7, y, h + .10)], [.010, .014, .002], c, 5)
@prop
def Bush(t): r = random.Random(3); [t.ball((r.uniform(-.3, .3), r.uniform(-.2, .2), .10 + r.uniform(0, .12)), (r.uniform(.14, .22),) * 3, ('7d8552', '6d7648', '8c9060')[i % 3]) for i in range(9)]
@prop
def Fence(t): [t.tube([(x, 0, 0), (x, 0, .62)], .022, '7a6248', 8) for x in (-1, 0, 1)]; [t.tube([(-1, -.02, z), (1, -.02, z)], .005, '59636d', 5) for z in (.18, .36, .54)]
@prop
def Tree(t):   # dry gum tree
    t.tube([(0, 0, 0), (.05, 0, .7), (-.03, 0, 1.4)], [.09, .07, .045], 'cbbda6', 10); [t.tube([(0, 0, .9 + .1 * i), (a * .5, b * .3, 1.5 + .1 * i)], [.04, .015], 'cbbda6', 7) for i, (a, b) in enumerate(((1, .5), (-1, -.4), (.4, -1)))]; r = random.Random(5); [t.ball((r.uniform(-.7, .7), r.uniform(-.4, .4), 1.65 + r.uniform(-.2, .3)), (r.uniform(.22, .36), r.uniform(.2, .3), r.uniform(.12, .2)), ('7f8a5c', '6f7a50')[i % 2]) for i in range(11)]

# ---- Meat Rain: meat pieces (about .2 long, bottom at 0), soap pot, vulture, microscope, dish
def meat(t, seed, c1, c2, fat):
    r = random.Random(seed); t.ball((0, 0, .032), (.100, .072, .034), c1, seg=20, rings=12)
    for i in range(4): a = i * 1.6 + r.uniform(-.3, .3); t.ball((.062 * math.cos(a), .042 * math.sin(a), .030 + r.uniform(-.004, .008)), (r.uniform(.038, .055), r.uniform(.032, .044), .030), (c1, c2)[i % 2], seg=16, rings=10)
    for i in range(2): y = -.022 + .042 * i; t.tube(smooth([(-.075, y, .052), (-.03, y + .016, .068), (.02, y - .008, .069), (.070, y + .012, .054)], 12), [.004, .007, .008, .009, .009, .008, .008, .007, .008, .007, .006, .005, .003], fat, 7)
@prop
def Meat1(t): meat(t, 1, 'a94b42', 'bd6155', 'ecd2bd')
@prop
def Meat2(t): meat(t, 5, 'b85a4e', '9d433c', 'e6c6b0')
@prop
def Meat3(t): meat(t, 9, '9a4a48', 'b06560', 'f0dccb')
@prop
def Pot(t):   # iron pot on three legs, rim at z=.50, middle at 0
    K = '3a4048'; t.lathe([(.01, .16), (.16, .17), (.25, .26), (.275, .36), (.25, .46), (.275, .50), (.255, .50), (.235, .45)], K, seg=36); [t.tube([(.17 * math.cos(a), .17 * math.sin(a), .20), (.24 * math.cos(a), .24 * math.sin(a), 0)], .022, K, 8) for a in (.5, 2.6, 4.7)]
    t.poly(circle(.242, 32), .01, 'efe4c4', 'xy', (0, 0, .455)); r = random.Random(2); [t.ball((r.uniform(-.15, .15), r.uniform(-.15, .15), .462), (.022, .022, .012), 'fbf5e2', seg=10, rings=6) for _ in range(9)]
    for i in range(6): a = i * 1.05; t.tube([(.27 * math.cos(a), .27 * math.sin(a), .02), (.03 * math.cos(a), .03 * math.sin(a), .06)], .026, ('6b4a2c', '7d5836')[i % 2], 8)
@prop
def Flame(t): t.lathe([(.002, 0), (.040, .03), (.045, .06), (.028, .11), (.002, .17)], 'f08a2c', seg=14); t.lathe([(.002, .005), (.046, .035), (.025, .07), (.002, .10)], 'ffd45e', seg=14)
@prop
def VulBody(t):   # faces +X, about 1.0 long, middle at 0
    K, K2 = '2b2723', '3b3530'; t.ball((0, 0, 0), (.30, .115, .105), K, seg=22, rings=14); t.poly([(-.24, -.05), (-.24, .05), (-.52, .13), (-.55, 0), (-.52, -.13)], .02, K2, 'xy'); t.tube(smooth([(.24, 0, .02), (.33, 0, .05), (.40, 0, .035)], 8), [.075, .068, .060, .054, .050, .046, .044, .042, .040], K2, 12)
    t.ball((.43, 0, .04), (.058, .042, .044), 'a8433f', seg=16, rings=10); t.tube([(.47, 0, .035), (.52, 0, .025), (.545, 0, -.005)], [.024, .016, .003], 'e6d6b4', 9); [t.ball((.445, s * .038, .055), .009, '14110f', seg=8, rings=6) for s in (-1, 1)]; [t.tube([(-.08, s * .05, -.09), (-.20, s * .05, -.11)], .014, 'b9a88f', 7) for s in (-1, 1)]
def vulwing(t, m):   # wing root at 0, out to m*1.0 along Y, with finger feathers
    K, K2 = '2b2723', '6a6058'; t.poly([(.13, 0), (.19, m * .30), (.17, m * .62), (.05, m * .74), (-.10, m * .66), (-.17, m * .30), (-.15, 0)][::m], .025, K, 'xy'); t.poly([(-.02, m * .06), (-.02, m * .64), (-.10, m * .62), (-.16, m * .30), (-.14, m * .06)][::m], .030, K2, 'xy', (0, 0, -.003))
    for i in range(5): x = .13 - .055 * i; t.tube([(x, m * .60, 0), (x + .03 - .02 * i, m * .84, .01), (x + .02 - .045 * i, m * (1.04 - .035 * i), .03)], [.034, .026, .006], K if i % 2 == 0 else '3b3530', 8)
@prop
def VulWingL(t): vulwing(t, 1)
@prop
def VulWingR(t): vulwing(t, -1)
@prop
def Micro(t):   # brass microscope, .42 high, looks to -Y
    G, D_ = 'c79a45', '343b44'; t.box((0, 0, .015), (.20, .22, .03), D_, .01); t.tube(smooth([(0, .08, .03), (0, .11, .14), (0, .08, .26)], 12), .018, G, 12); t.box((0, -.01, .12), (.13, .13, .014), D_, .004); t.tube([(0, -.01, .15), (0, .03, .24), (0, .07, .34)], [.012, .026, .026], G, 16); t.tube([(0, .07, .34), (0, .10, .41)], .020, D_, 14); t.ball((0, -.03, .06), (.035, .012, .035), 'dfe5ea')
@prop
def Dish(t): t.lathe([(.01, .004), (.085, .004), (.095, .022), (.088, .022), (.08, .010)], 'dfe9ee', seg=28)

# ---- the city: castle tower, leafy tree, road sign, old computer, lectern, stone
@prop
def Tower(t):   # round castle tower, 2.4 high
    c, c2 = 'b9ae98', '9c927e'; t.lathe([(.50, -.3), (.46, .3), (.44, 1.7), (.54, 1.78), (.54, 2.05), (.46, 2.05), (.44, 1.95), (.01, 1.95)], c, seg=32); [t.box((.50 * math.cos(a), .50 * math.sin(a), 2.12), (.13, .13, .16), c2, .01, Matrix.Rotation(a, 3, 'Z')) for a in [math.tau * i / 10 for i in range(10)]]
    [t.box((x, -.45, z), (.07, .05, .20), '3a3f48', .01) for x, z in ((0, 1.35), (.0, .75))]; t.box((-1.0, 0, .15), (1.3, .20, .9), c2, .01); t.box((1.0, 0, .10), (1.3, .20, .8), c2, .01)
@prop
def LTree(t):
    t.tube([(0, 0, 0), (.02, 0, .8)], [.09, .06], '7a5a3a', 10); r = random.Random(6); [t.ball((r.uniform(-.36, .36), r.uniform(-.3, .3), 1.15 + r.uniform(-.25, .45)), (r.uniform(.28, .42),) * 3, ('6f9a54', '5f8a48', '7da860')[i % 3]) for i in range(11)]
@prop
def RoadSign(t): [t.tube([(x, .02, 0), (x, .02, 1.14)], .018, '8d98a3', 8) for x in (-.20, .20)]; t.box((0, 0, .98), (.66, .03, .36), '2458a8', .02)
@prop
def PCold(t):   # 1990s computer, looks to -Y; screen middle at (0,-.196,.245), .30 wide
    c, c2 = 'd8d0ba', 'bfb69e'; t.box((0, 0, .035), (.44, .38, .07), c2, .012); t.box((0, -.02, .25), (.40, .33, .34), c, .03); t.box((0, .17, .25), (.28, .12, .24), c2, .03); t.box((0, -.187, .245), (.33, .012, .255), '20262e', .01); t.box((.12, -.195, .035), (.10, .01, .012), '59636d', .002); t.ball((.165, -.19, .100), .008, '39a85a', seg=8, rings=6)
@prop
def Lectern(t): t.box((0, 0, .02), (.40, .30, .04), '573b22', .01); t.box((0, 0, .27), (.30, .20, .50), '6b4a2c', .012); t.box((0, -.02, .535), (.46, .32, .035), '7d5836', .01, Matrix.Rotation(math.radians(14), 3, 'X'))
@prop
def Stone(t):   # big boulder, about .95 wide, .75 high, with a plain plate (no letters)
    t.ball((0, 0, .32), (.46, .30, .36), '8f8d88', seg=26, rings=16); r = random.Random(12); [t.ball((.30 * math.cos(a), .10 * math.sin(a) + .02, .30 + .20 * math.sin(a * 1.7)), (r.uniform(.18, .24), r.uniform(.20, .25), r.uniform(.17, .23)), ('8f8d88', '85837e', '999690')[i % 3], seg=18, rings=12) for i, a in enumerate([math.tau * k / 7 for k in range(7)])]
    t.box((0, -.315, .36), (.40, .03, .20), '6b5a3c', .01); [t.box((0, -.333, .41 - .05 * i), (.30 - .07 * (i == 2), .008, .014), 'd9c48a', .002) for i in range(3)]

# ---- the ruby film
@prop
def Ruby(t):   # cut stone, 10 cm wide, flat top looks to +Z
    p = [(.002, -.052), (.026, -.026), (.050, 0), (.050, .007), (.034, .030)]; t.lathe(p[:3], '8e0f22', seg=12, sy=.84, flat=True); t.lathe(p[2:], 'c4182f', seg=12, sy=.84, flat=True); t.lathe([(.034, .030), (.002, .0301)], 'e8455a', seg=12, sy=.84, flat=True)
@prop
def RubyBit(t): t.lathe([(.002, -.03), (.024, 0), (.016, .016), (.001, .016)], 'c4182f', seg=6, sy=.8, flat=True)
@prop
def Cushion(t):   # 44 x 36, soft top at z=.10
    t.ball((0, 0, .055), (.22, .18, .055), 'e9dcc0', seg=28, rings=12); [t.ball((sx * .185, sy * .145, .05), (.028, .028, .028), 'd0a23a', seg=12, rings=8) for sx in (-1, 1) for sy in (-1, 1)]
@prop
def GoldStand(t): t.lathe([(.26, 0), (.26, .03), (.15, .06), (.07, .12), (.06, .30), (.10, .36), (.25, .40), (.27, .43), (.01, .43)], 'c99a33', seg=36)   # top z=.43
@prop
def GoldBox(t):   # low open box with a dark lining, front open to the camera
    t.box((0, 0, .02), (.52, .36, .04), 'c99a33', .01); [t.box((sx * .245, 0, .08), (.03, .36, .10), 'c99a33', .01) for sx in (-1, 1)]; t.box((0, .165, .17), (.52, .03, .30), 'c99a33', .01); t.box((0, .146, .18), (.44, .012, .24), '5b1f2a', .004); t.box((0, -.17, .06), (.52, .03, .05), 'c99a33', .01); t.box((0, 0, .045), (.46, .30, .02), '5b1f2a', .004)
@prop
def Bowl(t): t.lathe([(.05, 0), (.06, .015), (.10, .05), (.125, .10), (.115, .10), (.09, .055), (.01, .03)], 'd0a23a', seg=28)
@prop
def Palace(t):   # wooden palace, 5 wide, tiered spire 5 high
    r, r2, g, w = '8f3527', '74291f', 'd0a23a', 'b0603a'
    t.box((0, 0, .15), (5.2, 2.2, .30), 'd9cdb6', .02); t.box((0, .1, .75), (4.6, 1.7, .95), w, .01); [t.box((-2.2 + .55 * i, -.80, .75), (.09, .09, .95), g, .01) for i in range(9)]; t.box((0, -.79, .68), (.52, .06, .80), '3a1a16', .01); t.box((0, -1.25, .09), (1.1, .5, .18), 'cbbfa6', .02)
    roof = lambda x, z, a, d, h: (t.poly([(-a, 0), (a, 0), (a * .72, h), (-a * .72, h)], d, r, 'xz', (x, .1, z)), t.box((x, .1 - d / 2 - .01, z + .02), (2 * a, .03, .05), g, .005))
    roof(0, 1.22, 2.55, 2.0, .34); roof(0, 1.62, 1.75, 1.5, .30); [roof(sx * 1.9, 1.56, .42, 1.0, .26) for sx in (-1, 1)]
    z = 1.92
    for i in range(7): a = .62 - .078 * i; t.box((0, .1, z + .07), (a * 1.1, a * 1.1, .16), w, .005); t.poly([(-a, 0), (a, 0), (a * .62, .17), (-a * .62, .17)], a * 1.9, r if i % 2 else r2, 'xz', (0, .1, z + .14)); t.box((0, .1 - a * .96, z + .15), (2 * a, .02, .03), g, .003); z += .31
    t.lathe([(.10, 0), (.07, .14), (.035, .32), (.05, .36), (.012, .72), (.002, .80)], g, (0, .1, z), seg=18)
@prop
def GateWall(t): t.box((0, 0, .35), (9, .3, .70), 'b5654a', .02); [t.box((-4.3 + .43 * i, 0, .78), (.22, .3, .18), 'b5654a', .02) for i in range(21)]
@prop
def Crown(t):   # gold crown with arches, purple cap, small stones (none is a big ruby); .34 wide, .40 high
    g = 'd9ac45'; t.lathe([(.165, 0), (.172, .01), (.172, .07), (.165, .08), (.155, .08), (.155, 0)], g, seg=40); t.lathe([(.172, -.006), (.180, .004), (.172, .014)], 'f3eee2', seg=40); t.ball((0, 0, .13), (.145, .145, .13), '51356e', seg=26, rings=14)
    for k in range(8): a = math.tau * k / 8 - math.pi / 2; t.ball((.176 * math.cos(a), .176 * math.sin(a), .042), (.018, .018, .022), ('2f8f63', '3566b0')[k % 2], seg=10, rings=7); t.box((.166 * math.cos(a), .166 * math.sin(a), .105), (.05, .05, .06), g, .012, Matrix.Rotation(a, 3, 'Z')); t.ball((.176 * math.cos(a), .176 * math.sin(a), .125), .012, 'f7f6f0', seg=8, rings=6)
    for k in range(4): a = math.tau * k / 8 * 1 + math.pi / 8; t.tube([(.165 * math.cos(q) * math.cos(a), .165 * math.cos(q) * math.sin(a), .09 + .19 * math.sin(q)) for q in [math.pi * i / 20 for i in range(21)]], .012, g, 8, (-math.sin(a), math.cos(a), 0))
    t.ball((0, 0, .305), .030, g, seg=14, rings=10); t.box((0, 0, .36), (.018, .018, .07), g, .004); t.box((0, 0, .365), (.055, .018, .018), g, .004)
@prop
def GlassCase(t):   # stand .50 high, thin frame above
    t.box((0, 0, .25), (.52, .40, .50), '4a3f45', .012); k = 'b8a270'; [t.box((sx * .25, sy * .19, .72), (.014, .014, .42), k, .002) for sx in (-1, 1) for sy in (-1, 1)]; [t.box((0, sy * .19, z), (.51, .014, .014), k, .002) for sy in (-1, 1) for z in (.51, .93)]; [t.box((sx * .25, 0, z), (.014, .39, .014), k, .002) for sx in (-1, 1) for z in (.51, .93)]
@prop
def ClockTower(t):   # tall tower with a clock, 5.4 high
    c, c2 = 'c9b48a', 'a8936a'; t.box((0, 0, 1.7), (.80, .80, 3.4), c, .02); [t.box((x, -.41, 1.6), (.05, .03, 3.0), c2, .005) for x in (-.36, -.18, 0, .18, .36)]; t.box((0, 0, 3.75), (.95, .95, .80), c, .02); t.poly(circle(.34, 30), .04, 'f4efdf', 'xz', (0, -.49, 3.75)); t.box((0, -.52, 3.86), (.035, .02, .24), '33261c', .004); t.box((.07, -.52, 3.75), (.17, .02, .035), '33261c', .004); t.box((0, 0, 4.22), (1.02, 1.02, .10), c2, .01); t.lathe([(.60, 0), (.42, .35), (.05, 1.15), (.01, 1.3)], '56645e', (0, 0, 4.27), seg=4)
# ---- the plane film
def _plane(t, wings=True):   # nose to -X, 1.7 long, middle at 0; no marks or flags
    g, b, u = '66744c', '7f6a48', '9aa6a0'; prof = [(-.74, .075), (-.60, .115), (-.35, .135), (0, .135), (.35, .10), (.70, .055), (.86, .03)]
    t.tube([(x, 0, .01 * (x > .3)) for x, _ in prof], [r for _, r in prof], g, 18, (0, 0, 1)); t.ball((-.76, 0, 0), (.10, .07, .07), '2e3330', seg=16, rings=10); t.ball((.02, 0, .115), (.20, .065, .075), 'a9c4cf', seg=18, rings=10); t.box((.24, 0, .125), (.18, .07, .05), g, .01); t.ball((-.30, 0, -.03), (.30, .10, .115), u, seg=18, rings=10)
    t.box((-.82, 0, 0), (.02, .05, .74), '2a2724', .008); t.poly([(.62, .02), (.68, .26), (.76, .32), (.86, .28), (.88, .02)], .022, g, 'xz'); t.poly(circle(.105, 24, (.76, 0), 2.7), .018, g, 'xy', (0, 0, .05)); t.ball((.45, 0, .05), (.16, .065, .05), b, seg=14, rings=8)
    if wings: t.poly(circle(.245, 40, (-.18, 0), 3.9), .030, g, 'xy', (0, 0, -.055)); [t.poly(circle(.13, 20, (-.20, s * .48), 1.5), .034, b, 'xy', (0, 0, -.054)) for s in (-1, 1)]; [t.box((-.44, s * .42, -.055), (.16, .016, .016), '2a2724', .003) for s in (-1, 1)]
@prop
def Spit(t): _plane(t)
@prop
def SpitBody(t): _plane(t, False)
@prop
def BigCrate(t):   # front open to the camera, 2.0 x .5 x .62, stands on 0
    w, w2 = 'a57a4c', '7a5a3a'; t.box((0, .24, .31), (2.0, .03, .62), '4b3826', .006); t.box((0, 0, .02), (2.0, .5, .04), w, .006); t.box((0, 0, .60), (2.0, .5, .04), w, .006); [t.box((s * .98, 0, .31), (.04, .5, .62), w, .006) for s in (-1, 1)]; [t.box((0, -.25, z), (2.04, .03, .05), w2, .004) for z in (.02, .60)]; [t.box((s * 1.0, -.25, .31), (.05, .03, .62), w2, .004) for s in (-1, 1)]
@prop
def ShutCrate(t):   # closed, same size
    w, w2 = 'a57a4c', '7a5a3a'; t.box((0, 0, .31), (2.0, .5, .62), w, .01); [t.box((0, -.255, z), (2.0, .02, .012), w2, .002) for z in (.16, .31, .46)]; [t.box((x, -.265, .31), (.06, .02, .62), w2, .004) for x in (-.95, -.32, .32, .95)]
@prop
def ATC(t):   # airport tower 2.7 high and a long low hall
    c, c2, g = 'd9d3c4', 'b9b2a2', '7fa3b0'; t.box((0, 0, .95), (.42, .42, 1.9), c, .02); t.lathe([(.30, 1.9), (.44, 2.0), (.50, 2.36), (.01, 2.36)], g, seg=10); t.lathe([(.56, 2.36), (.56, 2.44), (.01, 2.48)], c2, seg=10); t.box((0, 0, 2.62), (.02, .02, .30), '5a5a58', .002)
    t.box((-1.75, .2, .36), (2.6, .9, .72), c, .02); t.box((-1.75, .2, .76), (2.8, 1.1, .08), c2, .02); [t.box((-2.85 + .37 * i, -.26, .38), (.26, .03, .30), g, .006) for i in range(7)]
@prop
def Shovel(t): t.tube([(0, 0, .14), (0, 0, .78)], .013, '8a6238', 10); t.box((0, 0, .78), (.11, .03, .03), '8a6238', .008); t.poly([(-.07, .17), (.07, .17), (.07, .05), (0, -.02), (-.07, .05)], .014, '8b9096', 'xz')
@prop
def Detector(t): t.tube([(0, 0, .02), (0, 0, .80)], .012, '4a4f55', 10); t.lathe([(.11, -.005), (.12, .005), (.11, .018), (.01, .018)], '2f3338', seg=24); t.box((0, -.02, .62), (.07, .07, .05), 'd98a2b', .008)
@prop
def ScanCart(t):   # survey machine on four wheels, .7 long
    t.box((0, 0, .20), (.56, .36, .14), 'd98a2b', .02); t.box((0, 0, .09), (.60, .40, .05), '2f3338', .01); [t.tube([(x, y - .02, .07), (x, y + .02, .07)], .07, '26282b', 16, (0, 0, 1)) for x in (-.21, .21) for y in (-.20, .20)]; t.tube([(.24, 0, .26), (.46, 0, .62)], .014, '4a4f55', 10); t.box((.44, 0, .64), (.04, .30, .03), '4a4f55', .008); t.box((.20, 0, .33), (.16, .20, .12), '3a3f45', .01, Matrix.Rotation(math.radians(-18), 3, 'Y'))
@prop
def Slab(t): t.box((0, 0, .5), (1, 1, 1), 'b97f45', .00002)   # sharp block for big ground pieces
