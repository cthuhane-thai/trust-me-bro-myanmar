"""The city scenes. Outdoor scenes stand on a plain at height Z, away from the table."""
from shotkit import *
YW = 50; Z = 40.; sp = lambda x, y, z=0: V((x, y, Z + z)); cs = lambda x, z, w, p=0, a=0, y=0: (x, y, Z + z, w, p, a); UPZ = lambda h=0: lambda t: TR((0, 0, Z + h))
stick.CAST.update(Soldier=('8b7d52', 'slouch'), Soldier2=('7d7450', 'slouch'), Farmer=('5f7f9c', 'straw'), Officer=('8b7d52', 'cap'))
def d_slouch(c):   # wide khaki hat
    from stick import HEAD, lathe; z = HEAD + .070; k = '9a8656'; lathe(c, [(.10, z - .004), (.185, z - .006), (.190, z + .002), (.18, z + .010), (.112, z + .016)], k, 'head', (0, .01, 0)); lathe(c, [(.110, z + .012), (.108, z + .034)], '5d5233', 'head', (0, .01, 0)); lathe(c, [(.106, z + .034), (.100, z + .075), (.07, z + .092), (.005, z + .090)], k, 'head', (0, .01, 0))
stick.DRESS['slouch'] = d_slouch
def haze(k=.45, key='hz', pic='DUSTP'): return {f'{key}{i}': ('pic:' + pic, lambda t, i=i: (TR(sp((-38, 38, 0)[i] + .3 * (t - F_T0(t)), 92 + i, 0)) @ rx(90) @ SC(120), k)) for i in range(3)}
def dusty(L, key='ds'):   # soft dust: (x, y, z, w, strength, drift, a, b); numbers or functions of t
    g = lambda q, t: q(t) if callable(q) else q
    return {f'{key}{i}': ('pic:DUSTP', (lambda x, y, z, w, k, v, a, b: lambda t: None if not a <= t < b else (TR(sp(g(x, t) + v * (t - a), g(y, t), z)) @ rx(90) @ SC(w), k * min(1, (t - a) / .8 if a > F_T0(t) else 1)))(*q)) for i, q in enumerate(L)}
def man(who, x, y, yaw, poses='P1', face=REST, size=1., **k): return add_(act(who, (x, y), yaw, poses, face, size=size, **k), xf=UPZ())
def rings_(p, a, s=.42, n=3, d=1.8, gap=.6, b=1e9, key='rg'): return {f'{key}{i}': ('RingM', (lambda i: lambda t: None if not a + gap * i <= t < b else (lambda u: TR(p) @ Dg(.03 + s * u, .03 + s * u, .03 + .7 * (1 - u)))(((t - a - gap * i) / d) % 1))(i)) for i in range(n)}
OPENW = lambda u: P(lean=2, hr=(-.24, -.18, .60), hl=(.24, -.18, .60), dr=(-.3, -.9, .1), dl=(.3, -.9, .1), nr=(0, 0, 1), nl=(0, 0, 1))

stick.CAST.update(Student=('5f8f8a', 'glasses'), CityMan=('56697c', 'cap'), PA=('8093b3', None), PB=('b0946e', None), PC_=('7fa38c', None), PD=('a5688f', 'sbun'))
HC = (('efd9b0', 'dcc498', 'b5543a', '98432d'), ('d9b9a0', 'c6a58c', '7a5a4a', '654a3c'), ('c9d2c0', 'b4bfaa', '8f4a3a', '763a2c'), ('e6c7a8', 'd2b294', '5f6470', '4d525d'), ('dfe0d6', 'caccc0', 'a8603f', '8c4d31'))
def ground(col='93a070'): return dict(gr=('Block|b97f45=' + col, lambda t: TR(sp(0, 60, -.30)) @ Dg(300, 140, .30)))
def hs(x, y, s, yaw, c, key, k=lambda t: 1.):   # one house; k(t) = 1 stands, 0 gone
    w, w2, r, r2 = HC[c % len(HC)]; M = TR(sp(x, y)) @ rz(yaw) @ SC(s); f = lambda X: lambda t: None if k(t) < .02 else M @ Dg(1, 1, k(t)) @ X
    return {key: (f'ToyHouse|f2dfb6={w},e6d1a4={w2},d9c396={w2},b5543a={r},98432d={r2}', f(Matrix())), key + 'd': ('Door|1f3a7a=6b4a2c,2c4d99=7d5836', f(TR((-.275, -.70, 0))))}
