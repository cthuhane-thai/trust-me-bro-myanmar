"""Final voice with VoxCPM2 (free, allowed for videos that earn money).
Run: E:/VoxCPM2/env/Scripts/python vox_voice.py "<episode folder>" "<output name>"
Needs 2-script.md and "guide voice - Thiha.mp3/.srt" (used only to check words and speed).
Every line is made with the same reference voice, checked, and tried again if it looks wrong. Safe to stop and start again."""
import sys,time,re,json,random; from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0,"E:/VoxCPM2")
import vox; import voxcpm.model.voxcpm2 as v2
v2.pick_runtime_dtype=lambda *a,**k:"float32"
import soundfile as sf,numpy as np,torch,librosa
ep=Path(sys.argv[1]); out=sys.argv[2]; W=ep/"build"/"voice"; W.mkdir(parents=True,exist_ok=True)
REF="E:/VoxCPM2/voice/host.wav"; SR=48000
rows=[]
for l in open(ep/"2-script.md",encoding="utf-8"):
    if re.match(r"\|\s*\d",l): c=[x.strip() for x in l.split("|")]; rows.append((c[2],c[3].lower()))
z=re.findall(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)",(ep/"guide voice - Thiha.srt").read_text(encoding="utf-8"))
T=[((int(a)*60+int(b))*60+int(c)+int(d)/1000,(int(e)*60+int(f))*60+int(g)+int(h)/1000) for a,b,c,d,e,f,g,h in z]; assert len(T)==len(rows)
G,_=librosa.load(ep/"guide voice - Thiha.mp3",sr=16000)
def mf(w):
    w=librosa.effects.trim(w,top_db=35)[0]; x=librosa.feature.mfcc(y=w,sr=16000,n_mfcc=20,hop_length=320)[1:]
    return (x-x.mean(1,keepdims=True))/(x.std(1,keepdims=True)+1e-6)
def cost(a,b):
    D,p=librosa.sequence.dtw(a,b,metric="cosine"); return float(D[-1,-1]/len(p))
ref=[mf(G[int(a*16000):int(b*16000)]) for a,b in T]
SER=re.compile("ဘုရား|တံကျင်|လှူခဲ့")
def style(t,k):
    if SER.search(t): return "(calm, clear, respectful, natural speaking pace)"
    if "teas" in k or "flirt" in k: return "(playful, flirty and teasing, smiling voice, relaxed natural pace)"
    if k.startswith("joke"): return "(dry sarcastic humor, amused, relaxed natural pace)"
    return "(clear natural storytelling, curious, relaxed natural pace)"
m=None; rep=[]
for i,(t,k) in enumerate(rows):
    f=W/f"{i+1:02d}.wav"; j=W/f"{i+1:02d}.json"
    if f.exists() and j.exists() and json.loads(j.read_text(encoding="utf-8"))["text"]==t: rep.append(json.loads(j.read_text(encoding="utf-8"))); continue
    if m is None: m=vox.load()
    best=None; t0=time.time(); want=T[i][1]-T[i][0]
    for n in range(3):
        torch.manual_seed(int(__import__("os").environ.get("SEED","100"))+i*10+n)
        w=np.asarray(m.generate(text=style(t,k)+t,reference_wav_path=REF,cfg_value=2.0,inference_timesteps=10)).squeeze().astype("float32")
        w=librosa.effects.trim(w,top_db=40)[0]; q=mf(librosa.resample(w,orig_sr=SR,target_sr=16000))
        c=cost(q,ref[i]); r=random.Random(i); o=min(cost(q,ref[x]) for x in r.sample([x for x in range(len(rows)) if x!=i],4))
        s=len(w)/SR/want; score=c+max(0,.88-s)*1.5+max(0,s-1.35)
        if best is None or score<best[0]: best=(score,w,c,o,s,n+1)
        if c<.56 and o-c>.08 and .88<=s<=1.35: break
    _,w,c,o,s,n=best; f0=librosa.yin(librosa.resample(w,orig_sr=SR,target_sr=16000),fmin=60,fmax=350,sr=16000)
    d=dict(row=i+1,text=t,cost=round(c,3),other=round(o,3),speed=round(s,2),tries=n,pitch=round(float(np.median(f0))),sec=round(len(w)/SR,2),ok=bool(c<.62 and o-c>.05 and .82<=s<=1.45))
    sf.write(f,w,SR); j.write_text(json.dumps(d,ensure_ascii=False),encoding="utf-8"); rep.append(d)
    print("\nROW",{x:d[x] for x in d if x!="text"},"%.0fs work"%(time.time()-t0),flush=True)
# join: small breath before a punchline, time to laugh after it
rnd=random.Random(7); tr=[]; marks=[]; pos=0
for i,(t,k) in enumerate(rows):
    w,_=sf.read(W/f"{i+1:02d}.wav",dtype="float32"); w=w*(.10/(np.sqrt((w**2).mean())+1e-6)); n=480
    w[:n]*=np.linspace(0,1,n); w[-n:]*=np.linspace(1,0,n)
    nx=rows[i+1][1] if i+1<len(rows) else ""
    g=(.62 if k.startswith("joke") else .42 if nx.startswith("joke") else .30)+rnd.uniform(-.05,.05)
    marks.append((pos/SR,(pos+len(w))/SR,t)); tr+=[w,np.zeros(int(g*SR),"float32")]; pos+=len(w)+int(g*SR)
a=np.concatenate(tr); a=np.tanh(a*1.5)/1.5; a*=.88/abs(a).max(); sf.write(ep/f"{out}.wav",a,SR)
S=lambda x:"%02d:%02d:%02d,%03d"%(x//3600,x//60%60,x%60,round(x%1*1000)%1000)
(ep/f"{out}.srt").write_text("\n".join(f"{i}\n{S(x)} --> {S(y)}\n{t}\n" for i,(x,y,t) in enumerate(marks,1)),encoding="utf-8")
P=[d["pitch"] for d in rep]; print("\nDONE length %.1fs | to look at: %s | pitch middle %d, range %d-%d | average level %.1f dB"%(len(a)/SR,[d["row"] for d in rep if not d["ok"]],np.median(P),min(P),max(P),20*np.log10(np.sqrt((a**2).mean()))))
