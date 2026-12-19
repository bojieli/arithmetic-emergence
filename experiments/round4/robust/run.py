from math import sqrt
from pathlib import Path
from random import Random
from itertools import product
import json
def one(n):
    def idx(x,y,z):return (x%n*n+y%n)*n+z%n
    G=[(idx(x+1,y,z),idx(x-1,y,z),idx(x,y+1,z+x),idx(x,y-1,z-x)) for x,y,z in product(range(n),repeat=3)]
    def adj(u,i):
        j,k,l,m=G[i]
        return u[j]+u[k]+u[l]+u[m]
    N=n**3
    a=[1.]+[0.]*(N-1)
    for _ in range(70):a=[1.]+[-adj(a,i)/8 for i in range(1,N)]
    V=8+adj(a,0)
    assert 7.473<V<7.475
    def trial(k,b,e,perturb):
        A=b/(V-k)
        seed=Random(n)
        def draw(t):
            v=[seed.gauss(0,1) for _ in range(N)]
            scale=t/sqrt(sum(x*x for x in v))
            return [x*scale for x in v]
        h,p=draw(.015*perturb),draw(.004*perturb)
        u=[A*x+y for x,y in zip(a,h)]
        old=[-.5*A*x+.5*y+(adj(h,i)-k*y*(i==0))/8-z for i,(x,y,z) in enumerate(zip(a,h,p))]
        def force(x):
            r=abs(x)
            if r<=.31:return 0.
            if r<.42:g=(r-.31)/.11*(k*.42+b/2+e)
            elif r<=.58:g=k*r+b/2+e
            elif r<.84:g=k*r+b/2+e+(r-.58)/.26*(b/2-e)
            else:g=k*r+b
            return g if x>0 else -g
        mx=0;err=0;sw=None;lost=None
        for t in range(257):
            coeff=A*(1 if t%3==0 else -.5)
            mx=max(mx,max(abs(x-coeff*y) for x,y in zip(u,a)))
            err=max(err,abs(u[0]-coeff))
            if sw is None and (max(map(abs,u[1:]))>.31 or (t%3==0 and not .84<=u[0]<=1.16) or (t%3!=0 and not -.58<=u[0]<=-.42)):sw=t
            if lost is None and (u[0]>0)!=(t%3==0):lost=t
            old,u=u,[x+(adj(u,i)-force(x))/4-old[i] for i,x in enumerate(u)]
        if abs(e)<=.01:assert sw is None and lost is None and err<.042 and mx<.042
        return dict(k=k,b=b,offset_mismatch=e,noise=perturb,A=A,maxcenter=err,maxall=mx,first_exit=sw,first_sign_error=lost)
    rows=[trial(k,b,e,1) for e,k,b in product([0.,-.002,.002],[5.97,6.,6.03],[1.4,1.47,1.54])]
    rows+=[trial(6.,1.47,e,0) for e in (0.,.001,.01,.05,.15,-.15)]
    return dict(n=n,V=V,rows=rows)
out=[one(n) for n in (7,9,11)]
for x in out:print(x['n'],max(r['maxall'] for r in x['rows'][:27]),[(r['offset_mismatch'],round(r['maxcenter'],4),r['first_exit'],r['first_sign_error']) for r in x['rows'][27:]])
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
