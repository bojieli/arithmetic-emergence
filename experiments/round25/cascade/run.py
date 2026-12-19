"""Python 3, standard library only. Phase cycling in the Gaussian subsystem."""
from math import pi,tau,log,sqrt,sin
from cmath import exp
import json
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def basis(p,r):
    return [exp(1j*tau*r*j/p) for j in range(p)]
def amp(x,r):
    return sum(a*b.conjugate() for a,b in zip(x,basis(len(x),r)))/len(x)
def add(x,y,a=1):
    return [b+a*c for b,c in zip(x,y)]
def evolve(x,steps,alpha=.1):
    # Fresh launch with common velocity i sqrt(1.3) u. Retain displacement at t=1.
    d=(len(x)/12)**2
    dt=1/steps
    def acceleration(x):
        return [d*(a+b-2*c)-(1.3-alpha*log(max(abs(c)**2,1e-200)))*c
                for a,b,c in zip(x[-1:]+x[:-1],x[1:]+x[:1],x)]
    prev=add([v*(1-1j*sqrt(1.3)*dt) for v in x],acceleration(x),.5*dt**2)
    for _ in range(steps):
        prev,x=x,[2*a-b+dt**2*c for a,b,c in zip(x,prev,acceleration(x))]
    return x
def stage(x,y,k,steps,alpha=.1,seed=1):
    # No use of labels in either phase cycle or evolution.
    p=len(x)
    out=[0j]*p
    for a in basis(k,1):
        for b in basis(k,1):
            v=evolve(add(add([seed]*p,x,a),y,b),steps,alpha)
            out=add(out,v,(a*b).conjugate()/k**2)
    return out
def stats(x,r):
    p=len(x)
    spec=[abs(amp(x,j)) for j in range(p)]
    v=spec.pop(r%p)
    return dict(target=v,leakage_rms=sqrt(sum(a*a for a in spec)),largest_other=max(spec),peak=max(range(p),key=lambda j:abs(amp(x,j))**2))
def experiment(labels,p=48,k=4,steps=32,A=.15,full=True):
    a,b,c=labels
    def mode(r): return [A*v for v in basis(p,r)]
    x,y,z=map(mode,labels)
    mid=stage(x,y,k,steps)
    out=stage(mid,z,k,steps)
    t=a+b+c
    row=dict(labels=labels,p=p,k=k,steps=steps,A=A,mid=stats(mid,a+b),final=stats(out,t))
    if full:
        gain=A/sqrt(sum(abs(v)**2 for v in mid)/p)
        boosted=stage([gain*v for v in mid],z,k,steps)
        raw=evolve(add(add([1]*p,x),y),steps)
        def rerelease(v):
            return evolve(add(v,z),steps)
        knockout=add(raw,basis(p,a+b),-amp(raw,a+b))
        rawout=rerelease(raw)
        midminus=add(mid,basis(p,a+b),-amp(mid,a+b))
        row.update(filtered_knockout=abs(amp(stage(midminus,z,k,steps),t)),gain=gain,boosted=stats(boosted,t),raw=stats(rawout,t),
                   raw_knockout=abs(amp(rerelease(knockout),t)),
                   raw_change=abs(amp(rawout,t)-amp(rerelease(knockout),t)),
                   no_pump=abs(amp(stage(x,y,k,steps,seed=0),a+b)),
                   linear=abs(amp(stage(x,y,k,steps,alpha=0),a+b)),
                   no_mid=abs(amp(stage([0]*p,z,k,steps),t)))
    return row
rows=[experiment(l) for l in [(1,4,2),(1,2,3),(2,2,1),(-1,4,2),(-1,-4,-2),(8,9,10)]]
rows+=[experiment((1,4,2),k=k,full=False) for k in (2,3,5,8)]
rows+=[experiment((1,4,2),p=p,steps=s,full=False) for p,s in [(48,64),(48,128),(192,128),(192,256)]]
rows+=[experiment((1,4,2),A=A,full=False) for A in (.075,.0375)]
from itertools import product
grid=[experiment(l,full=False) for l in product(range(1,5),repeat=3)]
def score(grid):
    return [r["labels"] for r in grid if r["final"]["peak"]!=sum(r["labels"])%r["p"]]
fails=score(grid)
rescue=[experiment(l,k=8,full=False) for l in fails]
print("failures",fails,score(rescue),"range",min(r["final"]["target"] for r in grid),max(r["final"]["target"] for r in grid))
print(rows[0])
assert all(r["filtered_knockout"]<r["final"]["target"]*.01 for r in rows[:6])
assert all(max(r[k] for k in ("linear","no_mid","no_pump"))<1e-13 for r in rows[:6])
assert rows[6]["final"]["peak"]!=7 and rows[9]["final"]["peak"]==7
assert abs(rows[12]["final"]["target"]/rows[13]["final"]["target"]-1)<.001
rows=dict(controls=rows,grid=grid,rescue=rescue)
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
