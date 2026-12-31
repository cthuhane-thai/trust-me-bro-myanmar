"""Slower, more human reading of a 2-script.md table with the TEST voice (edge-tts).
Usage: python human_voice.py <episode folder> <output name without extension>
Each line gets its own speed and tone; jokes get a pause before and after."""
import asyncio, io, re, sys, random
from pathlib import Path
import numpy as np, soundfile as sf, edge_tts
folder, out = Path(sys.argv[1]), sys.argv[2]
SR = 24000; random.seed(7)
rows = []
for l in open(folder/"2-script.md", encoding="utf-8"):
    if re.match(r"\| \d", l):
        c = [x.strip() for x in l.split("|")]; rows.append((c[2], c[3].lower()))
async def say(i, text, kind, gate):
    joke = kind.startswith("joke")
    rate = (-7 if joke else -2) + random.choice([-2, -1, 0, 1, 2])
    pitch = random.choice([-5, -3, 2, 4]) if joke else random.choice([-2, 0, 2])
    async with gate:
        for t in range(4):
            try:
                b = b""
                async for c in edge_tts.Communicate(text, "my-MM-ThihaNeural", rate=f"{rate:+d}%", pitch=f"{pitch:+d}Hz").stream():
                    if c["type"] == "audio": b += c["data"]
                break
            except Exception:
                if t == 3: raise
                await asyncio.sleep(2)
    a, sr = sf.read(io.BytesIO(b), dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    assert sr == SR, sr
    on = np.where(np.abs(a) > 0.008)[0]
    a = a[max(0, on[0]-480): on[-1]+1200].copy()
    n = 240; a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n)
    return a
async def main():
    gate = asyncio.Semaphore(5)
    return await asyncio.gather(*[say(i, t, k, gate) for i, (t, k) in enumerate(rows)])
parts = asyncio.run(main())
track, marks, pos = [], [], 0
for i, (a, (t, k)) in enumerate(zip(parts, rows)):
    nxt = rows[i+1][1] if i+1 < len(rows) else ""
    gap = 0.42 if nxt.startswith("joke") else 0.30      # small breath before a punchline
    if k.startswith("joke"): gap = 0.62                  # time to laugh
    gap += random.uniform(-0.05, 0.05)
    marks.append((pos/SR, (pos+len(a))/SR, t))
    s = np.zeros(int(gap*SR), "float32"); track += [a, s]; pos += len(a)+len(s)
x = np.concatenate(track)
# warmer tone: a little more low, a little less sharp high, soft levelling, tiny room
F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
db = 2.0*np.exp(-((np.log2(np.maximum(f,1)/180))/0.9)**2) - 2.5/(1+np.exp(-(f-6500)/600))
x = np.fft.irfft(F*10**(db/20), len(x))
w = int(0.05*SR); env = np.sqrt(np.convolve(x**2, np.ones(w)/w, "same")+1e-9); ref = np.percentile(env, 85)
x = x*np.clip((ref/np.maximum(env, ref*0.35))**0.25, 0.8, 1.25)
ir = np.zeros(int(0.12*SR)); r = np.random.default_rng(1); n = np.arange(len(ir)); ir = r.normal(0, 1, len(ir))*np.exp(-n/(0.025*SR)); ir[:120] = 0; ir /= np.sqrt((ir**2).sum())
N = 1 << int(np.ceil(np.log2(len(x)+len(ir)))); wet = np.fft.irfft(np.fft.rfft(x, N)*np.fft.rfft(ir, N), N)[:len(x)]
x = x+0.05*wet; x = x/np.abs(x).max()*0.88
sf.write(folder/f"{out}.mp3", x, SR, format="MP3")
def ts(s): return f"{int(s//3600):02}:{int(s%3600//60):02}:{int(s%60):02},{int(s%1*1000):03}"
open(folder/f"{out}.srt", "w", encoding="utf-8").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(marks)))
print(f"lines {len(rows)}  length {len(x)/SR:.1f}s  speech {sum(map(len,parts))/SR:.1f}s  peak {np.abs(x).max():.2f}  rms {20*np.log10(np.sqrt((x**2).mean())):.1f} dB")
