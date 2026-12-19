"""Unknown weights test. Reuses order/run.py, imported without executing its main."""
import sys, json
from pathlib import Path
from collections import deque
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'order'))
import run as event
from random import Random
def emit(T,values,k=16):
    a=values
    for t in range(k+1):
        yield a
        if t==k:break
        b=[sum(a[j] for j in r) for r in T]
        if not t:b=[v//2 for v in b]
        else:b=[x-36*y for x,y in zip(b,old)]
        old,a=a,b
def infer(T,weights):
    return [[j for w,j in zip(weights,row) for _ in range(w)] for row in T]
def run(period,seed):
    G,ids,truth=event.generate(12,12,12,period,seed,'')
    L,idx,edges=event.recover(G)
    T=event.extend(edges)
    m,checks=event.verify(T)
    assert m==period
    names=[idx[v] for v in ids[:len(T)]]
    # Hidden world acts on canonical labels with three different bond strengths.
    W=(1,3,1,3,2,2)
    V=(3,1,3,1,2,2)
    def impulse(source):
        a=[0]*len(T);a[source]=2;return a
    def hidden(u,weight,n=16):
        a=u
        for t in range(n+1):
            out=[0]*len(T)
            for j,x in zip(names,a):out[j]=x
            yield out
            if t==n:break
            b=[sum(c*a[j] for c,j in zip(weight,r)) for r in truth]
            if not t:b=[v//2 for v in b]
            else:b=[x-36*y for x,y in zip(b,old)]
            old,a=a,b
    ref=list(hidden(impulse(0),W))
    other=list(hidden(impulse(0),V))
    start=names[0]
    assert all(a[start]==b[start] for a,b in zip(ref,other))
    assert sum(a!=b for a,b in zip(ref[1],other[1]))==4
    # One tick of local calibration in recovered frame; hold out another source.
    weights=[ref[1][j] for j in T[start]]
    graph=infer(T,weights)
    wrong=infer(T,[2]*6)
    testsite=Random(seed).randrange(1,len(T))
    ii=names[testsite]
    prediction=emit(graph,impulse(ii))
    baseline=emit(wrong,impulse(ii))
    err=zero=0
    seen={}
    for t,(v,y,z) in enumerate(zip(hidden(impulse(testsite),W),prediction,baseline)):
        err+=sum(x!=u for x,u in zip(y,v))
        zero+=sum(x!=u for x,u in zip(z,v))
        for i,x in enumerate(v):
            if x:seen.setdefault(i,t)
    dist={ii:0};queue=deque([ii])
    while queue:
        j=queue.popleft()
        for i in T[j]:
            if i not in dist:dist[i]=dist[j]+1;queue.append(i)
    assert seen=={i:d for i,d in dist.items() if d<=16}
    assert err==0 and zero>0
    # A central orbit reconstructed from directions. Compare uniform vs point launch.
    orbit=[start]
    for _ in range(m-1):
        i=orbit[-1]
        for d in (0,1,2,3):i=T[i][d]
        orbit.append(i)
    a=[0]*len(T)
    for j in orbit:a[j]=2
    orbit_return=[x[start] for x in emit(graph,a)]
    return dict(period=m,seed=seed,frame=weights,sites=len(T),frames=17,checks=checks,
       arrivals=len(seen),wrong_uniform=zero,errors=err,local=[x[start] for x in ref],orbit=orbit_return)
if __name__=='__main__':
    rows=[run(p,seed) for p in (6,12) for seed in (231,733)]
    assert all(r['orbit']==rows[0]['orbit'] for r in rows)
    first=next(i for i,(a,b) in enumerate(zip(rows[0]['local'],rows[-1]['local'])) if a!=b)
    assert first==10
    for r in rows:print({k:v for k,v in r.items() if k not in ('orbit','local')})
    Path('results.json').write_text(json.dumps(dict(rows=rows,first=first),indent=2)+'\n')
