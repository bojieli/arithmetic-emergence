"""Exact word counts on H, central quotients, and the free two-generator group."""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path
def counts(m,T):
    d={(0,0,0):1};out=[]
    for t in range(T+1):
        out.append(d.get((0,0,0),0))
        if t==T:break
        e=defaultdict(int)
        for (x,y,z),a in d.items():
            if m=='tree':
                if x:e[x-1,0,0]+=a
                e[x+1,0,0]+=(3 if x else 4)*a
            else:
                e[x+1,y,z]+=a;e[x-1,y,z]+=a
                e[x,y+1,(z+x)%m if m else z+x]+=a
                e[x,y-1,(z-x)%m if m else z-x]+=a
        d=e
        assert sum(d.values())==4**(t+1)
    return out
def closed(m,T):
    half=counts(m,T)
    return half
T=26
C={str(m):counts(m,T) for m in (0,1,2,3,4,8,16,'tree')}
rows=[]
for m,w in C.items():
    G=sum(F(x,8**(i+1)) for i,x in enumerate(w))
    tail=F(1,4*2**(T+1))
    lo,hi=1/(G+tail),1/G
    amin,amax=F(147,100)/(hi-6),F(147,100)/(lo-6)
    assert amin>F(84,100) and amax<F(116,100)
    assert amax/4<F(31,100)
    first=next((i for i,(x,y) in enumerate(zip(w,C['0'])) if x!=y),None)
    if m!='tree' and int(m):
        r=0
        while (r//2)**2//4<int(m):r+=1
        assert first==(r if r<=T else None)
    row=dict(period=m,first=first,V=[float(lo),float(hi)],amplitude=[float(amin),float(amax)],closed_counts=w)
    print(m,first,w[4],w[8],row['V'],row['amplitude'])
    rows.append(row)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
