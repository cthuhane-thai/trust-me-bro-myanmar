"""Extra pass: where music+effects come within 8 dB of the voice, lower them there only."""
import soundfile as sf,numpy as np,json,os
D=os.path.dirname(os.path.abspath(__file__)); vp=json.load(open(D+"/times.json",encoding="utf-8"))["voice"]
m,s=sf.read(D+"/mix_v1.wav"); v,r0=sf.read(vp); v=v if v.ndim==1 else v.mean(1); v=np.interp(np.arange(len(m))/s,np.arange(len(v))/r0,v,right=0); v=np.pad(v,(0,max(0,len(m)-len(v))))[:len(m)]
c=np.fft.irfft(np.fft.rfft(m.mean(1)[:s*30])*np.conj(np.fft.rfft(v[:s*30]))); k=int(np.argmax(c)); k=k-s*30 if k>s*15 else k
G=[]
for i in range(0,len(v)-s,s):
    a=v[i:i+s]
    if a.std()>.03: G.append(a@m[i:i+s].mean(1)/(a@a))
g=np.median(G); rest=m-g*v[:,None]; print("shift ms",1000*k/s,"voice gain %.2f"%g,"spread",np.percentile(G,[10,90]).round(2))
assert k==0
h=s//4; n=len(v)//h; r=np.ones(n+1)
for j in range(n):
    a=g*v[j*h:(j+1)*h]; q=rest[j*h:(j+1)*h].mean(1)
    if a.std()>.03 and q.std()>0: r[j]=min(1,a.std()/q.std()/10**(8.6/20))
r=np.clip(r,.2,1); r=np.minimum(np.minimum(r,np.r_[r[1:],1]),np.r_[1,r[:-1]])
e=np.interp(np.arange(len(v)),(np.arange(n+1)+.5)*h,r); x=g*v[:,None]+rest*e[:,None]; p=abs(x).max(); x*=min(1,.88/p)
sf.write(D+"/mix.wav",x,s)
R=[]
for i in range(0,len(v)-s,s):
    a=g*v[i:i+s]
    if a.std()>.03: R.append((20*np.log10(a.std()/((rest*e[:,None])[i:i+s].mean(1).std()+1e-9)),i//s))
print("peak %.2f"%abs(x).max(),"level %.1f dB"%(20*np.log10(np.sqrt((x**2).mean()))),"middle %.1f"%np.median([a for a,_ in R]),"weakest",[(round(a,1),b) for a,b in sorted(R)[:4]],"length",len(x)/s)
