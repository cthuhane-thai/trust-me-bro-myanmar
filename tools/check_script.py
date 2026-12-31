"""python check_script.py <episode folder>: compares 2-script.md with voice.txt, length, gaps without a joke, odd letters."""
import re,sys
sys.stdout.reconfigure(encoding="utf-8")
f=sys.argv[1]; n=lambda t:re.sub(r"\s","",t)
R=[[x.strip() for x in l.split("|")] for l in open(f+"/2-script.md",encoding="utf-8") if re.match(r"\|\s*\d",l)]
a=n("".join(r[2] for r in R)); b=n(open(f+"/voice.txt",encoding="utf-8").read())
print("rows",len(R),"chars",len(a),"about %.0f s"%(len(a)/14.2),"files match",a==b)
if a!=b:
    i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b))); print("first difference:",a[i-15:i+15],"<>",b[i-15:i+15])
g=0
for r in R:
    if r[3].lower().startswith("joke"): g=0
    else:
        g+=len(n(r[2]))
        if g>130: print("long part without joke at row",r[1],g)
print("not Myanmar letters:",sorted(set(c for c in b if not "\u1000"<=c<="\u109f")))
