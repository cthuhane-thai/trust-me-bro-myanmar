"""Voice + effects + low drone and wind -> mix.wav. Uses events.json and times.json only. The drone changes slowly at each chapter and fades over the last 2 s."""
import json; from sound2 import *; import soundfile as sf
if __name__ == '__main__':
    ev = json.load(open(D + '/events.json')); vp = json.load(open(D + '/times.json', encoding='utf-8'))['voice']; print('voice file', os.path.basename(vp)); v, r = sf.read(vp); v = v if v.ndim == 1 else v.mean(1); n = int(round(ev['end'] * R)); tt = np.arange(n) / R; x = np.interp(tt, np.arange(len(v)) / r, v, right=0); miss = {e[1] for e in ev['sfx']} - set(F); assert not miss, miss
    rms = lambda s: np.sqrt((s ** 2).mean()); vr = rms(x[np.abs(x) > .02 * np.abs(x).max()]); fx = np.zeros((n + 6 * R, 2)); rnd = np.random.default_rng(3)
    for t, k, g in ev['sfx']: s = F[k](); s = s / (rms(s[np.abs(s) > .05 * np.abs(s).max()]) + 1e-9) * .25; p = rnd.uniform(-.4, .4); i = max(0, int(t * R)); fx[i:i + len(s)] += (s * g)[:, None] * [np.sqrt(.5 - p / 2) * 1.41, np.sqrt(.5 + p / 2) * 1.41]
    fx = np.tanh(fx[:n]); C = ev['chapters'] + [ev['end'] + 9]; notes = (55., 49., 51.9, 58.3, 43.7, 49., 46.2, 55.); dr = np.zeros((n, 2))
    for i, (a, b) in enumerate(zip(C, C[1:])):   # each chapter has its own low chord, crossing over 3 s
        g = np.clip((tt - a + 1.5) / 3 if i else np.minimum(1, tt / 1.5), 0, 1) * np.clip((b + 1.5 - tt) / 3, 0, 1); f = notes[i % len(notes)]
        for m, h in ((1, 1.), (1.5, .45), (2, .55), (3, .22), (4, .12)):
            for c, d in ((0, .13), (1, -.17)): dr[:, c] += g * h * np.sin(2 * np.pi * (f * m + d) * tt + m) * (.75 + .25 * np.sin(2 * np.pi * tt / (9 + 2 * m) + m + c))
    w = np.stack([nz(ev['end'] + .1, 180, 900)[:n] for _ in (0, 1)], 1) * (.55 + .45 * np.sin(2 * np.pi * tt / 11))[:, None]; dr = dr / rms(dr) * vr * .085 + w / rms(w) * vr * .040
    fade = np.clip((ev['end'] - tt) / 2., 0, 1)[:, None]; fr = rms(fx[np.abs(fx).max(1) > .02]); G = .205 / vr; y = G * (x[:, None] + (fx * vr * .34 / fr + dr) * fade)
    y = np.where(np.abs(y) > .72, np.sign(y) * (.72 + .13 * np.tanh((np.abs(y) - .72) / .13)), y); sf.write(D + '/mix.wav', y, R, subtype='PCM_16'); print(f'mix {n / R:.2f} s, voice {len(v) / r:.2f} s, peak {np.abs(y).max():.3f}, level {20 * np.log10(rms(y)):.1f} dB, effects {len(ev["sfx"])}')
