"""Poses and moves of the stickman, for every episode. Works in units of 100 cm; a person looks to -Y, +X is the person's LEFT hand side.

A pose is a function f(t, **options) -> dict. t = seconds since the pose began (for breathing, loops). Hands are given beside an UPRIGHT body and follow the lean by themselves.
  act = Acting(who, path=[(t,(x,y),yaw)], poses=[(t,'P3',dict(side='r',at=(x,y,z)))], face=[(t,'smile')], size=1)
  act.apply(rig, mesh, t)            -> bones, face; act.hand['r'] is the world matrix of the right hand (for held things)
dict(still=.5) on any pose = breathing and loops stop after .5 s (stillness before a punchline).
Every change snaps (SNAP seconds) with a small overshoot and then holds. World targets: hr_w / hl_w = (x,y,z) of the PALM; not reached -> act.miss.
Numbers: hz hip height drop, hy hip forward(-)/back(+), hx sideways, lean/side/twist, yaw/pitch/tilt of the head, up = off the ground, hr hl = hand, dr dl = finger direction, nr nl = palm side,
  er el = elbow side, fr fl = foot (x,y,z), pr pl = toe pitch, kr kl = knee side, yr yl = toes out, sr sl = hand size"""
import math
from mathutils import Matrix, Vector as V
from stick import HIP, SH, HEAD, HR, SX, HX, UA, FA, TH, SN, ANK
SNAP = .24; PALM = .047
def ss(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def back(u, s=1.9): u = min(1, max(0, u)) - 1; return 1 + (s + 1) * u ** 3 + s * u * u
sn = math.sin; TAU = math.tau
BASE = dict(hx=0, hy=0, hz=.012, up=0, lean=0, side=0, twist=0, yaw=0, pitch=0, tilt=0, hr=V((-.125, -.03, .345)), hl=V((.125, -.03, .345)), dr=V((-.12, -.12, -1)), dl=V((.12, -.12, -1)), nr=V((1, 0, 0)), nl=V((-1, 0, 0)),
            er=V((-1, .7, -.2)), el=V((1, .7, -.2)), fr=V((-.075, 0, 0)), fl=V((.075, 0, 0)), pr=0, pl=0, yr=14, yl=14, kr=V((-.25, -1, 0)), kl=V((.25, -1, 0)), sr=1, sl=1, ground=1)
def P(**k): d = dict(BASE); d.update({a: V(b) if isinstance(b, tuple) and a[-2:] != '_w' else b for a, b in k.items()}); return d
def mir(d):   # the same pose with left and right swapped
    o = dict(d)
    for a in ('h', 'd', 'n', 'e', 'f', 'k'): o[a + 'r'], o[a + 'l'] = [V((-q[0], q[1], q[2])) for q in (d[a + 'l'], d[a + 'r'])]
    for a in ('p', 'y', 's'): o[a + 'r'], o[a + 'l'] = d[a + 'l'], d[a + 'r']
    for a in ('hx', 'side', 'twist', 'yaw', 'tilt'): o[a] = -d[a]
    for a, b in (('hr_w', 'hl_w'), ('hl_w', 'hr_w')): o.pop(a, None); o.update({a: d[b]} if b in d else {})
    return o
def P1(t, slump=0):
    b = sn(t * 2.4); return P(hz=.012 + .003 * b, lean=2 + 16 * slump, pitch=2 + 22 * slump, hr=(-.13, -.03 - .05 * slump, .345 + .004 * b), hl=(.13, -.03 - .05 * slump, .345 + .004 * b))
def P2(t, dist=0, style='run'):   # legs follow the distance walked, so feet do not slide
    st, lift, lean, arm, dip = dict(run=(.40, .13, 16, .17, .03), march=(.27, .085, 3, .15, .012), sneak=(.27, .11, 15, .03, .055), walk=(.25, .05, 5, .09, .012))[style]; ph = dist / (2 * st); q = P(lean=lean, pitch=-lean * .6, hz=dip + .012 * (1 + math.cos(2 * TAU * ph + .6)) * .5, yr=3, yl=3); w = sn(TAU * ph + math.pi / 2)
    for a, m, o in (('r', -1, 0), ('l', 1, .5)):
        u = (ph + o) % 1; k = (u - .5) / .5
        if u < .5: y, z, pt = st * (u * 2 - .5), 0, 0
        else: e = k * k * (3 - 2 * k); y, z, pt = st * (.5 - e), lift * sn(math.pi * k), 38 * sn(math.pi * k) * (1 - k) - 14 * sn(math.pi * k) * k
        q['f' + a] = V((m * .05, y, z)); q['p' + a] = pt; s = w * -m * arm
        if style == 'sneak': q['h' + a] = V((m * .10, -.17 + s, .60 + .02 * m * w)); q['d' + a] = V((0, -.5, -.9))
        else: q['h' + a] = V((m * .115, -.05 + s, (.50 if style == 'run' else .44) + .10 * abs(s))); q['d' + a] = V((0, -.6 if style == 'run' else -.2, -.4 if style == 'run' else -1))
    q['twist'] = w * 7; return q
def P3(t, side='r', at=None, down=0, palm=0, size=1):   # at = world point to point at; palm = open hand pushed forward
    q = P(lean=11, twist=16, hy=-.02, hz=.03, fr=(-.09, -.13, 0), fl=(.09, .12, 0), hr=(-.07, -.30, .70 - .30 * down), dr=(0, -1, -.75 * down), nr=(0, 0, -1), hl=(.145, .03, .50), dl=(.3, -.3, -.9), pitch=-6 + 16 * down, er=(-.6, .2, -.8))
    if palm: q.update(dr=V((-.05, -.25, 1)), nr=V((0, -1, -.1)), hr=V((-.05, -.29, .72)), sr=size)
    if side == 'l': q = mir(q)
    if at: q['aim_' + side] = at
    return q
def P4(t, proud=1): b = sn(t * 2.2) * .003; return P(lean=-6 * proud, pitch=4 * proud, hz=.03 + b, fr=(-.12, 0, 0), fl=(.12, 0, 0), hr=(-.088, -.012, .462), hl=(.088, -.012, .462), dr=(.75, -.45, -.5), dl=(-.75, -.45, -.5), er=(-1, .25, .1), el=(1, .25, .1), nr=(.4, .3, -.9), nl=(-.4, .3, -.9), yr=24, yl=24)
def P5(t, both=0, peek=0):   # peek: the hands slide down under the eyes
    z = .895 - .085 * peek; h = dict(hr=(-.034, -.160, z), dr=(.35, -.03, .9), nr=(0, 1, 0), er=(-.8, -.3, -.8), sr=1.4); q = P(lean=17 - 8 * peek, pitch=12 - 14 * peek, hy=.03, hz=.02, **h)
    if both: q.update(sl=1.4, hl=V((.040, -.160, z)), dl=V((-.35, -.03, .9)), nl=V((0, 1, 0)), el=V((.8, -.3, -.8)), dr=V((.25, -.03, 1)))
    else: q.update(tilt=-4, yaw=0, hl=V((.135, .0, .36)))
    return q
def P6(t, yaw=0, slow=.9): k = ss(0, slow, t); q = P1(t); q.update(yaw=yaw * k, twist=yaw * .35 * k, pitch=2, tilt=3 * k); return q   # yaw = how far the head must turn to meet the camera
def P7(t, small=0):   # small: only the shoulders and wrists, like someone too tired to shrug
    b = sn(t * 3) * .004
    if small: return P(hz=.014, lean=2, tilt=7, pitch=4, hr=(-.150, -.075, .435), hl=(.150, -.075, .435), dr=(-.75, -.6, -.1), dl=(.75, -.6, -.1), nr=(0, -.2, 1), nl=(0, -.2, 1), er=(-.6, .8, -.4), el=(.6, .8, -.4), shrug=.9)
    return P(hz=.035, lean=-3, tilt=9, pitch=-2, hr=(-.215, -.11, .60 + b), hl=(.215, -.11, .60 + b), dr=(-.85, -.45, .25), dl=(.85, -.45, .25), nr=(0, -.15, 1), nl=(0, -.15, 1), er=(-.3, .5, -1), el=(.3, .5, -1), fr=(-.095, 0, 0), fl=(.095, 0, 0), yr=26, yl=26, shrug=1)
def P8(t, kind='push', rate=1.3):   # push | pull | dig (loops)
    u = (t * rate) % 1; w = sn(TAU * u)
    if kind == 'push': return P(lean=34, pitch=-26, hy=-.07 - .015 * w, hz=.075, fr=(-.06, .20, 0), fl=(.06, -.07, 0), pr=22, hr=(-.075, -.235 - .012 * w, .765), hl=(.075, -.235 - .012 * w, .765), dr=(0, -.35, 1), dl=(0, -.35, 1), nr=(0, -1, 0), nl=(0, -1, 0), er=(-.7, .1, -.9), el=(.7, .1, -.9), yr=4, yl=4)
    if kind == 'pull': return P(lean=-24, pitch=16, hy=.13 + .02 * w, hz=.075, fr=(-.07, -.16, 0), fl=(.07, .03, 0), hr=(-.03, -.25 + .03 * w, .60), hl=(.03, -.20 + .03 * w, .585), dr=(.2, -1, 0), dl=(-.2, -1, 0), er=(-1, .2, -.5), el=(1, .2, -.5), yr=4, yl=4)
    k = ss(0, .35, u) * (1 - ss(.45, .95, u)); return P(lean=30 - 20 * k, twist=26 * k, pitch=-2, hz=.06, hy=.02, fr=(-.09, -.10, 0), fl=(.09, .08, 0), hr=(.0 + .04 * k, -.215, .41 + .17 * k), hl=(.07 + .04 * k, -.17, .66 + .06 * k), dr=(.3, -.9, -.3), dl=(-.4, -.9, -.2), er=(-1, .1, -.3), el=(1, .3, .2))
def P9(t, beg=0):   # kneeling; palms together, or both hands stretched out begging
    b = sn(t * (9 if beg else 1.6)); q = P(hz=.196 if beg else .200, hy=.0, lean=16 if beg else 9, pitch=-14 if beg else 12, fr=(-.055, .165, .025), fl=(.055, .165, .025), pr=78, pl=78, yr=0, yl=0, kr=(-.10, -1, -1.6), kl=(.10, -1, -1.6))
    if beg: q.update(hr=V((-.028, -.215, .70 + .014 * b)), hl=V((.028, -.215, .70 + .014 * b)), dr=V((.05, -.75, .75)), dl=V((-.05, -.75, .75)))
    else: q.update(hr=V((-.024, -.150, .665)), hl=V((.024, -.150, .665)), dr=V((.02, -.18, 1)), dl=V((-.02, -.18, 1)))
    q.update(nr=V((1, 0, 0)), nl=V((-1, 0, 0)), er=V((-1, .1, -.7)), el=V((1, .1, -.7))); return q
def P10(t, both=0, side='r'):
    b = sn(t * 5) * .008
    if both: return P(lean=-4, pitch=-12, hz=.012, hr=(-.125, -.05, 1.025 + b), hl=(.125, -.05, 1.025 + b), dr=(.12, -.05, 1), dl=(-.12, -.05, 1), nr=(1, 0, 0), nl=(-1, 0, 0), er=(-1, -.2, 0), el=(1, -.2, 0), fr=(-.1, 0, 0), fl=(.1, 0, 0))
    q = P(lean=-1, side=4, pitch=-4, hr=(-.150, -.03, 1.015 + b), dr=(-.05, 0, 1), nr=(0, -1, 0), er=(-1, -.1, 0)); return q if side == 'r' else mir(q)
def P11(t, count=0):   # chin and taps, or counting on fingers
    tap = abs(sn(t * 5)); q = P(lean=3, pitch=5, tilt=-7, hr=(-.030, -.150, .722), dr=(.35, .08, .75), nr=(0, 1, 0), er=(-.6, -.3, -1), hl=(-.035, -.115, .565), dl=(-1, -.2, .05), nl=(0, 1, 0), el=(1, -.2, -.6), pl=-16 * tap, yl=22, hx=-.02)
    if count: k = abs(sn(t * 7)); q.update(hl=V((.045, -.20, .635)), dl=V((-.35, -.35, 1)), nl=V((-.2, 1, 0)), hr=V((-.06 + .022 * k, -.225, .665 - .01 * k)), dr=V((.75, -.35, .5)), pitch=13, tilt=4)
    return q
def P12(t, top=.42, down=.16, at=None, hold=0):   # wind-up, hold at the top, slap; hold=1 stays up
    k = 0 if hold else ss(top, top + down, t); q = blend(P(lean=-13, twist=-20, pitch=-4, hz=.03, hr=(-.15, .035, 1.0), dr=(-.12, .35, 1), nr=(0, -1, .3), er=(-1, .1, .2), hl=(.17, -.13, .60), dl=(.5, -.6, .3), fr=(-.11, .06, 0), fl=(.11, -.08, 0)),
                    P(lean=48, twist=18, pitch=-10, hz=.11, hy=.05, hr=(-.05, -.27, .60), dr=(0, -.95, -.35), nr=(0, -.35, -1), er=(-1, 0, .3), hl=(.17, .10, .56), dl=(.4, .6, -.4), fr=(-.11, .06, 0), fl=(.11, -.10, 0)), k * k, k)
    if at and k > .02: q['hr_w'] = (*at, k)
    return q
def P13(t): return P(hz=.0, lean=0, pitch=-9, hr=(-.082, 0, .303), hl=(.082, 0, .303), dr=(0, 0, -1), dl=(0, 0, -1), er=(-.3, 1, 0), el=(.3, 1, 0), fr=(-.045, 0, 0), fl=(.045, 0, 0), yr=8, yl=8)
def P14(t, high=.24, air=.55, loop=0):   # jump with arms and legs spread; lands in a soft crouch. loop=1: keeps jumping (cheer)
    u = (t % (air + .2)) if loop else t; h = max(0, 4 * (u / air) * (1 - u / air)) if u < air else 0; land = sn(math.pi * min(1, max(0, (u - air) / .2))); s = ss(0, .3, h); g = P(hz=.03 + .06 * land, lean=6 * land, hr=(-.20, -.10, .60), hl=(.20, -.10, .60), dr=(-.6, -.5, .2), dl=(.6, -.5, .2), fr=(-.09, 0, 0), fl=(.09, 0, 0))
    a = P(lean=-7, pitch=-5, hz=0, hr=(-.335, -.06, .85), hl=(.335, -.06, .85), dr=(-.9, -.1, .5), dl=(.9, -.1, .5), nr=(0, -1, 0), nl=(0, -1, 0), er=(-.3, .1, -1), el=(.3, .1, -1), fr=(-.20, .02, .035), fl=(.20, -.02, .035), pr=26, pl=26); q = blend(g, a, s, s); q['up'] = high * h; q['ground'] = 0 if h > .02 else 1; return q
def clap(t, rate=2.6, tired=0):   # small extra: applause; tired = one weak clap, then the hands stay together
    u = min(t * rate, .5) if tired else (t * rate) % 1; k = abs(math.cos(math.pi * u)) * (.8 if tired else 1); return P(lean=3, hr=(-.012 - .085 * k, -.215, .60), hl=(.012 + .085 * k, -.215, .60), dr=(.15, -.65, .75), dl=(-.15, -.65, .75), nr=(1, 0, 0), nl=(-1, 0, 0), er=(-1, .1, -.7), el=(1, .1, -.7))
POSE = {f.__name__: f for f in (P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13, P14, clap)}
SOFT_ = ('fr', 'fl', 'pr', 'pl', 'yr', 'yl', 'kr', 'kl', 'hz', 'up', 'sr', 'sl', 'ground', 'shrug')   # these never overshoot (feet would sink)
def blend(a, b, k, k1=None):
    k1 = min(1, max(0, k)) if k1 is None else k1; o = {}
    for n in set(a) | set(b):
        if n.endswith('_w') or n.startswith('aim_'): 
            A, B = a.get(n), b.get(n); w = lambda q: q[3] if len(q) > 3 else 1
            if A is None: o[n] = (*B[:3], w(B) * k1)
            elif B is None: o[n] = (*A[:3], w(A) * (1 - k1))
            else: o[n] = (*[x + (y - x) * k1 for x, y in zip(A[:3], B[:3])], w(A) + (w(B) - w(A)) * k1)
            continue
        A, B = a.get(n, 0), b.get(n, 0); u = k1 if n in SOFT_ else k; o[n] = A + (B - A) * u
    return o
FACES = dict(rest={}, smile=dict(m_smile=1, brow_up=.3), laugh=dict(m_laugh=1, happy=1, brow_up=.5), O=dict(m_round=1, brow_up=1, wide=.8), frown=dict(m_frown=1, brow_angry=.9), sad=dict(m_frown=.8, brow_sad=1), flat=dict(half=.7), sly=dict(m_smile=.8, half=.8, brow_angry=.7), shut=dict(blink=1, m_frown=.4),
             calm=dict(blink=1, m_smile=.5), stern=dict(brow_angry=1.3, m_frown=.7, half=.2), proud=dict(m_smile=1, blink=1, brow_up=.8), think=dict(look_up=.7, look_left=.6, brow_up=.4), scared=dict(m_round=.9, wide=1.2, brow_sad=1), side_l=dict(look_left=1, half=.3), side_r=dict(look_right=1, half=.3),
             # the tired, sarcastic detective
             stare=dict(half=.62, m_frown=.3, still=1), side_eye_l=dict(look_left=1, half=.45, m_smirk=.5, still=1), side_eye_r=dict(look_right=1, half=.45, m_smirk=.5, still=1), eyebrow=dict(brow_one_l=1.25, half=.28, m_smirk=1, still=1), tired=dict(half=.95, brow_sad=.75, m_frown=.45, look_down=.3), really=dict(brow_one_r=1.2, half=.4, m_frown=.35, still=1), wink=dict(wink_l=1, m_smile=1, m_smirk=.4, brow_one_r=.8, still=1), smirk=dict(m_smirk=1.1, half=.45, brow_one_l=.5))
def slow_blink(t, close=.30, shut=.22, open_=.42):   # a face that moves by itself
    k = ss(0, close, t) * (1 - ss(close + shut, close + shut + open_, t)); return dict(half=.62 * (1 - k), blink=k, m_frown=.3, still=1)
FACES['slow_blink'] = slow_blink
def deadpan(t, cue=None, yaw=0, end='P7', opt=None, slump=.35):
    """(poses, faces) to add to an Acting: turn to the camera at t, stare without moving, slow blink just before cue, then a small shrug and one eyebrow."""
    cue = cue or t + 1.7; return ([(t, 'P6', dict(yaw=yaw, still=1.0)), (cue, end, opt if opt is not None else dict(small=1, still=.6, add=dict(yaw=yaw)))], [(t, 'stare'), (max(t + .35, cue - 1.0), 'slow_blink'), (cue, 'eyebrow')])
def frame(d, s):   # columns d, s made square to d, d x s
    d = V(d).normalized(); s = V(s) - d * V(s).dot(d); s = s.normalized() if s.length > 1e-4 else d.orthogonal().normalized(); return Matrix((d, s, d.cross(s))).transposed()
def ik(A, T, a, b, pole):   # middle joint and reached end
    D = T - A; L = min(max(D.length, abs(a - b) + .02), (a + b) * .9995); d = D.normalized(); x = (a * a - b * b + L * L) / (2 * L); p = V(pole) - d * V(pole).dot(d); p = p.normalized() if p.length > 1e-4 else d.orthogonal().normalized(); return A + d * x + p * math.sqrt(max(0, a * a - x * x)), A + d * L
rx, ry, rz = (lambda a: Matrix.Rotation(math.radians(a), 4, 'X')), (lambda a: Matrix.Rotation(math.radians(a), 4, 'Y')), (lambda a: Matrix.Rotation(math.radians(a), 4, 'Z'))
def about(p, R): return Matrix.Translation(p) @ R @ Matrix.Translation(-V(p))
def V3(q): return V(q) if len(q) == 3 else V((*q, 0))   # path points may have a height (hill, raft)
class Acting:
    def __init__(s, who, path=((0, (0, 0), 0),), poses=((0, 'P1', {}),), face=((0, 'rest'),), size=1, blinks=True): s.who, s.path, s.poses, s.facek, s.size, s.blinks, s.miss, s.hand, s.low = who, list(path), list(poses), list(face), size, blinks, [], {}, []
    def place(s, t):   # position, yaw, distance walked so far
        K = s.path; dist = 0; p = V3(K[0][1]); yw = K[0][2]
        for a, b in zip(K, K[1:]):
            A, B = V3(a[1]), V3(b[1]); L = (B - A).length
            if t >= b[0]: dist += L; p, yw = B, b[2]; continue
            if t > a[0]: u = (t - a[0]) / (b[0] - a[0]); dist += L * u; p = A.lerp(B, u); yw = b[2] if L > .01 else a[2] + (b[2] - a[2]) * ss(0, 1, u)
            break
        return p, yw, dist / s.size
    def one(s, i, t, dist):
        t0, n, o = (s.poses[i] + ({},))[:3]; f = POSE[n] if isinstance(n, str) else n
        o = dict(o); snap = o.pop('snap', SNAP); extra = o.pop('add', {}); still = o.pop('still', 0); u = max(0, t - t0); u = min(u, still) if still else u; q = f(u, dist=dist, **o) if f is P2 else f(u, **o)
        for a, b in extra.items(): q[a] = V(b) if isinstance(b, tuple) and not a.endswith('_w') else b
        return q, snap
    def params(s, t):
        p, yw, dist = s.place(t); i = max([k for k, q in enumerate(s.poses) if q[0] <= t] or [0]); q, snap = s.one(i, t, dist); u = (t - s.poses[i][0]) / snap
        if i and u < 1:
            a, _ = s.one(i - 1, t, dist); m = blend(a, q, back(u), ss(0, 1, u))
            if a['ground'] and q['ground']:
                for n in ('fr', 'fl'):   # feet step over, never slide
                    if (a[n] - q[n]).length > .03: m[n].z += .045 * sn(math.pi * u)
            q = m
        return p, yw, q
    def face(s, t):
        i = max([k for k, q in enumerate(s.facek) if q[0] <= t] or [0]); get = lambda j: (lambda n, d: n(d) if callable(n) else n)(FACES[s.facek[j][1]] if isinstance(s.facek[j][1], str) else s.facek[j][1], max(0, t - s.facek[j][0])); b = get(i); a = get(i - 1) if i else b; u = ss(0, .14, t - s.facek[i][0]) if i else 1; o = {n: a.get(n, 0) * (1 - u) + b.get(n, 0) * u for n in set(a) | set(b)}
        if s.blinks and not o.get('blink') and not o.pop('still', 0): r = (t + len(s.who) * .37) % 2.9; o['blink'] = max(0, 1 - abs(r - .07) / .07)
        return o
    def solve(s, t):   # -> world matrix of every bone, measured from its rest place
        p, yw, q = s.params(t); M = {}; root = Matrix.Translation(p + V((0, 0, q['up'] * s.size))) @ rz(yw) @ Matrix.Scale(s.size, 4); inv = root.inverted(); M['root'] = root; z = q['hz']
        T = {a: V(q['f' + a]) for a in 'lr'}; foot = {}
        for a in 'lr': m = 1 if a == 'l' else -1; k = math.radians(q['p' + a]); foot[a] = Matrix.Translation(T[a] + V((0, 0, max(0, .075 * sn(k)) if k > 0 else .035 * sn(-k)))) @ rz(m * q['y' + a]) @ Matrix.Translation((0, 0, ANK)) @ rx(q['p' + a])
        for _ in range(12):   # hips go down until both feet reach the ground
            h = V((q['hx'], q['hy'], HIP - z)); far = max((h + V((m * HX, 0, 0)) - foot[a].translation).length for a, m in (('l', 1), ('r', -1)))
            if far <= (TH + SN) * .998: break
            z += .008
        pel = Matrix.Translation(h) @ rz(q['twist'] * .3) @ ry(q['side'] * .4) @ rx(q['lean'] * .45); M['pelvis'] = root @ pel @ Matrix.Translation((0, 0, -HIP)); mid = V((0, 0, (HIP + SH) / 2))
        ch = pel @ Matrix.Translation(mid - V((0, 0, HIP))) @ rz(q['twist'] * .7) @ ry(q['side'] * .6) @ rx(q['lean'] * .55) @ Matrix.Translation(-mid); M['chest'] = root @ ch
        nk = ch @ about((0, 0, SH), ry(q['tilt'] * .3) @ rx(q['pitch'] * .3)); M['neck'] = root @ nk; hd = nk @ about((0, 0, HEAD - HR * .85), rz(q['yaw']) @ ry(q['tilt'] * .7) @ rx(q['pitch'] * .7)); M['head'] = root @ hd
        for a, m in (('l', 1), ('r', -1)):
            H = pel @ V((m * HX, 0, 0)); K, E = ik(H, foot[a].translation, TH, SN, q['k' + a]); r0 = frame((0, 0, -1), (0, -1, 0))
            for n, A, B, o in (('thigh_', H, K, HIP), ('shin_', K, E, ANK + SN)): M[n + a] = root @ Matrix.Translation(A) @ (frame(B - A, q['k' + a]) @ r0.transposed()).to_4x4() @ Matrix.Translation((-m * HX, 0, -o))
            M['foot_' + a] = root @ foot[a] @ Matrix.Translation((-m * HX, 0, -ANK)); s.low.append((t, a, (root @ foot[a] @ V((0, -.10, -ANK))).z, (root @ foot[a] @ V((0, .035, -ANK))).z))
            S0 = V((m * SX, 0, SH - .012)); up = V((0, 0, .022 * q.get('shrug', 0))); S = ch @ (S0 + up); M['clav_' + a] = root @ ch @ Matrix.Translation(up); c3 = ch.to_3x3(); d = (c3 @ q['d' + a]).normalized(); n_ = c3 @ q['n' + a]; T_ = ch @ q['h' + a]
            for key, aim in (('aim_' + a, 1), ('h' + a + '_w', 0)):
                g = q.get(key)
                if g and (len(g) < 4 or g[3] > 0):
                    w = g[3] if len(g) > 3 else 1; G = inv @ V(g[:3])
                    if aim: d1 = (G - S).normalized(); T1 = S + d1 * (UA + FA) * .996 + d1 * PALM; d = d.lerp(d1, w)
                    else: T1 = G; 
                    T_ = T_.lerp(T1, w); reach = not aim and w > .98
                    if reach and (T1 - d * PALM - S).length > UA + FA + .01: s.miss.append((s.who, round(t, 2), a, round((T1 - d * PALM - S).length - UA - FA, 3)))
            wr = T_ - d.normalized() * PALM; E_, W_ = ik(S, wr, UA, FA, c3 @ q['e' + a]); r = V((m * sn(math.radians(35)), 0, -math.cos(math.radians(35)))); r0 = frame(r, (0, 1, 0)); pole = E_ - (S + W_) / 2; pole = pole if pole.length > .004 else c3 @ q['e' + a]
            for n, A, B, o in (('upperarm_', S, E_, S0), ('forearm_', E_, W_, S0 + r * UA + V((0, .004, 0)))): M[n + a] = root @ Matrix.Translation(A) @ (frame(B - A, pole) @ r0.transposed()).to_4x4() @ Matrix.Translation(-o)
            pn = V((-m * -r.z, 0, -m * r.x)); hr0 = frame(r, pn); W0 = S0 + r * (UA + FA); R = (frame(d, n_) @ hr0.transposed()).to_4x4(); M['hand_' + a] = root @ Matrix.Translation(W_) @ R @ Matrix.Scale(q['s' + a], 4) @ Matrix.Translation(-W0)
            s.hand[a] = root @ Matrix.Translation(W_ + d.normalized() * PALM * q['s' + a]) @ frame(d, n_).to_4x4()   # X = fingers, Y = out of the palm
        s.head = M['head']; s.root = root; return M
    def basis(s, rig, t):   # local bone matrices for the rig
        M = s.solve(t); o = {}; B = rig.data.bones
        for b in B:
            rest = b.matrix_local; me = M[b.name] @ rest
            o[b.name] = (rest.inverted() @ me) if not b.parent else ((M[b.parent.name] @ b.parent.matrix_local) @ (b.parent.matrix_local.inverted() @ rest)).inverted() @ me
        return o
    def apply(s, rig, mesh, t):
        for n, m in s.basis(rig, t).items(): rig.pose.bones[n].matrix_basis = m
        f = s.face(t)
        for k in mesh.data.shape_keys.key_blocks[1:]: k.value = f.get(k.name, 0)
