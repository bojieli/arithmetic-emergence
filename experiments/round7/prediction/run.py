"""Predict driven loop signals from isotropic impulse echoes, under a specified family."""
from pathlib import Path
import sys,json,cmath,math
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'returns'))
import run as algebra

def edge(u,d,s,p,flip):
    x,y,w,z=u
    if d==0:x+=s
    if d==1:
        if flip and x==2:s=-s
        y+=s;z=(z+s*x)%p
    if d==2:w+=s
    return x,y,w,z

def route(p,a,b,flip):
    u=(0,0,0,0)
    for d,n in ((0,a),(1,b),(0,-a),(1,-b)):
        for _ in range(abs(n)):u=edge(u,d,1 if n>=0 else -1,p,flip)
    return u
def returns(p,flip,T):
    previous={};now={(0,0,0,0):1}
    vals=[1]
    for t in range(1,T+1):
        out=defaultdict(int)
        for u,x in now.items():
            if not x:continue
            for d in range(3):
                for s in (-1,1):
                    v=edge(u,d,s,p,flip)
                    if sum(map(abs,v[:3]))<=T-t:
                        out[v]+=x*(1 if t==1 else 2)
        for k,x in previous.items():
            if sum(map(abs,k[:3]))<=T-t:out[k]-=36*x
        previous,now=now,out
        vals.append(now.get((0,0,0,0),0))
    return vals
T=20
base=algebra.cheb(algebra.moments(algebra.walks(),0))
def decode(trace):
    for t,(u,v) in enumerate(zip(trace,base)):
        if u!=v:
            candidates=[q for q in range(1,T*T//16+1) if algebra.horizon(q)==t and algebra.excess(q)*2**(t-1)==u-v]
            assert len(candidates)==1
            return candidates[0],t
    return None,None
rows=[]
for p in (5,6,7,8,9,10,11,12,13,16,18,20,21,24,25,26):
    trace=returns(p,False,T)
    assert trace==returns(p,True,T)
    q,t=decode(trace)
    assert q==(p if p<=25 else None)
    if not q:
        rows.append(dict(period=p,inferred=None))
        continue
    assert route(p,1,1,False)==route(p,1,1,True)==(0,0,0,1)
    good=bad=total=0;err=0.
    for a in range(-5,6):
        for b in range(-5,6):
            if not a*b or (a,b)==(1,1):continue
            pred=(0,0,0,a*b%q)
            o=route(p,a,b,False)
            err=max(err,abs(cmath.exp(2j*math.pi*o[3]/p)-cmath.exp(2j*math.pi*a*b/q)))
            good+=o==pred
            bad+=route(p,a,b,True)!=pred
            total+=1
    assert good==total and bad==10
    rows.append(dict(period=p,inferred=q,tick=t,total=total,correct=good,flipped_failures=bad,phase_error=err))
print(sum(r.get('total',0) for r in rows),max(r.get('phase_error',0) for r in rows))
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
