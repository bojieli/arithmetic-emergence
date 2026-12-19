"""Blind optical curvature test using radar times. Standard Python 3.10+."""
import random,math,statistics,json
from pathlib import Path
tau=math.tau
def points(K,r,angles):
    # Ambient embeddings, independent distance generation.
    if K==1:z=math.cos(r);u=math.sin(r)
    elif K==-1:z=math.cosh(r);u=math.sinh(r)
    else:z=1;u=r
    return [(z,u*math.cos(t),u*math.sin(t)) for t in angles]
def dist(K,a,b):
    if K==0:return math.dist(a,b)
    p=a[0]*b[0]+K*(a[1]*b[1]+a[2]*b[2])
    return math.acos(min(1,p)) if K==1 else math.acosh(max(1,p))
def generate(K,r,seed,slow,latency,noise):
    rng=random.Random(seed)
    w=[rng.uniform(.7,1.3) for _ in range(8)]
    angles=[tau*sum(w[:j])/sum(w) for j in range(8)]
    ring=points(K,r,angles)
    o=(1.,0.,0.)
    # Report one and two round trips as elapsed times with one startup latency per burst.
    def pulse(a,b):
        L=2*slow*dist(K,a,b)
        return [latency+i*L+rng.gauss(0,noise) for i in (1,2)]
    return [pulse(o,b) for b in ring],[pulse(a,b) for a,b in zip(ring,ring[1:]+ring[:1])]
def decode(data,correct):
    R,C=data
    def unit(v):return (v[1]-v[0])/2 if correct else v[0]/2
    r=statistics.mean(map(unit,R));edges=list(map(unit,C))
    # Dimensionless unknown h=K_opt*r^2, independent of speed calibration.
    def f(h):
        if h==0:return sum(2*math.asin(d/(2*r)) for d in edges)-tau
        s=math.sqrt(abs(h));S=math.sin if h>0 else math.sinh
        den=S(s)
        return sum(2*math.asin(S(s*d/(2*r))/den) for d in edges)-tau
    lo,hi=-2.,1.4
    if f(lo)>0 or f(hi)<0:raise ValueError('outside model')
    for _ in range(44):
        h=(lo+hi)/2
        if f(h)<0:lo=h
        else:hi=h
    return h/(r*r)
def condition(K,r,slow=1,latency=0,noise=0,correct=True,n=128):
    vals=[decode(generate(K,r,94506+i,slow,latency,noise),correct) for i in range(n)]
    expected=K/(slow*slow)
    return dict(K=K,r=r,slow=slow,startup=latency,noise=noise,corrected=correct,n=n,
        target=expected,mean=statistics.mean(vals),sd=statistics.pstdev(vals),worst=max(abs(x-expected) for x in vals),
        pass_025=sum(abs(x-expected)<.25 for x in vals))
def main():
    rows=[]
    for K in [-1,0,1]:
        for r in [.25,.5,.8]:
            for noise in [0,.0002,.002]:
                rows.append(condition(K,r,noise=noise))
        rows.append(condition(K,.5,slow=2))
        for correct in [False,True]:rows.append(condition(K,.5,latency=.04,correct=correct))
    assert all(s['worst']<1e-9 for s in rows if s['corrected'] and s['noise']==0)
    for row in rows:
        if row['r']==.5:print(row['K'],row['noise'],row['slow'],row['startup'],row['corrected'],round(row['mean'],5),round(row['sd'],5),row['pass_025'])
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
