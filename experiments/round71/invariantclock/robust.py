"""Supplementary deterministic exterior uncertainty bounds, no spectral or geometric fits."""
from pathlib import Path
from run import load
import math,json,cmath
def stream(series,j):
    x=[];r=[];w=[];prev=None
    for t in range(151):
        k=t*12+j
        z=complex(series[k],series[k+1])
        r.append(abs(z));w.append(series[k+8])
        x.append(cmath.phase(z) if prev is None else x[-1]+cmath.phase(z/prev))
        prev=z
    return x,r,w
def certify(A,factor):
    eps=1.e-10
    min_step=10;max_step=-10;radius=math.inf;phases=[]
    for x,r,w in A:
        if any(z<=factor*v+eps for z,v in zip(r,w)):return dict(pass_bound=False)
        alpha=[math.asin(v*factor/z) for z,v in zip(r,w)]
        if abs(x[0])+alpha[0]>=math.pi-eps:return dict(pass_bound=False)
        for j in range(1,len(x)):
            d=x[j]-x[j-1];dmax=alpha[j]+alpha[j-1]
            min_step=min(min_step,d-dmax);max_step=max(max_step,d+dmax)
        radius=min(radius,min(z-factor*v for z,v in zip(r,w))/(r[0]+factor*w[0]))
        phases.append((x,alpha))
    (x,a),(y,b)=phases
    peak=max(abs(p-q)+u+v for p,q,u,v in zip(x,y,a,b))
    return dict(min_step=min_step,max_step=max_step,min_ratio=radius,max_lag=peak,
                pass_bound=min_step>eps and max_step<math.pi/2-eps and radius>.25+eps and peak<.15-eps)
def bounds(r,j):
    A=[stream(r[k:k+1812],j) for k in (662,2474)]
    lo,hi=0.,100.
    plain=certify(A,0);unit=certify(A,1)
    if plain['pass_bound']:
        for _ in range(26):
            m=(lo+hi)/2
            if certify(A,m)['pass_bound']:lo=m
            else:hi=m
    return dict(interior=plain,observed_budget=unit,scale_floor=lo)
def analyze(D):
    groups={}
    for (axis,a,b,mode),R in D.items():
        g=groups.setdefault((axis,mode),[])
        g.append(dict(a=a,b=b,first=bounds(R[-1],0),third=bounds(R[-1],3)))
    out=[]
    for (axis,mode),trials in groups.items():
        row=dict(axis=axis,mode=mode,n=len(trials),trials=trials)
        for case in ('first','third'):
            g=[t[case] for t in trials]
            row[case]=dict(interior=sum(t['interior']['pass_bound'] for t in g),
                           certified=sum(t['observed_budget']['pass_bound'] for t in g),
                           scale=min(t['scale_floor'] for t in g))
        out.append(row)
        print(axis,mode,len(trials),row['first'],row['third'])
    return out
if __name__=='__main__':
    Path('robust.json').write_text(json.dumps(analyze(load('samples.txt')),indent=1)+'\n')