TOWN = [(-2.6, 5.4, 1.1, 8, 0), (-.55, 5.9, 1.2, 0, 1), (1.75, 5.5, 1.1, -8, 2), (-4.2, 8.6, 1.3, 10, 3), (-1.7, 9.3, 1.35, 3, 4), (.9, 9.6, 1.4, -2, 0), (3.5, 8.9, 1.3, -9, 1), (-3.2, 13, 1.6, 5, 2), (0, 13.6, 1.6, 0, 3), (3.1, 13.2, 1.6, -6, 4), (-6.2, 12.4, 1.5, 9, 1), (6.2, 12.6, 1.5, -9, 0)]
def town(k=lambda i: (lambda t: 1.), tower=True, skip=()):
    d = ground(); [d.update(hs(*q, f'h{i}', k(i))) for i, q in enumerate(TOWN) if i not in skip]
    if tower: kt = k(12); d.update(hl=('Block|b97f45=7f8f5e', lambda t: TR(sp(1.2, 24, -2.6)) @ rz(45) @ Dg(9, 9, 5)) if 0 else ('Dot|fffdf5=7f8f5e', lambda t: TR(sp(-4.2, 25, -.4)) @ Dg(170, 80, 56)), tw=('Tower', lambda t: None if kt(t) < .02 else TR(sp(-4.2, 24, 2.2)) @ Dg(1.7, 1.7, 1.7 * kt(t))))
    for i, (x, y, s) in enumerate(((-3.9, 6.8, .9), (3.3, 6.6, .9), (-7, 18, 1.4), (7, 19, 1.4))): d[f'tr{i}'] = ('LTree', at(x, y, Z, s))
    return d
def walker(who, y, x0, v, t0, size=1.): m = 90 if v > 0 else -90; return add_(act(who, [(0, (x0, y), m), (t0 - .5, (x0 - .5 * v, y), m), (t0 + 12, (x0 + 12 * v, y), m)], m, [(0, 'P1', {}), (t0 - .5, 'P2', dict(style='walk'))], REST, size=size), xf=UPZ())
def comp(M, pic='SCRM', key='pc', a=-1e9, k=1.):   # old computer; screen lights up at a
    f = (lambda X: lambda t: (M(t) if callable(M) else M) @ X); return {key: ('PCold', f(Matrix())), key + 's': ('pic:' + pic, lambda t: None if t < a else (f(TR((0, -.196, .245)) @ rx(90) @ SC(.30))(t), k * min(1, (t - a) / .3)))}

@shot('S01')
def s01():
    t0, t1 = S.span('S01'); a = W(1, 'သုံးသိန်း'); hit('S01', t0 + .5, a + .4); sfx('air', t0, .3); sfx('step2', t0 + .6, .2)
    m = dict(a=walker('PA', 3.2, -1.5, .28, t0), b=walker('PD', 2.6, 1.5, -.25, t0), c=walker('PB', 4.0, .9, -.22, t0), d=walker('PC_', 1.9, -.6, .24, t0))
    put('S01', [(t0, cs(.0, 1.5, 4.6, 8, 0, 3)), (t1 + .5, cs(.0, 1.35, 3.9, 7, 0, 3))], m, dict(**town(), **haze(.22)), dict(F1=C('F1', a)), light='FARM')
