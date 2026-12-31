"""Reads the .srt, finds the real pauses in the audio, and writes build/times.json. Run again whenever the voice changes; no time is typed by hand.
python times.py <episode folder> <voice name without ending>"""
import sys, re, json, os
import numpy as np, soundfile as sf
ep, name = sys.argv[1:3]; out = (sys.argv + ['times.json'])[3]; sec = lambda q: sum(float(x) * k for x, k in zip(q.replace(',', '.').split(':'), (3600, 60, 1)))
rows = []
for b in re.split(r'\r?\n\r?\n', open(f'{ep}/{name}.srt', encoding='utf-8-sig').read().strip()): l = b.splitlines(); a, z = l[1].split(' --> '); rows.append(dict(n=int(l[0]), start=sec(a), end=sec(z), text=' '.join(l[2:]).strip()))
f = next(f'{ep}/{name}{e}' for e in ('.wav', '.mp3') if os.path.exists(f'{ep}/{name}{e}')); a, sr = sf.read(f, dtype='float32'); a = a.mean(1) if a.ndim > 1 else a; H = sr // 100; n = len(a) // H; e = np.sqrt((a[:n * H].reshape(n, H) ** 2).mean(1)); loud = e > max(.006, e.max() * .05)
for r in rows:   # sentence ends inside a row are tied to the longest silences there
    parts = [m.end() for m in re.finditer('[။၊]\\s*', r['text'])][:-1]; i0, i1 = int(r['start'] * 100), min(n, int(r['end'] * 100)); q = loud[i0:i1]; runs = []; s = None
    for i, v in enumerate(list(q) + [True]):
        if not v and s is None: s = i
        if v and s is not None: runs.append((i - s, s, i)); s = None
    runs = [x for x in runs if x[1] > 15 and x[2] < len(q) - 15 and x[0] >= 4]; txt = r['text']; sz = lambda a, b: max(1, sum('\u1000' <= c <= '\u1021' or c in '\u1031\u103b\u103c\u102c\u102b\u1038' for c in txt[a:b])); L = len(txt); rate = (len(q) - sum(x[0] for x in runs if x[0] >= 10)) / sz(0, L); best = (1e9, [])
    # every way of giving silences (or none) to the sentence ends, in order: even speaking speed and long silences win
    def go(k, c0, t0, i, cost, got):
        global best
        if cost - 1.2 * (len(parts) - k) > best[0]: return
        if k == len(parts): c = cost + 2 * abs(np.log((len(q) - t0 + 25) / (rate * sz(c0, L) + 25))); best = min(best, (c, got), key=lambda z: z[0]); return
        go(k + 1, c0, t0, i, cost + .25, got)
        for m in range(i, len(runs)):
            n_, a_, b_ = runs[m]; go(k + 1, parts[k], b_, m + 1, cost + 2 * abs(np.log((max(1, a_ - t0) + 25) / (rate * sz(c0, parts[k]) + 25))) - 1.2 * min(n_, 30) / 30, got + [(parts[k], (i0 + a_) / 100, (i0 + b_) / 100)])
    go(0, 0, 0, 0, 0, []); pts = [(0, r['start'], r['start'])] + best[1]; miss = len(parts) - len(best[1])
    if parts: print(r['n'], 'letters per second', [round(sz(a[0], b[0]) / max(.01, b[1] - a[2]), 1) for a, b in zip(pts, pts[1:] + [(L, r['end'], 0)])], f'missed {miss}' if miss else '')
    r['points'] = pts + [(L, r['end'], r['end'])]
ALL = json.load(open(f'{ep}/lines.json', encoding='utf-8')); ALL = ALL if isinstance(ALL, list) else ALL['lines']; length = len(a) / sr
if len(rows) != len(ALL) and not name.startswith('guide'): sys.exit(f'STOP: {name}.srt has {len(rows)} lines, the script has {len(ALL)}: this is an old voice')
for i in range(len(rows), len(ALL)):   # a line the voice does not have yet: 2.5 s, estimated
    x = next(q for q in ALL[i] if any('\u1000' <= c <= '\u109f' for c in str(q))) if isinstance(ALL[i], list) else ALL[i]['text']; s0 = rows[-1]['end'] + 2.2; k = x.index('။') + 2
    rows.append(dict(n=i + 1, start=s0, end=s0 + 2.5, text=x, estimated=True, points=[(0, s0, s0), (k, s0 + 1.1, s0 + 1.4), (len(x), s0 + 2.5, s0 + 2.5)])); print('row', i + 1, 'ESTIMATED'); length = max(length, s0 + 2.5)
os.makedirs(f'{ep}/build2', exist_ok=True); json.dump(dict(voice=os.path.abspath(f), length=length, rows=rows), open(f'{ep}/build2/{out}', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(rows), 'rows', round(length, 2), 's')
