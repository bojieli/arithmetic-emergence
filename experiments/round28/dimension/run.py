"""Isometric-ball examples and return trace controls, Python standard library."""
from math import sqrt,pi,log2,exp,sin,gamma,fsum
from pathlib import Path
from collections import Counter
import json
p=12
N=65
R=4096
def xy_balls(maxr):
    # For endpoint of bare distance n, start from the p-residue asymptote.
    # At any extra budget >=14 an arbitrary residue correction fits.
    v=[p*(1+2*r*(r+1)) for r in range(maxr+1)]
    for n in range(maxr+1):
        for x in range(min(n,p-1)+1):
            y=n-x
            if x>y:break
            if x*y>=p-1:continue
            mult=(1 if x==y else 2)*(1 if x==0 else 2)*(1 if y==0 else 2)
            for j in range(0,15,2):
                s=n+j//2
                i=min(s-y,max(x,s//2))
                deficit=max(0,p-(2*i*(s-i)-x*y+1))
                if not deficit:break
                for r in [n+j,n+j+1]:
                    if r<=maxr:v[r]-=mult*deficit
            assert deficit==0
    return v
B=xy_balls(R)
# The first extra generator in d=3 is unit, the second is its Nth power.
def extra_shell(d,r):
    if d==4:return max(1,4*r)
    if d==3:return 2*N if r>N//2 else max(1,4*r)
    return sum((1 if i==0 else 2)*(1 if r-i==0 else 2) for i in range(N//2+1) if 0<=r-i<=N//2)
shells={d:[extra_shell(d,r) for r in range(R+1)] for d in (2,3,4)}
def V(d,r):return sum(B[r-i]*x for i,x in enumerate(shells[d][:r+1]))
def bfs(d):
    # Independent enumeration in the full product.
    origin=(0,0,0,0,0); frontier={origin};old=set(frontier)
    sizes=[1]
    for r in range(10):
        nxt=set()
        for x,y,z,u,v in frontier:
            for t in (-1,1):
                nxt.add((x+t,y,z,u,v));nxt.add((x,y+t,(z+t*x)%p,u,v))
                if d==3:
                    nxt.add((x,y,z,u+t,v));nxt.add((x,y,z,u+t*N,v))
                else:
                    nxt.add((x,y,z,(u+t)%N if d==2 else u+t,v))
                    nxt.add((x,y,z,u,(v+t)%N if d==2 else v+t))
        frontier=nxt-old
        old.update(frontier)
        sizes.append(len(old))
    assert sizes==[V(d,r) for r in range(11)]
    return sizes
checked={d:bfs(d) for d in (2,3,4)}
balls=[]
for r in [8,16,32,64,128,256,512,1024,2048]:
    b={d:V(d,r) for d in (2,3,4)}
    slopes={d:log2(V(d,r*2)/n) for d,n in b.items()}
    print(r,b,slopes)
    balls.append(dict(r=r,count=b,exponent=slopes))
assert len(set(balls[2]['count'].values()))==1
# Spectral factorization. Same XY heat trace in all models.
A=1+N*N
kappa=gamma(.25)**4*A/(64*pi**3)
def H(t,f):
    # For W + W^N with odd N=65, zero at k=0 only. Localize near 0 via the unit edge.
    if f=='long':width=1/sqrt(A*t)
    if f in ('quartic','soft'):width=min((kappa*t)**(-.25),sqrt(10/t) if f=='soft' else 1)
    if f=='unit':width=1/sqrt(t)
    def val(q):
        x=4*sin(q/2)**2
        if f=='long':return x+4*sin(q*N/2)**2
        if f=='quartic':return kappa*x*x
        if f=='soft':return kappa*x*x+.1*x
        return x
    # Integrate the entire positive half-zone by midpoint quadrature at each resolution.
    # For the long-step case discard where the unit-step exponent alone exceeds 50.
    def sample(m):
        n=int(pi*m/width)+1
        lim=n if f=='quartic' else min(n,1+int(.5*n*sqrt((500 if f=='soft' else 50)/t)))
        return fsum(exp(-t*val(pi*(i+.5)/n)) for i in range(lim))/n
    a,b=sample(16),sample(32)
    assert abs(a/b-1)<1e-10
    return b
ts=[]
for t in [1,4,16,64,256,1024,4096,16384,65536]:
    a=H(t,'long');b=H(t,'quartic')**2;c=H(t,'unit')**2
    r=dict(t=t,extra3=a,extra4tuned=b,extra4standard=c,ratio=b/a)
    if ts:
        for key in ('extra3','extra4tuned','extra4standard'):
            r['total_power_with_XY_limit_'+key]=2+log2(ts[-1][key]/r[key])
    ts.append(r)
    print(r)
assert abs(ts[-1]['ratio']-1)<1e-4
soft=[]
for j in range(1,17):
    t=4**j
    rt=H(t,'soft')**2
    if soft:last=soft[-1]['extra']
    soft.append(dict(t=t,extra=rt,asymptotic_base_exponent=2+log2(last/rt) if j>1 else None))
print(kappa,soft)
assert soft[-1]['asymptotic_base_exponent']>3.999
Path(__file__).with_name('results.json').write_text(json.dumps(dict(period=p,N=N,checked=checked,balls=balls,kappa=kappa,heat=ts,soft=soft),indent=2)+'\n')
