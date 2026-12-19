"""Recover an integer harmonic from differential wrapped measurements on three rings."""
import math,random,json
from pathlib import Path
from math import pi,tau,sin,atan,remainder
Q=(3,4,5)
def phase(r,q,n):
    if n==0:return tau*r/q
    N=24*n*(q+1)//q
    assert N*q==24*n*(q+1)
    return N*atan(.5*n*sin(tau*r/(12*n*n)))
def wrap(x):return remainder(x,tau)
def design(kind):
    # Equal sums of like powers. The reference and test are taken at integer times.
    w=[(-1)**i.bit_count() for i in range(16 if kind=='long' else 8)]
    a=[1]+[0]*(len(w)-1)
    if kind=='reverse':a=[1]+[-1]*(len(w)-1)
    if kind=='same':a=[1]*len(w)
    return w,a
def sample(r,q,n,kind,noise,cubic,rng):
    w,a=design(kind)
    A,B,C=rng.uniform(-pi,pi),rng.uniform(0,40),rng.uniform(-.2,.2)
    D=rng.gauss(0,cubic)
    p=phase(r,q,n)
    return wrap(sum(s*wrap(A+t*(B+t*(C+t*D))+b*p+rng.gauss(0,noise)) for t,(s,b) in enumerate(zip(w,a))))
def run(n,kind='short',noise=.03,cubic=0.,count=25):
    w,a=design(kind)
    moment=[sum(s*t**i for t,s in enumerate(w)) for i in range(5)]
    assert moment[:3]==[0]*3
    mult=sum(x*y for x,y in zip(w,a))
    def book(n):
        return [[wrap(mult*phase(r,q,n)) for q in Q] for r in range(60)]
    def dist(a,b):return sum(wrap(x-y)**2 for x,y in zip(a,b))
    exact,ideal=book(n),book(0)
    sep=min(math.sqrt(dist(x,y)) for i,x in enumerate(exact) for y in exact[:i])
    rng=random.Random(71293)
    hits=[0,0];near=[0,0];small=[0,0]
    for _ in range(count):
        for r in range(60):
            y=[sample(r,q,n,kind,noise,cubic,rng) for q in Q]
            for j,tab in enumerate((ideal,exact)):
                pred=min(range(60),key=lambda t:dist(y,tab[t]))
                hits[j]+=pred==r
                near[j]+=(pred-r)%30==0
                small[j]+=r<4 and pred==r
    return dict(n=n,kind=kind,noise=noise,cubic=cubic,phase_multiplier=mult,moments=moment,sep=sep,N=count*60,hits=hits,mod30=near,first4=small)
rows=[run(n) for n in (5,10,20,40,80,160,320,640,1280,0)]
rows +=[run(n,k) for n in (0,40,640) for k in ('same','reverse')]
rows +=[run(640,k,.03,c) for k in ('short','long') for c in (.005,.015)]
for r in rows:print(r['n'],r['kind'],r['cubic'],r['hits'],r['mod30'],round(r['sep'],4))
assert rows[9]['hits']==[1500,1500]
assert rows[11]['mod30']==[1500,1500]
assert rows[10]['hits']==[25,25]
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
