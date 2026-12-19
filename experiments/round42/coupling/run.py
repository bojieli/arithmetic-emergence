"""Local positive pin. Static elimination, exact return counts and conservative dynamics."""
from math import log, log1p, fsum
from pathlib import Path
from functools import lru_cache
from itertools import product
import json
p=5
def idx(x,y,w,z):return (((x%10)*10+y%10)*9+w%9)*p+z%p
def graph(kind):
    def shift(x,y):
        return dict(area=x,reverse=-x,carry=int(y==9),quadratic=x*x,alternating=x%2)[kind]
    return [(idx(x+1,y,w,z),idx(x-1,y,w,z),idx(x,y+1,w,z+shift(x,y)),
            idx(x,y-1,w,z-shift(x,(y-1)%10)),idx(x,y,w+1,z),idx(x,y,w-1,z))
            for x,y,w,z in product(range(10),range(10),range(9),range(5))]
graphs={k:graph(k) for k in ['area','carry','reverse','alternating','quadratic']}
def connected(G):
    seen={0}
    todo=[0]
    for i in todo:
        for j in G[i]:
            if j not in seen:seen.add(j);todo.append(j)
    return len(seen)
assert all(connected(G)==4500 and all(i in G[j] for i,row in enumerate(G) for j in row) for G in graphs.values())
def counts(G):
    v=[1]+[0]*(len(G)-1)
    out=[]
    for t in range(11):
        out.append(v[0])
        v=[v[a]+v[b]+v[c]+v[d]+v[e]+v[f] for a,b,c,d,e,f in G]
    return out
def response(G,rhs,g=0.,steps=220):
    # Jacobi fixed point, contraction at most 6/7 for nonnegative g.
    u=[0.]*len(G)
    for _ in range(steps):
        u=[(rhs[i]+u[a]+u[b]+u[c]+u[d]+u[e]+u[f])/7 for i,(a,b,c,d,e,f) in enumerate(G)]
        u[0]*=7/(7+g)
    return u
def stat(G):
    source=[1.]*p+[0.]*(len(G)-p)
    pin=[1.]+[0.]*(len(G)-1)
    r=response(G,pin)
    S=fsum(r[:p])
    H=r[0]
    values={}
    for g in [.125,.25,.5,1.,2.,4.,8.]:
        values[g]=S-g*S*S/p/(1+g*H)
    full=response(G,source,g=4.)
    err=abs(fsum(full[:p])/p-values[4.])
    assert err<1e-13
    return dict(counts=counts(G),S=S,H=H,hidden=H-S/p,static=values,direct_error=err)
def potential(x):return .05*x*x*(1-2*log(abs(x))) if x else 0.
def divided(y,z):
    if y==-z:return 0.
    if y==z:return -.2*y*log(abs(y))
    m,n=sorted((abs(y),abs(z)))
    r=m/n
    t=(r-1)*(r+1)
    f=1. if not r else 0. if t==0 else 1-r*r*(log1p(t) if r>.5 else 2*log(r))/t
    return .05*(y+z)*(f-2*log(n))
@lru_cache(None)
def root(b,z):
    y=b
    for _ in range(48):
        v=b-.04*divided(y,z)
        if abs(v-y)<=1.e-15*(abs(b)+abs(y)+abs(z)):return v
        y=v
    raise ValueError('failed to converge')
def trace(G,g,nonlinear=False,offset=0,equal=False,T=14):
    amp=.25
    V=potential if nonlinear else lambda x:0.
    pin={i:g/p for i in range(p)} if equal else {offset:g}
    def energy(x,z):
        return .5*fsum(25*(x.get(i,0)-z.get(i,0))**2+x.get(i,0)*((7+pin.get(i,0))*z.get(i,0)-sum(z.get(j,0) for j in G[i]))+V(x.get(i,0))+V(z.get(i,0)) for i in x.keys()|z.keys())
    z={}
    x={i:amp for i in range(p)}
    obs=[]
    E=[]
    spread=[]
    for t in range(T+1):
        obs.append(fsum(x.get(i,0.) for i in range(p))/p)
        spread.append(fsum((x.get(i,0.)-obs[-1])**2 for i in range(p))/p)
        E.append(energy(x,z))
        rhs={i:-v for i,v in z.items()}
        for i,v in x.items():
            rhs[i]=rhs.get(i,0.)+(1.72-.04*pin.get(i,0.))*v
            for j in G[i]:rhs[j]=rhs.get(j,0.)+.04*v
        z,x=x,({i:root(b,z.get(i,0.)) for i,b in rhs.items()} if nonlinear else rhs)
    drift=max(abs(e-E[0]) for e in E)
    assert drift<1e-11
    return dict(origin=obs,variance=spread,energy=E[0],drift=drift)
def paired(g,nonlinear,equal=False):
    series={name:trace(G,g,nonlinear,equal=equal) for name,G in graphs.items()}
    ref=series['carry']['origin']
    diff={name:[a-b for a,b in zip(row['origin'],ref)] for name,row in series.items()}
    assert max(abs(a-b) for a,b in zip(diff['area'],diff['reverse']))<1e-13
    if equal or g==0:assert all(abs(x)<1e-13 for d in diff.values() for x in d)
    if not nonlinear and not equal:
        pred=-8*.25/p*g*g*.04**6
        assert max(abs(x) for x in diff['area'][:6])<1e-14
        assert abs(pred-diff['area'][6])<1e-14
        for name,multiplicity in [('alternating',12),('quadratic',4)]:
            assert max(abs(a-b) for a,b in zip(diff[name][:8],diff['area'][:8]))<1e-14
            assert abs(diff[name][8]-diff['area'][8]-multiplicity*.25/p*g*g*.04**8)<1e-14
    return dict(g=g,nonlinear=nonlinear,equal=equal,series=series,contrast=diff)
stats={name:stat(G) for name,G in graphs.items()}
for name,s in stats.items():
    print(name,s,flush=True)
    assert abs(s['S']-stats['carry']['S'])<1e-14
tests=[paired(g,nl) for nl in [False,True] for g in [0.,.5,1.,2.,4.,8.]]
tests.extend(paired(4.,nl,True) for nl in [False,True])
for t in tests:
    print(t['g'],t['nonlinear'],t['equal'],t['contrast']['area'][4:9],t['contrast']['area'][-1],flush=True)
for nl in [False,True]:
    ref=trace(graphs['area'],4.,nl)['origin']
    for offset in range(1,5):
        row=trace(graphs['area'],4.,nl,offset)['origin']
        assert max(abs(a-b) for a,b in zip(ref,row))<1e-13
Path(__file__).with_name('results.json').write_text(json.dumps(dict(stats=stats,tests=tests),indent=2)+'\n')
