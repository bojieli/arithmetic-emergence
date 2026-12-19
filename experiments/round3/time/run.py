"""A clock read from two frames of the local oscillator. No inverse velocity restriction."""
from itertools import product
from random import Random
from math import sqrt,pi
import json
from pathlib import Path
def test(n):
    def j(x,y,z):return (x%n*n+y%n)*n+z%n
    g=[(j(x+1,y,z),j(x-1,y,z),j(x,y+1,z+x),j(x,y-1,z-x)) for x,y,z in product(range(n),repeat=3)]
    def adj(u,i):
        a,b,c,d=g[i]
        return u[a]+u[b]+u[c]+u[d]
    N=n**3
    a=[1.]+[0.]*(N-1)
    for _ in range(68):a=[1.]+[-adj(a,i)/8 for i in range(1,N)]
    V=8+adj(a,0)
    def C(u):
        return [.5*u[i]+(adj(u,i)-(V*u[i] if i==0 else 0.))/8 for i in range(N)]
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    def norm(v):return sqrt(dot(v,v))
    lengths=(.018,.006)
    rows=[]
    for r in range(3):
        rng=Random(n*100+r)
        def draw(e):
            v=[rng.gauss(0,1) if r==0 or i<(5 if r==1 else 1) else 0. for i in range(N)]
            h=e/norm(v)
            return [x*h for x in v]
        h=draw(lengths[0]);p=draw(lengths[1])
        u=[x+y for x,y in zip(a,h)]
        old=[x-y for x,y in zip(C(u),p)]
        def energy(u,old):
            return .5*(dot(u,u)+dot(old,old))-dot(C(u),old)
        E=energy(u,old)
        worst=de=0.
        signs=[]
        for t in range(513):
            signs.append(u[0]>0)
            if t:
                phase=0 if signs[-1] else 1 if signs[-2] else 2
                assert phase==t%3
            f=1 if t%3==0 else -.5
            worst=max(worst,max(abs(x-f*y) for x,y in zip(u,a)))
            if t%16==0:de=max(de,abs(energy(u,old)/E-1))
            def step(i):
                s=max(0.,min(1.,(abs(u[i])-.32)/.10))
                assert s==float(i==0)
                return u[i]+(adj(u,i)-V*s*s*(3-2*s)*u[i])/4-old[i]
            old,u=u,[step(i) for i in range(N)]
        rows.append(dict(n=n,V=V,case=r,max_error=worst,energy_drift=de,decoded=512))
    return rows
out=[r for n in (7,11,13) for r in test(n)]
print(max(r['max_error'] for r in out),max(r['energy_drift'] for r in out),sum(r['decoded'] for r in out))
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
