"""Measures music+effects under the voice in short 0.25 s pieces where words are spoken."""
import soundfile as sf,numpy as np,json
x,s=sf.read('mix.wav');vp=json.load(open('times.json',encoding='utf-8'));v,r=sf.read(vp['voice']);v=v if v.ndim==1 else v.mean(1);v=np.interp(np.arange(len(x))/s,np.arange(len(v))/r,v,right=0);m=x.mean(1)
g=np.median([v[i:i+s]@m[i:i+s]/(v[i:i+s]@v[i:i+s]) for i in range(0,len(v)-s,s) if v[i:i+s].std()>.03]);rest=m-g*v;h=s//4;act=v[np.abs(v)>.02].std();d=[]
for i in range(0,len(v)-h,h):
    if v[i:i+h].std()>.35*act:d.append((20*np.log10(g*v[i:i+h].std()/(rest[i:i+h].std()+1e-9)),round(i/s,2)))
q=np.array([a for a,_ in d]);print('spoken pieces',len(q),'under 8 dB:',int((q<8).sum()),'under 6:',int((q<6).sum()),'middle',round(np.median(q),1),'worst',[(round(float(a),1),b) for a,b in sorted(d)[:10]])
lr=(x[:,0]-x[:,1])/2;print('side to middle dB',round(20*np.log10(lr.std()/m.std()),1),'level',round(20*np.log10(np.sqrt((x**2).mean())),1))
