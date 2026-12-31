from shotkit import *
SP = ((.6, -2.4, 3.2), (0, 1.25, 1.15), 1.15, .7)
@shot('S44')
def s44():
    t0, t1 = S.span('S44'); p = W(14, 'ခလုတ်') + .15; hit('S44', p + .3); BZ, BY = .84, -.10; pr = lambda t: max(0, 1 - abs(t - p - .05) / .2); btn = lambda t: TR((.12, BY + .04 * pr(t), BZ)) @ rx(90) @ SC(.94 * (1 - .05 * pr(t))); tg = (-.24, BY - .05, BZ - .02)
    d = act('Detective', (-.62, .04), 18, [(0, 'P1', {}), (p - .7, REACH(p - .7, tg, side='l', lean=2, dl=(.3, -1, .2)), dict(snap=.6)), (p + .7, 'P1', {})], [(0, REST), (p - .5, LOOKL), (p + .8, REST)]); sfx('click', p, .5)
    put('S44', [(t0, (-.10, 0, .84, 1.74, 4, 0)), (t1 + .3, (-.10, 0, .84, 1.66, 4, 0))], dict(d=d), dict(b0=('pic:FOLLOW', vis(btn, -1e9, p + .05)), b1=('pic:FOLLOWED', vis(btn, p + .05)), po=('Block|b97f45=6b4a2c', at(.12, .02, 0, (.06, .05, BZ - .08))), **board(6, skip=('house', 'wire', 'qs', 'qp', 'qn'))), spot=((.5, -2.4, 2.6), (-.1, 0, .7), .95, .9))
@shot('S45')
def s45():
    t0, t1 = S.span('S45'); a = W(15, 'ပြောပြမယ်') + .1; b = W(15, 'ယုံပါ'); hit('S45', a + .5, b + .5); o = lambda t: 1 - ss(a - .35, a + .65, t); hy = lambda t: (.0 + .40 * math.cos(math.pi * (1 - o(t))), -.08, .53 + .22 * math.sin(math.pi * o(t))) if o(t) > .02 else (-.12, -.08, .56); sfx('cover', a + .55, .6); sfx('low', b, .5)
    nd = lambda u: nod(u - b - .7)
    d = act('Detective', (-.02, .52), 0, [(0, lambda u: (lambda q: (q.update(hl_w=hy(u), dl=V((-.2, -1, -.1)), nl=V((0, 0, -1)), hr=V((-.20, -.26, .56)), dr=V((.1, -1, -.2)), nr=V((0, 0, -1)), pitch=18 - 16 * ss(a + .5, a + 1.2, u) + 12 * nd(u), lean=14 - 6 * ss(a + .6, a + 1.4, u)), q)[1])(P(lean=14, pitch=18)), {})], [(0, LOOKD), (a + .7, REST)])
    pg = {k: ('pic:PAPER', fade(f, -1e9, a - .3, .1, .1)) for k, f in (('pgl', lambda t: flat((-.22, -.12, .495), 0, .36)), ('pgr', lambda t: flat((.22, -.12, .495), 0, .36)))}; tm = TR((.52, -.28, .447)) @ rz(-62) @ rx(90)
    dim = lambda t: 1 - ss(b + 1.4, t1 - .3, t)
    put('S45', [(t0, (0, .2, .74, 1.52, 13, 0)), (t1, (0, .2, .76, 1.34, 12, 0))], dict(d=d), dict(dk=desk(0, -.12), **book(lambda t: TR((0, -.12, .435)), o, .70, '8a6a3c'), **pg, tc=('Torch', lambda t: tm), tg=('pic:GLOW', lambda t: (TR((.60, -.36, .52)) @ rx(80) @ SC(.42), .7 * dim(t)))), dict(WM=('WMARK', dict(xy=(168, 1478), at=None, w=250, turn=0, seen=(-1e9, b + .1), a=lambda t: .78)), yo=pic('YONE', (540, 1330), 640, b + .05, d=.45)), spot=lambda t: ((.7, -2.0, 2.4), (0, .2, .7), .9, .3 + .55 * dim(t)))