@shot('S02')
def s02():
    t0, t1 = S.span('S02'); a = W(2, 'မရှိဘူး'); hit('S02', a + .5); sfx('sweep2', a - .5, .4); sfx('low', a, .4)
    k = lambda i: lambda t: 1 - ss(a - .45 + .09 * (i % 7), a + .35 + .09 * (i % 7), t)
    put('S02', [(t0, cs(.0, 1.35, 3.9, 7, 0, 3)), (t1 + .5, cs(.0, 1.5, 4.3, 7, 0, 3))], {}, dict(**town(k), **haze(.22), **dusty([(-1.6, 4.6, .4, 5, .55, .2, a - .3, 1e9), (1.6, 4.8, .4, 5, .55, -.2, a - .2, 1e9), (0, 8, .6, 9, .5, .1, a, 1e9)])), light='FARM')
@shot('S03')
def s03():
    t0, t1 = S.span('S03'); a = W(3, 'ဘာကြောင့်'); hit('S03', a + .4); sfx('wind', t0, .3)
    d = man('Detective', -.38, .0, 34, [(0, 'P1', {}), (t0 + .4, 'P11', dict(still=.5))], THINK)
    put('S03', [(t0, cs(.0, .86, 2.2, 5)), (t1 + .5, cs(.0, .88, 1.85, 5))], dict(d=d), dict(**ground('7f8c62'), **haze(.35), tr0=('LTree', at(-3, 15, Z, 1.2)), tr1=('LTree', at(3.8, 20, Z, 1.4)), sg=('RoadSign', at(.48, .25, Z, 1., (0, 0, -12))), sgq=('pic:SIGNQ', lambda t: TR(sp(.48, .25, .98)) @ rz(-12) @ TR((0, -.032, 0)) @ rx(90) @ SC(.60))), light='DUSK')
@shot('S04')
def s04():
    t0, t1 = S.span('S04'); w = 1.28; q = EPIN; H = V((w * (q[0] / 760 - .5), .05 + w * (900 / 760) * (.5 - q[1] / 900), .06)); a = t0 + .75; b = W(4, 'တကယ်ရှိ'); hit('S04', a + .5, b + .3); sfx('pin', a + .25, .5)
    put('S04', [(t0, (0, .04, 0, 1.95, 62, 0)), (t1 + .4, (H.x + .12, H.y, 0, 1.25, 60, 0))], {}, dict(mm=('pic:MAPDE', lambda t: flat((0, .05, .02), 0, w)), pn=('Pin', vis(lambda t: TR(H + V((0, 0, -.02 + .25 * (1 - ss(a, a + .3, t))))) @ rx(18) @ SC(.22), a)), **rings_(H, a + .3)), dict(B1=C('B1', a, b - .05), B2=C('B2', b)), spot=((.5, -1.8, 3.2), (.0, -.1, 0), 1.3, .55))
@shot('S05')
def s05():
    t0, t1 = S.span('S05'); a = W(4, 'ကျောင်းသား'); b = W(4, 'တင်ခဲ့'); hit('S05', a + .4, b + .3); [sfx('tinytick', a + .16 * i, .25) for i in range(int((t1 - a) / .16))]; sfx('beep2', b, .3)
    d = act('Student', (.21, .18), -52, [(0, lambda u: (lambda q: (q.update(hr_w=(-.03 + .02 * math.sin(u * 13), -.07, .455 + .012 * abs(math.sin(u * 9))), hl_w=(.10 + .02 * math.sin(u * 11), -.14, .455 + .012 * abs(math.cos(u * 8))), dr=V((-.6, -.8, -.2)), dl=V((-.6, -.8, -.2)), nr=V((0, 0, -1)), nl=V((0, 0, -1))), q)[1])(P(lean=10, pitch=8)), {})], dict(look_down=.3))
    M = TR((-.36, -.02, .425)) @ rz(30) @ SC(1.15)
    put('S05', [(t0, (-.02, .10, .66, 1.75, 9, 0)), (t1 + .4, (-.08, .05, .62, 1.35, 11, 0))], dict(d=d), dict(dk=desk(0, -.10), **comp(M), kb=('Block|b97f45=cfc8b4', lambda t: TR((.035, -.115, .425)) @ rz(-28) @ Dg(.34, .13, .022))), dict(pg=pic('PG94', (540, 420), 230, t0 + .2)), spot=((.6, -1.8, 2.8), (0, 0, .5), 1.0, .7))
