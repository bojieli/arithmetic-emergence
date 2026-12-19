"""Ensemble first-hit inference from repeated impulses. Python 3.9+, stdlib."""
from collections import defaultdict, Counter
from math import sqrt,erfc,ceil
from pathlib import Path
import json,random
if not __debug__:raise RuntimeError('assertions required')
O=(0,0,0)
R=12
W=16
SIG=2**-12
Z=5.5
NVAL=(1,64,4096,262144,2**26,2**32)
def ball():
    d={O:0}
    frontier={O}
    for i in range(1,R+1):
        frontier={q for x,y,z in frontier for q in
                  ((x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)) if q not in d}
        d.update(dict.fromkeys(frontier,i))
    return d

def traces(d):
    # Integer recurrence for 4^t u_t. Use z=w+xy for detector addressing.
    data={p:[] for p in d}
    old={};now={O:1}
    for i in range(W+1):
        for (x,y,z),v in data.items():v.append(now.get((x,y,z-x*y),0)/4**i)
        nxt=defaultdict(int)
        for (x,y,w),v in now.items():
            nxt[x,y,w]+=4*v
            nxt[x+1,y,w-y]+=v
            nxt[x-1,y,w+y]+=v
            nxt[x,y+1,w]+=v
            nxt[x,y-1,w]+=v
        for p,v in old.items():nxt[p]-=16*v
        old,now=now,nxt
    for p,r in d.items():
        assert not any(data[p][:r]) and data[p][r]>=4**-r
    return data

def Q(z):return erfc(z/sqrt(2))/2
def evaluate(hist,n,rho,aware):
    actual=SIG*sqrt(rho+(1-rho)/n)
    threshold=Z*(actual if aware else SIG/sqrt(n))
    bins=[0.]*4
    for (r,wave),freq in hist.items():
        surv=1.
        for t,a in enumerate(wave):
            success=Q((threshold-a)/actual)
            bins[0 if t<r else 1 if t==r else 2]+=freq*surv*success
            surv*=1-success
        bins[3]+=freq*surv
    k=sum(hist.values())
    assert abs(sum(bins)-k)<1e-7
    return dict(N=n,rho=rho,aware=aware,threshold=threshold,
                **{key:v/k for key,v in zip(('early','correct','late','censored'),bins)})

def main():
    d=ball();data=traces(d)
    def hist(lo,hi):
        return Counter((r,tuple(data[p])) for p,r in d.items() if lo<=r<=hi)
    fit=hist(1,8);test=hist(9,12)
    assert len(d)==8871 and sum(test.values())==7078
    false_bound=sum(test.values())*(W+1)*Q(Z)
    assert false_bound<.01
    pilot=[evaluate(fit,n,0,True) for n in NVAL]
    selected=next(row['N'] for row in pilot if row['correct']>=.99)
    hold=[evaluate(test,n,rho,aware) for rho,aware in [(0,True),(.01,True),(.01,False)] for n in NVAL]
    # One independent noisy pooled observation at each held-out detector.
    rng=random.Random(781224)
    checks=[]
    for row in hold:
        n=row['N'];rho=row['rho'];sd=SIG*sqrt(rho+(1-rho)/n)
        m=0
        for p,r in sorted(d.items()):
            if r<=8:continue
            hit=next((t for t,a in enumerate(data[p]) if a+sd*rng.gauss(0,1)>=row['threshold']),None)
            m+=hit==r
        empirical=m/sum(test.values())
        assert abs(empirical-row['correct'])<.04
        checks.append(empirical)
    # Exact iid one-sided sufficient bound for one site's >=99% correct recovery.
    # 2.33 standard errors exceeds the 99th percentile, leaving room for 12 earlier ticks.
    assert (1-Q(Z))**12*(1-Q(2.33))>.99
    bound={r:ceil(((Z+2.33)*SIG*4**r)**2) for r in range(6,13)}
    out=dict(assumptions=dict(sigma=SIG,horizon=W,z=Z,seed=781224),pilot_sites=sum(fit.values()),
             test_sites=sum(test.values()),false_bound_iid_or_aware=false_bound,pilot=pilot,
             selected=selected,holdout=hold,mc_accuracies=checks,axis_sufficient_iid=bound)
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
    print('N from pilot',selected,'null bound',false_bound,'axis',bound)
    for row in pilot+hold:print(*(round(row[k],7) for k in ('N','rho','aware','early','correct','late','censored')))
    print('max MC deviation',max(abs(v-r['correct']) for v,r in zip(checks,hold)))
if __name__=='__main__':main()
