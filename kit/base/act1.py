"""Episode 2. After --: sheet:S01-S10 (check pictures) | film:540:S01-S10 (small mp4 with sound) | events (sound list) | part:1080:FROM:TO (seconds; final parts, joined later by join.py) """
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ARG = sys.argv[-1].split(':')
from shotkit import *; import importlib, time
for g in 'ed':
    if os.path.exists(f'{D}/shots_{g}.py'): importlib.import_module(f'shots_{g}')
def rng(x):
    if ',' in x: return x.split(',')
    a, b = (x.split('-') + [x])[:2]; return [n for n in S.names if a <= n <= b and n in MAKERS]
if ARG[0] == 'sheet':
    N = rng(ARG[1]); build(N); P = []; T = ARG[2] if len(ARG) > 2 else ''
    for n in N:
        t0, t1 = S.span(n); h = sorted(HITS.get(n, [])); ts = []; [ts.append(x) for x in [q + .22 for q in h] + [t1 - .05, t0 + .06] + [q + .7 for q in h] + [q - .15 for q in h] if t0 <= x < t1 and min([abs(x - y) for y in ts] + [9]) > .12]; ts = sorted(ts[:9])
        k = (t1 - t0) / 7; ts += [x for x in (t0 + k * i for i in range(1, 7)) if min(abs(x - y) for y in ts) > k * .55]; ts = sorted(ts[:9]); ts += [ts[-1]] * (9 - len(ts))
        for t in ts: F.show(t); P.append(__import__('stage').shot(F.sc, 240, 427))
        print(n, [round(t - t0, 2) for t in ts])
    grid(P, 18 if len(N) > 9 else 9, f'{D}/sheet_{ARG[1] if len(ARG[1]) < 9 else 'fix'}.png'); print('not reached', [(h['name'], q) for h in F.shots for x in h['men'].values() for q in x[1].miss][:6])
if ARG[0] == 'look':   # look:S41:2.1,3.4 (seconds from the start of the shot), 360 wide
    build([ARG[1]]); P = []
    for q in ARG[2].split(','): F.show(S.span(ARG[1])[0] + float(q)); P.append(__import__('stage').shot(F.sc, 360, 640))
    grid(P, 6, f'{D}/sheet_look.png')
if ARG[0] == 'light':   # one still of each light setup, 540 x 960
    P = []; N = [x.split('@') for x in ARG[1].split(',')]; build([n for n, _ in N])
    for n, q in N: F.show(S.span(n)[0] + float(q)); P.append(__import__('stage').shot(F.sc, 540, 960)); a = P[-1][..., :3]; print(n, 'brightness whole', round(float(a.mean()), 2), 'middle', round(float(a[300:700, 100:440].mean()), 2))
    grid(P, 4, f'{D}/light_test.png')
if ARG[0] == 'events': build(S.names); json.dump(dict(sfx=sorted(SFX), hits=sorted(x for h in HITS.values() for x in h), end=S.span(S.names[-1])[1], chapters=[0.] + [S.span(n)[0] for n in ('S04', 'S07', 'S09', 'S12', 'S14', 'S44') if n in S.names]), open(D + '/events.json', 'w')); print(len(SFX), 'sounds')
if ARG[0] in ('film', 'part'):
    w = int(ARG[1]); sc = F.sc; fr = lambda t: round(t * S.FPS)
    if ARG[0] == 'film': N = rng(ARG[2]); f0, f1 = fr(S.span(N[0])[0]), fr(S.span(N[-1])[1]) - 1; out = f'{D}/test_{ARG[2]}_{w}.mp4'
    else: f0, f1 = fr(float(ARG[2])), fr(float(ARG[3])) - 1; N = [n for n in S.names if S.span(n)[0] * S.FPS < f1 + 2 and S.span(n)[1] * S.FPS > f0 - 1]; os.makedirs(D + '/parts', exist_ok=True); out = f'{D}/parts/{w}_{f0:05d}_{f1:05d}.mp4'
    build(N); sc.render.fps = S.FPS; sc.frame_start, sc.frame_end = f0, f1; sc.render.resolution_x, sc.render.resolution_y = w, w * 16 // 9
    def upd(s, *_): F.show((s.frame_current + .001) / S.FPS)
    bpy.app.handlers.frame_change_pre.append(upd); se = sc.sequence_editor_create(); mixf = D + '/mix.wav'; (se.strips if hasattr(se, 'strips') else se.sequences).new_sound('voice', mixf if os.path.exists(mixf) else S.T['voice'], 1, 0)
    im = sc.render.image_settings; im.media_type = 'VIDEO'; im.file_format = 'FFMPEG'; g = sc.render.ffmpeg; g.format = 'MPEG4'; g.codec = 'H264'; g.constant_rate_factor = 'HIGH'; g.gopsize = 30; g.audio_codec = 'AAC'; g.audio_bitrate = 192; sc.render.filepath = out; q = time.time(); bpy.ops.render.render(animation=True); n = f1 - f0 + 1; q = time.time() - q; print(out, 'frames', n, 'seconds', round(q, 1), 'per frame', round(q / n, 3))
