"""Static conformal factor identification using transported clocks and light.
Standard Python 3.10+. All recorded times are synthetic.
"""
import math, statistics,random,json
from pathlib import Path
X=(0.,.4,.6,.8,1.)
# All optical paths lie in the Euclidean disk of radius one. At the origin Omega=1.
def omega(r,K=0.,lam=0.):
    b=r*r*math.prod(1-(r/x)**2 for x in X[1:])
    return math.exp(lam*b)/(1+K*r*r/4)
def capture(K,lam,sd,seed,cycle,gain,extra=None):
    rng=random.Random(seed)
    sites=X if extra is None else X+(extra,)
    m=len(sites)
    ranges=[];spans=[]
    for k in range(m):
        rx=[];tx=[]
        for j,r in enumerate(sites):
            # Independent central time reference. Pulse separation = 1.
            # Transport/repositioning does not enter the stationary proper-time intervals.
            device=(j+k)%m if cycle else j
            drift=omega(sites[device],1) if gain=='device' else 1.
            if gain=='site':drift*=omega(r,1)
            offset=rng.uniform(-10,10)
            rate=drift*omega(r,K,lam)
            # Event timestamps, unsynchronized observer clocks.
            tx.append([offset+rate*(r+t)+rng.gauss(0,sd) for t in (0.,1.)])
            rx.append(2*r+rng.gauss(0,sd))
        ranges.append(rx);spans.append(tx)
    return ranges,spans
def read(data):
    rx,tx=data
    r=[statistics.mean(c)/2 for c in zip(*rx)]
    lograte=[statistics.mean(math.log(b-a) for a,b in c) for c in zip(*tx)]
    ratio=[math.exp(y-lograte[0]) for y in lograte]
    x=[a*a/4 for a in r[1:5]]
    y=[1/w-1 for w in ratio[1:5]]
    k=math.fsum(a*b for a,b in zip(x,y))/math.fsum(a*a for a in x)
    return k,(ratio[-1]-1/(1+k*r[-1]**2/4)) if len(r)>5 else None
def bulk(K,sd,cycle=True,gain='none',lam=0.,extra=None,n=512):
    vals=[read(capture(K,lam,sd,400+i,cycle,gain,extra)) for i in range(n)]
    v,res=zip(*vals)
    out=dict(K=K,actual_center=K-4*lam,sd=sd,cycle=cycle,gain=gain,lam=lam,extra=extra,n=n,
       mean=statistics.mean(v),spread=statistics.pstdev(v),rmse=math.sqrt(statistics.mean((t-K+4*lam)**2 for t in v)),
       target025=sum(abs(t-K+4*lam)<.25 for t in v))
    if extra is not None:
        out.update(holdout_mean=statistics.mean(res),holdout_sd=statistics.pstdev(res),
                   holdout_rejections=sum(abs(t)>.005 for t in res))
    return out
def main():
    rows=[bulk(K,sd) for sd in (0.,.002,.02) for K in (-1,0,1)]
    for g in ('device','site'):
        for cy in (False,True):
            rows.append(bulk(0,.002,cy,g))
    for lam in (0.,-.5):
        rows.append(bulk(0,.002,lam=lam,extra=.25))
    assert max(t['rmse'] for t in rows if not t['sd'])<1e-12
    for i in range(40):
        assert capture(0,0,.002,i,True,'none')==capture(0,-.5,.002,i,True,'none')
        assert capture(0,0,.002,i,True,'site')==capture(1,0,.002,i,True,'none')
        assert capture(0,0,.002,i,False,'device')==capture(1,0,.002,i,False,'none')
    assert rows[10]['rmse']<.03 and rows[12]['mean']>.95
    assert rows[-1]['holdout_rejections']>500
    print(json.dumps(rows,indent=1))
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
