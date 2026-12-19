"""Two massive standards sampled at fixed light-phase increments. Python 3."""
from functools import lru_cache
from math import log, sqrt, cos, sin, exp
from random import Random
from statistics import mean, stdev
from pathlib import Path
import json
N=256
BETA=1/13
L=3.25
SEED=300713
rng=Random(SEED)

@lru_cache(None)
def simulate(bg,mass,beta,delta,sub=4):
    h=L/(N*sub)
    def rate(x):
        t=L*x-.5
        a=1.0 if bg=='flat' else 1+t*t/3
        c=1/a if bg=='hidden' else (exp(-.35*x) if bg=='partial' else 1.)
        return mass*(a*c)*(1+delta*x)
    def f(x,u):
        return -rate(x)**2*(1-beta*log(abs(u)**2))*u
    u,v=1+0j,1j*rate(0)
    trace=[u]
    for i in range(N*sub):
        x=i/(N*sub)
        y=(i+.5)/(N*sub)
        a=f(x,u)
        b=f(y,u+h*v/2)
        c=f(y,u+h*(v+h*a/2)/2)
        d=f((i+1)/(N*sub),u+h*(v+h*b/2))
        u+=h*(6*v+h*(a+b+c))/6
        v+=h*(a+2*b+2*c+d)/6
        if (i+1)%sub==0:trace.append(u)
    return tuple(trace)

# Detector receives ordered, uniformly light-phase-spaced complex readings only.
# Use window coordinate z=0..1 and Simpson integration.
weights=[]
for i in range(33):
    z=i/32
    w=1 if i in (0,32) else (4 if i%2 else 2)
    weights.append((w*(2-12*z+12*z*z),w*z*z*(1-z)**2))

def effective(trace,beta):
    out=[]
    for start in range(0,256,32):
        a=b=0j
        for u,(r,w) in zip(trace[start:start+33],weights):
            a-=r*u
            b+=w*(1-beta*log(abs(u)**2))*u
        out.append(.5*log(abs(a/b)))
    return out

def score(record):
    first=effective(record[0],0)
    second=effective(record[1],BETA)
    #OLS slope against fractional sample progress. Constants drop out.
    return sum((i-3.5)*(b-a) for i,(a,b) in enumerate(zip(first,second)))*8/42

def observe(bg,d,pair,noise):
    output=[]
    for m,beta,drift in ((pair[0],0.,0.),(pair[1],BETA,d)):
        phi=rng.random()*6.283185307179586
        rotation=complex(cos(phi),sin(phi))
        output.append(tuple(z*rotation+noise*complex(rng.gauss(0,1),rng.gauss(0,1))
                            for z in simulate(bg,m,beta,drift)))
    return tuple(output)

def wilson(k,n):
    p=k/n
    z=1.96
    h=z*sqrt(p*(1-p)/n+z*z/(4*n*n))
    return [(p+z*z/(2*n)+s*h)/(1+z*z/n) for s in (-1,1)]

def test(noise):
    train=[(1.65,1.05),(2.15,1.4),(1.8,1.2)]
    held=[(1.7,1.1),(2.,sqrt(1.3)),(1.95,1.3),(2.1,1.25)]
    backgrounds=['flat','curved','partial','hidden']
    calibration=[abs(score(observe(bg,0,pair,noise))) for bg in backgrounds
                 for pair in train for _ in range(40)]
    threshold=sorted(calibration)[456]
    records=[]
    for d in [0,.02,-.02,.10,-.10]:
        for bg in backgrounds:
            for pair in held:
                for _ in range(20):
                    records.append((observe(bg,d,pair,noise),bg,d))
    rng.shuffle(records)
    values=[score(record) for record,_,_ in records]
    rows=[]
    for d in [0,.02,-.02,.10,-.10]:
        group=[(v,bg) for v,(_,bg,delta) in zip(values,records) if delta==d]
        detected=sum(abs(v)>threshold for v,_ in group)
        n=len(group)
        row=dict(delta=d,n=n,detected=detected,interval=wilson(detected,n),
                 wrong_direction=sum(v*d<0 and abs(v)>threshold for v,_ in group),
                 mean_score=mean(v for v,_ in group),sd=stdev(v for v,_ in group),
                 by_bg={b:sum(abs(v)>threshold and bg==b for v,bg in group) for b in backgrounds})
        rows.append(row)
        print(noise,d,threshold,detected,n,row['mean_score'],row['by_bg'],flush=True)
    return dict(noise=noise,threshold=threshold,rows=rows)

checks=[]
for beta,m in ((0.,2.),(BETA,sqrt(1.3))):
    for d in [0,.1]:
        error=lambda a,b:max(abs(x-y) for x,y in zip(a,b))
        diff=error(simulate('flat',m,beta,d),simulate('hidden',m,beta,d))
        refine=error(simulate('curved',m,beta,d),simulate('curved',m,beta,d,8))
        assert diff<1e-11 and refine<1e-6
        checks.append(dict(m=m,d=d,invariance=diff,refinement=refine))
out=dict(seed=SEED,checks=checks,tests=[test(sd) for sd in (.0001,.001,.005)])
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
