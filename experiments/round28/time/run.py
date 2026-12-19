"""Poisson causal diamonds. Python 3 standard library only."""
from math import pi, gamma, sqrt
from statistics import mean, stdev
from pathlib import Path
import random,json

SEED=280713
TRIALS=500
intervals=((0.,1.),(2.,1.5))
rng=random.Random(SEED)

def unit_volume(d):
    return pi**((d-1)/2)/gamma((d+1)/2)/(2**(d-1)*d)

def g(t):
    return 1+t*t/3

def avg_g(d,c,T):
    return 1+(c*c+T*T/(2*(d+1)*(d+2)))/3

def sample_t(d,c,T):
    r=.5*T*rng.random()**(1/d)
    return c+rng.choice((-1,1))*(T/2-r),r

def sample_points(n,d,c,T):
    points=[]
    for _ in range(n):
        t,r=sample_t(d,c,T)
        v=[rng.gauss(0,1) for _ in range(d-1)]
        scale=r*rng.random()**(1/(d-1))/sqrt(sum(x*x for x in v))
        points.append((t,*(x*scale for x in v)))
    return sorted(points)

def order(points):
    strict=[]
    depth=[]
    for i,p in enumerate(points):
        before=[j for j,q in enumerate(points[:i])
                if (p[0]-q[0])**2>sum((x-y)**2 for x,y in zip(p[1:],q[1:]))]
        strict.append(before)
        depth.append(1+max((depth[j] for j in before),default=0))
    return strict,max(depth),sum(map(len,strict))

def poisson(mu):
    # Waiting-time construction in integrated intensity.
    t=rng.expovariate(1)
    n=0
    while t<mu:
        n+=1
        t+=rng.expovariate(1)
    return n

def draw(d,c,T,base):
    mu=base*T**d
    flat=poisson(mu)
    # Thin uniform volume proposals to simulate a nonstationary Poisson process.
    cap=g(abs(c)+T/2)
    varying=0
    weighted=0.
    for _ in range(poisson(mu*cap)):
        w=g(sample_t(d,c,T)[0])
        if rng.random()*cap<w:
            varying+=1
            weighted+=1/w
    return flat,varying,weighted

def stats(vals,truth):
    return dict(mean=mean(vals),sd=stdev(vals),bias=mean(vals)-truth,
        rmse=sqrt(mean((x-truth)**2 for x in vals)),mean_se=stdev(vals)/sqrt(len(vals)))

out=dict(seed=SEED,trials=TRIALS,intervals=intervals,dimensions={})
for d in (2,3,4):
    V=unit_volume(d)
    chains=[]
    links=[]
    for k in range(30):
        points=sample_points(64,d,0,1)
        a=order(points)
        b=order([tuple(3*x for x in p) for p in points])
        assert a==b
        chains.append(a[1])
        links.append(a[2])
    result=dict(volume_coefficient=V,matched_orders=len(chains),fixed_count=64,
                chain_lengths=chains,comparable_pairs=links,densities={})
    for base in (16,256):
        trials=[[draw(d,c,T,base) for c,T in intervals] for _ in range(TRIALS)]
        rows={}
        for j,kind in enumerate(('uniform','varying','weighted')):
            counts=[[v[j] for v in pair] for pair in trials]
            times=[[(n/base)**(1/d) for n in pair] for pair in counts]
            ratio=[b/a for a,b in times if a>0]
            checks=[]
            for idx,(c,T) in enumerate(intervals):
                expected=base*T**d*(avg_g(d,c,T) if j==1 else 1.)
                s=stats([pair[idx] for pair in counts],expected)
                assert abs(s['bias']) < 5*s['mean_se']
                checks.append(s)
            asymptotic=1.5*((avg_g(d,*intervals[1])/avg_g(d,*intervals[0]))**(1/d) if j==1 else 1.)
            rows[kind]=dict(count_checks=checks,time1=stats([a for a,b in times],1.),
                    time2=stats([b for a,b in times],1.5),ratio=stats(ratio,1.5),
                    skipped=TRIALS-len(ratio),ratio_limit=asymptotic)
            print(d,base,kind,*(round(x,5) for x in (rows[kind]['time1']['rmse'],mean(ratio),rows[kind]['ratio']['rmse'],asymptotic)))
        result['densities'][base]=dict(rate=base/V,results=rows)
    out['dimensions'][d]=result
out['same_order_conformal_times']=[T*(1+(c*c+T*T/12)/3) for c,T in intervals]
out['same_order_conformal_ratio']=out['same_order_conformal_times'][1]/out['same_order_conformal_times'][0]
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
