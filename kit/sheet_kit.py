"""Check sheets of the stickman. After --: people | poses | moves"""
import sys, os, math; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
from stage import *; from stick import *; import poses as Q; from poses import Acting
W = sys.argv[-1]; sc = setup(); floor()
if W == 'people':
    pics = []
    for w in CAST:
        for x, y in ((-1.0, 0), (0, 90), (1.0, 180)): rg, ob = person(w); Acting(w, [(0, (x * .62, 0), y)], [(0, 'P1')], [(0, 'smile')], blinks=0).apply(rg, ob, 1); rg['s'] = w
        T = write(w, (0, 0, 1.17), .10); look(sc, (0, 0, .62), 1.9, 6, aspect=1.35); pics.append(shot(sc, 540, 400))
        for o in [o for o in bpy.data.objects if o.name not in ('Sun', 'Fill', 'Cam', 'Floor')]: bpy.data.objects.remove(o)
    grid(pics, 2, D + '/sheet_people.png')
if W == 'poses':
    L = [('P1', {}, 'rest', 25, 1), ('P2', dict(style='run'), 'O', 60, .3), ('P2', dict(style='march'), 'stern', 60, .3), ('P2', dict(style='sneak'), 'sly', 60, .3), ('P3', dict(at=(-1.5, -1, 1.0)), 'smile', -25, 1), ('P3', dict(down=1), 'stern', -40, 1), ('P3', dict(palm=1, size=1.6), 'stern', 15, 1), ('P4', {}, 'proud', 20, 1),
         ('P5', {}, 'shut', 25, 1), ('P5', dict(both=1), 'shut', 25, 1), ('P5', dict(both=1, peek=1), 'O', 25, 1), ('P6', dict(yaw=-50), 'flat', 60, 1), ('P7', {}, 'flat', 10, 1), ('P8', dict(kind='push'), 'frown', 65, 1), ('P8', dict(kind='pull'), 'frown', 65, 1), ('P8', dict(kind='dig'), 'rest', 50, 1),
         ('P9', {}, 'calm', 50, 1), ('P9', dict(beg=1), 'sad', 40, 1), ('P10', {}, 'O', 10, 1), ('P10', dict(both=1), 'smile', 20, 1), ('P11', {}, 'think', 20, 1), ('P11', dict(count=1), 'sly', 20, 1), ('P12', dict(hold=1), 'frown', 45, 1), ('P12', dict(), 'frown', 45, 1.2), ('P13', {}, 'flat', 0, 1), ('P14', {}, 'O', 15, .27), ('P14', {}, 'laugh', 15, .62)]
    pics = []; rg, ob = person('Detective')
    for n, o, f, y, t in L:
        path = [(0, (0, 0), y)]
        if n == 'P2': path = [(0, (-.31 * math.sin(math.radians(y)), .31 * math.cos(math.radians(y))), y), (.3, (0, 0), y)]
        a = Acting('Detective', path, [(0, n, o)], [(0, f)], blinks=0); a.apply(rg, ob, t); T = write(n + ' ' + ' '.join(f'{k}={v}' for k, v in o.items() if k != 'at'), (0, 0, 1.42), .085)
        look(sc, (0, 0, .70), 1.5, 7, aspect=.92); pics.append(shot(sc, 276, 300)); bpy.data.objects.remove(T); print(n, o, 'sole z', [round(q, 3) for q in a.low[-2][2:] + a.low[-1][2:]], 'eyes-hand', [round((a.hand[s].translation - V((0, 0, .885))).length, 2) for s in 'lr'])
    X = [('tired slump', 'P1', dict(slump=.9), 'tired', 15), ('small shrug', 'P7', dict(small=1), 'eyebrow', 0), ('long stare', 'P6', dict(yaw=-45), 'stare', 45)]
    for lab, n, o, f, y in X: a = Acting('Detective', [(0, (0, 0), y)], [(0, n, o)], [(0, f)], blinks=0); a.apply(rg, ob, 1.5); T = write(lab, (0, 0, 1.42), .085); look(sc, (0, 0, .70), 1.5, 7, aspect=.92); pics.append(shot(sc, 276, 300)); bpy.data.objects.remove(T)
    for lab, f, t in [(x, x, 1) for x in ('rest', 'stare')] + [('slow_blink %.2f' % t, 'slow_blink', t) for t in (.18, .4, .72)] + [(x, x, 1) for x in ('side_eye_l', 'side_eye_r', 'eyebrow', 'really', 'tired', 'smirk', 'smile')]:
        a = Acting('Detective', poses=[(0, 'P1')], face=[(0, f)], blinks=0); a.apply(rg, ob, t); T = write(lab, (0, 0, 1.035), .03); look(sc, (0, 0, .90), .42, 2, aspect=.92); pics.append(shot(sc, 276, 300)); bpy.data.objects.remove(T)
    grid(pics, 7, D + '/sheet_poses.png')
if W == 'held':
    from hold import *; from shapes import Thing; import props as K; pics = []
    L = [('Detective', 'P1', dict(add=LOOK_GLASS), 'O', 30, 1, 'Magnifier', 1), ('Detective', 'P1', dict(add=EAR), 'sad', 10, 1, 'Phone', 1), ('Mom', 'P12', dict(hold=1), 'stern', 35, 1, 'Slipper', 1), ('Mom', 'P12', dict(at=(.45, -.28, .06)), 'stern', 55, 1.2, 'Slipper', 1), ('Worker', 'P8', dict(kind='dig'), 'rest', 55, .77, 'Shovel', 1), ('Worker', 'P8', dict(kind='dig'), 'rest', 55, 1.08, 'Shovel', 1),
         ('Diver', 'P10', dict(both=1), 'smile', 15, 1, 'Mud', .8), ('DeBrito', 'P1', dict(slump=1, add=SHOW), 'sad', 20, 1, 'FlagDroop', .8), ('DeBrito', 'P1', dict(add=MOUTH), 'shut', 15, 1, 'SmileCard', .55)]
    for who, n, o, f, y, t, thing, sz in L:
        rg, ob = person(who); a = Acting(who, [(0, (0, 0), y)], [(0, n, o)], [(0, f)], blinks=0); a.apply(rg, ob, t); th = Thing(thing); K.F[thing](th); p = th.done(); p.matrix_world = held(a, thing, 'r', sz); bpy.context.view_layer.update(); print(thing, 'lowest point', round(min((p.matrix_world @ v.co).z for v in p.data.vertices), 3), 'not reached', a.miss[-1:])
        look(sc, (0, 0, .62), 1.6, 7, aspect=.92); pics.append(shot(sc, 276, 300)); [bpy.data.objects.remove(q) for q in (ob, rg, p)]
    rg, ob = person('Detective'); p, f = Q.deadpan(1, 2.6, yaw=-35); a = Acting('Detective', [(0, (0, 0), 35)], [(0, 'P3', dict(at=(1.5, -1, .9)))] + p, [(0, 'smile')] + f)
    for t in (.9, 1.08, 1.6, 2.15, 2.9): a.apply(rg, ob, t); look(sc, (0, 0, .62), 1.6, 7, aspect=.92); pics.append(shot(sc, 276, 300))
    grid(pics, 7, D + '/sheet_held.png')
