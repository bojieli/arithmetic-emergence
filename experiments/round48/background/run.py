from pathlib import Path
import math,json
d={}
for line in Path('samples.txt').open():
    m,b,k,t,*x=line.split()
    r=d.setdefault((int(m),int(b)),[[],[],[],[]])[int(k)]
    assert len(r)==int(t)
    r.append(list(map(float,x))[1::3])
def mix(m,b):
    return [[s-a-c+e for s,a,c,e in zip(y,w,v,u)] for u,v,w,y in zip(*d[m,b])]
out=[]
for b in [0,5,10,20]:
    ref=mix(320,b)
    for m in [10,20,40,80,160]:
        y=mix(m,b);assert len(y)==len(ref)==841
        vals=[]
        for t in (60,120,240,480,840):
            vals.append(math.sqrt(sum((x-z)**2 for r,v in zip(ref[t-59:t+1],y[t-59:t+1]) for x,z in zip(r,v))/sum(x*x for r in ref[t-59:t+1] for x in r)))
        print(b,m,*['%.3g'%x for x in vals])
        out.append((b,m,vals))
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