@shot('S06')
def s06():
    t0, t1 = S.span('S06'); a = W(5, 'လျှို့ဝှက်'); b = W(5, 'သရော်'); hit('S06', t0 + .6, a + .4, b + .3); sfx('tick', t0 + .3, .3); sfx('slide', b, .3); M = TR((0, 0, .425)) @ SC(1.9)
    put('S06', [(t0, (0, 0, .88, 1.30, 5, 0)), (t1 + .4, (0, 0, .89, 1.02, 5, 0))], {}, dict(dk=desk(0, 0), **comp(M, 'SCRM')), dict(U1=C('U1', b)), spot=((.4, -1.8, 2.4), (0, 0, .8), .9, .6))
QX = (-.50, 0, .50)
def qcards(t0s, cross=None, key='q', drop=None):   # three question pictures standing in a row
    d = {}
    for i, n in enumerate(('SKKNOW', 'SKGO', 'SKBOTH')):
        f = lambda t, i=i: TR((QX[i], .05, .78 + .02 * math.sin(t * .9 + i))) @ rx(90) @ SC(.44); d[f'{key}{i}'] = ('pic:' + n, fade(f, t0s[i], 1e9, .3))
        if cross: d[f'{key}x{i}'] = ('pic:CROSSR', fade(lambda t, i=i: TR((0, -.015, 0)) @ f(t, i) @ SC(.80), cross[i], 1e9, .2))
    return d
@shot('S07')
def s07():
    t0, t1 = S.span('S07'); a = W(6, 'အဲဒီမြို့က'); b = W(6, 'ရောက်ဖူးလား'); c = W(6, 'ရောက်ဖူးတဲ့'); hit('S07', a + .4, b + .4, c + .4); [sfx('softtap', x, .4) for x in (a, b, c)]
    put('S07', [(t0, (0, 0, .76, 1.78, 4, 0)), (t1 + .4, (0, 0, .77, 1.62, 4, 0))], {}, dict(**qcards((a - .1, b - .1, c - .1)), **{f'w{i}': ('pic:QCARD', fade(lambda t, i=i: TR((QX[i], .06, .78 + .02 * math.sin(t * .9 + i))) @ rx(90) @ SC(.44), t0 + .1 + .25 * i, e, .3)) for i, e in enumerate((a + .1, b + .1, c + .1))}), dict(Q0=C('Q0', t0 + .2, a - .05), Q1=C('Q1', a, b - .05), Q2=C('Q2', b, c - .05), Q3=C('Q3', c)), spot=((.5, -2.2, 2.6), (0, 0, .7), 1.1, .8))
@shot('S08')
def s08():
    t0, t1 = S.span('S08'); a = W(7, 'သုံးခုလုံး'); b = W(7, 'မရှိဘူးတဲ့'); hit('S08', a + .7, b + .4); [sfx('softhit', a + .25 + .3 * i, .3) for i in range(3)]; sfx('low', b, .4)
    put('S08', [(t0, (0, 0, .77, 1.62, 4, 0)), (t1 + .4, (0, 0, .78, 1.75, 4, 0))], {}, dict(**qcards((t0 - 9,) * 3, [a + .25 + .3 * i for i in range(3)])), dict(U2=C('U2', b - .05)), spot=((.5, -2.2, 2.6), (0, 0, .7), 1.1, .8))
