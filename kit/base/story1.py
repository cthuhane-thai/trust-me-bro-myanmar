"""Shots and cue times of episode 2. Rows of each shot come from 3-shots.md, seconds from times.json (made by kit/times.py)."""
import json, os, re; D = os.path.dirname(os.path.abspath(__file__)); FPS = 30
T = json.load(open(D + '/times.json', encoding='utf-8')); ROW = {r['n']: r for r in T['rows']}
def word(n, w, last=False):   # when a word starts in row n (letters counted between the real pauses)
    r = ROW[n]; c = r['text'].rfind(w) if last else r['text'].find(w); assert c >= 0, ('word not in the script', n, w)
    for (a, _, t0), (b, t1, _) in zip(r['points'], r['points'][1:]):
        if a <= c < b: return t0 + (t1 - t0) * (c - a) / (b - a)
def word_end(n, w, last=False):   # when a word has been said
    r = ROW[n]; c = (r['text'].rfind(w) if last else r['text'].find(w)) + len(w); assert c >= len(w), ('word not in the script', n, w)
    for (a, _, t0), (b, t1, _) in zip(r['points'], r['points'][1:]):
        if a < c <= b: return t0 + (t1 - t0) * (c - a) / (b - a)
def start(n): return ROW[n]['start']
def end(n): return ROW[n]['end']
SHOT = {}
for l in open(D + '/../3-shots.md', encoding='utf-8'):
    m = re.match(r'\| (S\d\d)[^|]*\| (\d+)[ab]?(?:-(\d+))?;', l)
    if m: SHOT[m[1]] = [int(m[2]), int(m[3] or m[2])]
SHOT = {k: v for k, v in SHOT.items() if v[0] in ROW}   # 1 minute version: only the kept rows
LAST = max(ROW); PREV = dict(zip(sorted(ROW)[1:], sorted(ROW))); assert SHOT['S45'][0] == LAST, (len(SHOT), LAST)
SPLIT = dict(S05='တစ်ထောင့်ကိုးရာ')   # second half of a row starts at this word
def cut(n): return 0. if n == 1 else end(PREV[n]) + (start(n) - end(PREV[n])) * .6
names = sorted(SHOT)
def begin(s):
    n = SHOT[s][0]
    if s not in SPLIT: return cut(n)
    c = ROW[n]['text'].find(SPLIT[s]); assert c > 0, s; q = next((p for p in ROW[n]['points'][1:-1] if p[0] == c), None); return (q[1] + q[2]) / 2 if q else word(n, SPLIT[s]) - .08
def span(s): i = names.index(s); return begin(s), (begin(names[i + 1]) if i + 1 < len(names) else end(LAST) + 2.4)

def parts(n):   # sentences of a row: (from, to, text) for the subtitles, so a line is never read before it is heard
    r = ROW[n]; X = r['text']; K = {p[0]: p for p in r['points'][1:-1]}; L = len(X); Q = r['points']
    def when(c): return next(t0 + (t1 - t0) * (c - a) / (b - a) for (a, _, t0), (b, t1, _) in zip(Q, Q[1:]) if a <= c <= b)
    P = [K.get(c) or (c, when(c), when(c)) for c in [m.end() for m in re.finditer('။\\s*', X)] if c < L]; e = [(0, r['start'], r['start'])] + P + [Q[-1]]
    return [(a[2], b[1], X[a[0]:b[0]].strip()) for a, b in zip(e, e[1:])]
_parts = parts
def parts(n):   # long sentences become two short subtitles, so there are never more than two lines
    out = []
    for a, b, x in _parts(n):
        size = lambda s: sum('\u1000' <= c <= '\u1021' or c in '\u1031\u103b\u103c\u102c\u102b\u1038' for c in s)
        def cut(a, b, x):
            if size(x) <= 30 or ' ' not in x: return [(a, b, x)]
            i = min((i for i, c in enumerate(x) if c == ' '), key=lambda i: abs(size(x[:i]) - size(x) / 2)); m = a + (b - a) * size(x[:i]) / size(x); return cut(a, m, x[:i].strip()) + cut(m, b, x[i:].strip())
        out += cut(a, b, x)
    return out
