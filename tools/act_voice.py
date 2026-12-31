"""Acted final voice, host voice C. Run: E:/VoxCPM2/env/Scripts/python act_voice.py "<episode>" "<output name>"
Needs lines.json and "guide voice - Thiha.mp3/.srt" (only for checking). Up to 4 takes a line; keeps the liveliest take with the right words. Safe to stop and start again."""
import sys,json,re,os; from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0,"E:/VoxCPM2")
import vox,voxcpm.model.voxcpm2 as v2; v2.pick_runtime_dtype=lambda *a,**k:"float32"
import numpy as np,soundfile as sf,torch,librosa
ep=Path(sys.argv[1]); out=sys.argv[2]; W=ep/"build"/"voice C"; W.mkdir(parents=True,exist_ok=True); REF="E:/VoxCPM2/voice/host_C.wav"
R=json.load(open(ep/"lines.json",encoding="utf-8")); SR=48000
z=re.findall(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)",(ep/"guide voice - Thiha.srt").read_text(encoding="utf-8"))
T=[((int(a)*60+int(b))*60+int(c)+int(d)/1000,(int(e)*60+int(f))*60+int(g)+int(h)/1000) for a,b,c,d,e,f,g,h in z]; assert len(T)==len(R)
G,_=librosa.load(ep/"guide voice - Thiha.mp3",sr=16000)
def mf(w):
    x=librosa.feature.mfcc(y=librosa.effects.trim(w,top_db=35)[0],sr=16000,n_mfcc=20,hop_length=320)[1:]; return (x-x.mean(1,keepdims=True))/(x.std(1,keepdims=True)+1e-6)
def cost(a,b): D,p=librosa.sequence.dtw(a,b,metric="cosine"); return float(D[-1,-1]/len(p))
def heat():
    import subprocess
    try: return float(subprocess.run([os.environ.get('SystemRoot',r'C:\Windows')+r'\System32\WindowsPowerShell\v1.0\powershell.exe','-NoProfile','-Command','((Get-CimInstance Win32_PerfRawData_Counters_ThermalZoneInformation).HighPrecisionTemperature|Measure-Object -Maximum).Maximum/10-273.15'],capture_output=True,text=True,timeout=60).stdout)
    except Exception: return None
def cool():   # heat check before each line: 90 C or more waits until it is under 80, 15 minutes at most
    import time; h=heat()
    if h is None or h<90: return
    print('\nHOT',round(h),'waiting',flush=True); e=time.time()+900
    while time.time()<e and (heat() or 0)>=80: time.sleep(20)
m=None; tr=[]; marks=[]; pos=0; bad=[]
for i,(k,st,gap,vol,t) in enumerate(R):
    f=W/f"{i+1:02d}.wav"; j=W/f"{i+1:02d}.json"; d=json.loads(j.read_text(encoding="utf-8")) if j.exists() and f.exists() else None
    if not d or d["text"]!=t or d["note"]!=st:
        cool()
        if m is None: m=vox.load()
        ref=mf(G[int(T[i][0]*16000):int(T[i][1]*16000)]); takes=[]
        for n in range(4):
            torch.manual_seed(int(os.environ.get("SEED","500"))+i*10+n)
            w=np.asarray(m.generate(text=f"({st})"+t,reference_wav_path=REF,cfg_value=2.0,inference_timesteps=10)).squeeze().astype("float32"); w=librosa.effects.trim(w,top_db=40)[0]
            q=librosa.resample(w,orig_sr=SR,target_sr=16000); c=cost(mf(q),ref); p,vd,_=librosa.pyin(q,fmin=60,fmax=400,sr=16000); p=p[vd]
            takes.append((c,float(np.std(12*np.log2(p/np.median(p)))) if len(p)>5 else 0,len(w)/SR/(T[i][1]-T[i][0]),w))
            good=[x for x in takes if x[0]<.60 and .85<=x[2]<=1.45]
            if n>=1 and good: break
        b=(min(good,key=lambda x:x[0]) if os.environ.get("CALM") else max(good,key=lambda x:x[1])) if good else min(takes,key=lambda x:x[0]+max(0,.85-x[2])*2)
        d=dict(row=i+1,text=t,note=st,words=round(float(b[0]),2),lively=round(b[1],1),speed=round(b[2],2),takes=len(takes),ok=bool(b[0]<.63 and .82<=b[2]<=1.5))
        sf.write(f,b[3],SR); j.write_text(json.dumps(d,ensure_ascii=False),encoding="utf-8")
        print("\nLINE",{x:d[x] for x in d if x not in("text","note")},flush=True)
    if not d["ok"]: bad.append(i+1)
    w,_=sf.read(f,dtype="float32"); w=w*(.09*vol/np.sqrt((w**2).mean())); w[:480]*=np.linspace(0,1,480); w[-480:]*=np.linspace(1,0,480)
    marks.append((pos/SR,(pos+len(w))/SR,t)); tr+=[w,np.zeros(int(gap*SR),"float32")]; pos+=len(w)+int(gap*SR)
a=np.concatenate(tr); a=np.tanh(a*1.5)/1.5; a*=.88/abs(a).max(); sf.write(ep/f"{out}.wav",a,SR)
S=lambda x:"%02d:%02d:%02d,%03d"%(x//3600,x//60%60,x%60,round(x%1*1000)%1000)
(ep/f"{out}.srt").write_text("\n".join(f"{i}\n{S(x)} --> {S(y)}\n{t}\n" for i,(x,y,t) in enumerate(marks,1)),encoding="utf-8")
print("\nDONE %.1f s | to look at: %s"%(len(a)/SR,bad))