@shot('S09')
def s09():
    t0, t1 = S.span('S09'); a = W(8, 'ပျံ့သွား'); b = W(8, 'နှစ်ဆယ့်ငါး'); hit('S09', t0 + .4, a + .5, b + .4); [sfx('tinytick', t0 + .3 + .14 * i, .3) for i in range(14)]; d = {}; r = random.Random(3)
    L = sorted([(x, y) for y, n in ((-.55, 3), (.25, 4), (1.10, 5), (2.0, 6)) for x in [(i - (n - 1) / 2) * .62 for i in range(n)]], key=lambda q: q[0] ** 2 + (q[1] + .55) ** 2)
    for i, (x, y) in enumerate(L): d.update(comp(TR((x, y, 0)) @ rz(-6 * x) @ SC(.95), 'SCRM', f'c{i}', t0 + .15 + (a + .9 - t0) * i / len(L)))
    put('S09', [(t0, (0, .0, .25, 1.35, 28, 0)), (t1 + .4, (0, .62, .1, 3.0, 36, 0))], {}, d, dict(F2=C('F2', b)), spot=((.5, -2.4, 3.6), (0, .5, 0), 2.2, .6))
@shot('S10')
def s10():
    t0, t1 = S.span('S10'); a = W(9, 'ကြေညာ'); b = W(9, 'ဧပြီလ'); hit('S10', W(9, 'တကယ်ရှိ') + .3, a + .3, b + .4); sfx('paper', t0 + .3, .4); sfx('page', b - .1, .5)
    d = act('CityMan', (-.05, .30), 0, [(0, lambda u: P(lean=2, pitch=4, hr=(-.10, -.27, .62), hl=(.10, -.27, .62), dr=(.1, -.9, .3), dl=(-.1, -.9, .3), nr=(1, 0, 0), nl=(-1, 0, 0)), {})], [(0, REST), (t0 + .8, LOOKD), (b, REST)])
    pp = lambda t: (d[1].solve(t), TR(d[1].hand['r'].translation.lerp(d[1].hand['l'].translation, .5) + V((0, -.03, .03))) @ rx(66) @ SC(.24))[1]
    put('S10', [(t0, (0, .10, .74, 1.70, 6, 0)), (b, (0, .10, .78, 1.5, 6, 0)), (b + .8, (.10, .10, .80, 1.6, 6, 0)), (t1 + .4, (.10, .10, .80, 1.45, 6, 0))], dict(d=d), dict(pp=('pic:PAPER', pp), po=('Lectern', at(-.05, -.02, 0, 1.)), cl=('pic:PG1', fade(lambda t: TR((.46, .02, .80 + .10 * (1 - ss(b - .1, b + .4, t)))) @ rx(90) @ SC(.40), b - .1, 1e9, .3))), dict(F3=C('F3', b)), spot=((.5, -2.0, 2.8), (0, .1, .7), 1.1, .85))
@shot('S11')
def s11():
    t0, t1 = S.span('S11'); a = W(10, 'မရှိကြောင်း'); b = W(10, 'ယူရို'); hit('S11', a + .4, b + .5); sfx('clunk', b - .1, .35); sfx('softtap', b + .3, .3); r = random.Random(5); C_ = {}
    for i in range(46):
        q = b - .2 + .018 * i; x, y, z = r.uniform(-.24, .24), r.uniform(-.14, .14), .53 + .0042 * i; C_[f'co{i}'] = ('Coin', vis(lambda t, x=x, y=y, z=z, q=q, u=r.uniform(-25, 25), v=r.uniform(-25, 25): TR((x, y - .02, z + .5 * (1 - ss(q, q + .35, t)))) @ rx(u) @ ry(v) @ SC(.85), q))
    d = act('CityMan', (0, .42), 0, [(0, 'P1', {}), (b - .4, OPENW, dict(snap=.7))], REST)
    put('S11', [(t0, (0, .10, .74, 1.65, 9, 0)), (t1 + .4, (0, .0, .66, 1.25, 16, 0))], dict(d=d), dict(dk=desk(0, -.06), bx=('MoneyBox|c62a2f=6b4a2c', at(0, -.02, .425, .92)), **C_), dict(pg=pic('PG19', (540, 420), 230, t0 + .2, b - .35), F4=C('F4', b)), spot=((.6, -1.8, 2.8), (0, 0, .5), 1.0, .9))
