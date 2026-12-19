from itertools import product
from pathlib import Path
from math import sqrt
import json

def trial(n):
    coords=list(product(range(n),repeat=3))
    def idx(x,y,z):return (x%n*n+y%n)*n+z%n
    G=[(idx(x+1,y,z),idx(x-1,y,z),idx(x,y+1,z+x),idx(x,y-1,z-x)) for x,y,z in coords]
    def adj(f,i):
        a,b,c,d=G[i]
        return f[a]+f[b]+f[c]+f[d]
    a=[1.]+[0.]*(n**3-1)
    for _ in range(70):a=[1.]+[-adj(a,i)/8 for i in range(1,len(G))]
    V=8+adj(a,0)
    d={idx(-2,0,0):0}
    for v in range(100):
        q=[i for i in d if d[i]==v]
        if not q:break
        for i in q:
            for j in G[i]:d.setdefault(j,v+1)
    src=idx(-2,0,0)
    recv=idx(2,0,0)
    def simulate(A,probe):
        u=[x*A for x in a]
        u[src]+=probe
        def term(i):
            s=max(0.,min(1.,(abs(u[i])-.32)/.10))
            assert s==float(i==0 and A>0)
            return (adj(u,i)-V*(s*s*(3-2*s))*u[i])/4
        old=u
        u=[.5*(x+term(i)) for i,x in enumerate(u)]
        frames=[old,u]
        for t in range(31):
            old,u=u,[x+term(i)-old[i] for i,x in enumerate(u)]
            frames.append(u)
        return frames
    probe=.01
    free=simulate(0,probe)
    ref=None
    out=[]
    for A in (.96,1.2,1.6):
        with_pulse=simulate(A,probe)
        alone=simulate(A,0.)
        u=[[(x-y)/probe for x,y in zip(f,g)] for f,g in zip(with_pulse,alone)]
        if ref is None:ref=u
        err=max(abs(x-y) for f,g in zip(u,ref) for x,y in zip(f,g))
        assert err<1e-10
        for i,D in d.items():
            assert next(t for t,row in enumerate(u) if abs(row[i])>1e-10)==D
        diffs=[abs(f[recv]-g[recv]/probe) for f,g in zip(u,free)]
        first=next(t for t,x in enumerate(diffs) if x>1e-10)
        assert first==5
        out.append(dict(amplitude=A,branch_energy=.375*A*A*sum(x*x for x in a),first_arrival=d[recv],first_change=first,max_scattered=max(diffs),max_vs_lowest=err))
    return dict(n=n,V=V,max_dist=max(d.values()),sites=len(d),runs=out)
r=[trial(n) for n in (9,11,13)]
Path('results.json').write_text(json.dumps(r,indent=2)+'\n')
print(r[-1])