@shot('S12')
def s12():
    t0, t1 = S.span('S12'); a = W(11, 'နှစ်ထောင်'); b = W(11, 'ဘယ်သူမှ'); hit('S12', a + .5, b + .5); [sfx('paper', t0 + .2 + .4 * i, .3) for i in range(5)]; sfx('note2', b, .35); r = random.Random(8); L = {}
    for i in range(70):
        q = t0 - .3 + (b - t0) * i / 70; x, y = r.gauss(0, .24), r.gauss(-.10, .13); x, y = max(-.62, min(.62, x)), max(-.36, min(.18, y)); z = .432 + .0042 * i * max(.15, 1 - (x / .7) ** 2 - ((y + .1) / .5) ** 2); L[f'l{i}'] = ('pic:LETTER', vis(lambda t, x=x, y=y, z=z, q=q, g=r.uniform(-60, 60): (lambda u: TR((x + .06 * math.sin(5 * u) + math.copysign(.26, x) * min(1, 3 * u), y, z + 1.3 * u)) @ rz(g) @ rx(28 * math.sin(6 * u)) @ SC(.24))(max(0, q + .9 - t)), q))
    sh = lambda u: P(lean=2, pitch=6, yaw=14 * math.sin((u) * 4.2) * min(1, u * 2) * max(0, 1 - max(0, u - 2) / .6))
    d = act('CityMan', (0, .46), 0, [(0, 'P1', {}), (b + .1, sh, {})], [(0, LOOKD), (b, REST)])
    put('S12', [(t0, (0, .10, .74, 1.75, 11, 0)), (t1 + .4, (0, .05, .70, 1.42, 13, 0))], dict(d=d), dict(dk=desk(0, -.10), **L), dict(F5=C('F5', a, b - .05), U3=C('U3', b + .3)), spot=((.6, -1.8, 2.8), (0, 0, .5), 1.0, .9))
@shot('S13')
def s13():
    t0, t1 = S.span('S13'); a = W(12, 'ကျောက်တုံးကြီး'); b = W(12, 'ပြီးပြီ'); hit('S13', a + .5, b + .3); sfx('clunk', a + .15, .5); sfx('deep', a + .15, .3)
    m = dict(a=man('PA', -.95, .55, 62, 'P1', LOOKD), b=man('PD', .98, .50, -62, 'P1', LOOKD), c=man('CityMan', -.72, 1.35, 30, 'P1', LOOKD))
    put('S13', [(t0, cs(.0, .85, 2.9, 7, 0, .5)), (t1 + .5, cs(.0, .70, 2.45, 8, 0, .4))], m, dict(**town(tower=False), **haze(.2), pv=('Block|b97f45=b9b2a4', lambda t: TR(sp(0, 1.4, -.05)) @ Dg(7, 5, .062)), st=('Stone', lambda t: TR(sp(0, .45, .012 + 4.6 * (1 - ss(a - .55, a + .15, t)))) @ SC(1.05))), light='FARM')
@shot('S14')
def s14():
    t0, t1 = S.span('S14'); a = W(13, 'မရှိဘူး'); hit('S14', t0 + .5, a + .4); sfx('resolve', t0 + .4, .35); sfx('wind', t0, .25)
    m = dict(a=man('PB', -.42, 1.2, 48, [(0, lambda u: P(lean=3, hr=(-.05, -.28, .62 + .03 * math.sin(u * 3)), dr=(0, -1, .1), nr=(0, 0, 1), er=(-1, .2, -.6)), {})], LOOKR), b=man('PC_', .42, 1.25, -48, 'P1', LOOKL))
    win = {f'wg{i}': ('pic:GLOW', lambda t, q=q, x=x: (TR(sp(q[0], q[1])) @ rz(q[3]) @ SC(q[2]) @ TR((x, -.78, .66)) @ rx(90) @ SC(.55), .75)) for i, (q, x) in enumerate((q, x) for q in TOWN[:7] for x in (-.64, .64))}
    put('S14', [(t0, cs(.0, .95, 2.4, 5, 0, 1.5)), (t1 + .5, cs(.0, 1.55, 4.4, 7, 0, 3))], m, dict(**town(), **haze(.3), **win), light='DUSK')
