"""Real log wave. The receiver sees only a residue mean per base site and tick."""
from math import log,fsum,sqrt
from statistics import fmean,median,stdev
from random import Random
from pathlib import Path
import json

origin=(0,0,0)
def twist(x,kind):
    return {'linear':x,'flat':0,'double':2*x,'reverse':-x,'parity':x%2}[kind]
def edges(site,kind='linear'):
    x,y,w=site
    for i,(a,n) in enumerate(zip(site,(10,10,9))):
        for s in (-1,1):
            b=list(site)
            b[i]=(a+s)%n
            yield tuple(b),s*twist(x,kind) if i==1 else 0
def evolve(seed,kind):
    # Sparse evolution on 10 x 10 x 9 x p, exactly zero outside current front.
    p=len(seed)
    old={}
    now={origin:seed}
    output=[]
    zero=[0.]*p
    for step in range(7):
        output.append({i:fsum(row)/p for i,row in now.items()})
        if step==6:break
        new={}
        for i,row in now.items():
            v=old.get(i,zero)
            new[i]=[1.72*x-v[j]+(.004*x*log(x*x) if x else 0.) for j,x in enumerate(row)]
        for i,row in now.items():
            for j,s in edges(i,kind):
                dest=new.setdefault(j,[0.]*p)
                for k,u in enumerate(row):
                    dest[(k-s)%p]+=.04*u
        old,now=now,new
    return output

def obs(series,t,site):
    # Six neighbors and three time slices. No lifted values supplied.
    x=series[t].get(site,0.)
    return (x,series[t+1].get(site,0.),series[t-1].get(site,0.) if t else 0.,
            fsum(series[t].get(j,0.) for j,_ in edges(site)))
def gap(data):
    x,y,z,w=data
    if x<=0:return None
    return (y-1.72*x+z-.04*w)/(.008*x)-log(x)
def readout(series):
    return [obs(series,0,origin)]+[obs(series,t,(t-1,1,0)) for t in range(2,6)]
def label(values,threshold=1.e-8):
    if any(x is None for x in values):return 'invalid'
    first=values[0]
    if first<=threshold:return 'uniform'
    if abs(values[1]-first)<threshold:return 'flat'
    for t,x in enumerate(values[1:],2):
        if abs(x)<threshold:return str(t)
    return 'none'
def exact(row):
    mu=fmean(row)
    return fmean(x*log(x/mu) for x in row)/mu
def profile(u,kind,k):
    return [fmean(u[(z+twist(j,kind))%len(u)] for j in range(k)) for z in range(len(u))]
def source(rng,p,spread=.65):
    # Unknown exchangeable multiplicative fluctuations at fixed coarse command.
    base=10**rng.uniform(-1,1)
    v=[rng.uniform(1-spread,1+spread) for _ in range(p)]
    norm=fmean(v)
    return [x*base/norm for x in v]
def clean():
    r=Random(3924)
    records=[]
    maxerr=0.
    for p in range(2,11):
        for kind in (('linear','double','reverse','flat','parity') if p==5 else ('linear',)):
            for draw in range(8):
                u=source(r,p)
                series=evolve(u,kind)
                yy=readout(series)
                vals=[gap(a) for a in yy]
                direct=[exact(profile(u,kind,k)) for k in (1,2,3,4,5)]
                err=max(abs(x-y) for x,y in zip(vals,direct))
                maxerr=max(maxerr,err)
                answer=label(vals)
                if kind=='linear':assert answer==(str(p) if p<=5 else 'none')
                if kind in ('double','reverse'):assert answer=='5'
                if kind=='flat':assert answer=='flat'
                if kind=='parity':assert answer=='none'
                records.append(dict(p=p,kind=kind,answer=answer,values=vals,err=err))
    assert maxerr<1.e-9
    return records,maxerr
def distance(x,y):
    return max(abs(x[t][i]-y[t][i]) for t in range(len(x)) for i in x[t])
def controls():
    r=Random(3928)
    s=source(r,5)
    x=evolve(s,'linear')
    uniform=evolve([1.25]*5,'linear')
    anti=evolve(s+[-v for v in s],'linear')
    out=dict(antisymmetric_error=max(abs(v) for row in anti for v in row.values()),uniform_error=distance(uniform,evolve([1.25]*7,'flat')),
        repeat_error=distance(x,evolve(s*2,'linear')),
        sign_error=distance(x,evolve([s[-j%5] for j in range(5)],'reverse')),
        relabel_error=distance(x,evolve([s[(3*j)%5] for j in range(5)],'double')),
        contrast=distance(x,evolve(s,'flat')))
    assert max(q for k,q in out.items() if 'error' in k)<1.e-11
    assert out['contrast']>1.e-7
    return out

def low_order():
    # Exchangeability statistic based on the two shortest paths.
    rows=[]
    rng=Random(3911)
    for p in (4,5,6):
        for spread in (.03,.65):
            ratios=[]
            for _ in range(10000):
                s=source(rng,p,spread)
                g=exact(s)
                ratios.append(exact(profile(s,'linear',2))/g)
            blocks=[]
            for n in (10,100,500):
                hits=0
                for i in range(0,len(ratios),n):
                    r=fmean(ratios[i:i+n])
                    hits+=min(range(2,11),key=lambda q:abs(r-(q-2)/(2*(q-1))))==p
                blocks.append(dict(n=n,hits=hits,total=len(ratios)//n))
            rows.append(dict(p=p,spread=spread,expected=(p-2)/(2*(p-1)),mean=fmean(ratios),sd=stdev(ratios),blocks=blocks))
    return rows

def noise():
    rng=Random(3929)
    full={p:[evolve(source(rng,p),'linear') for _ in range(12)] for p in (4,5,6)}
    targets=[(0,origin)]+[(t,(t-1,1,0)) for t in range(2,6)]
    rows=[]
    # At first arrival x_t is affected by sensor noise, as is y_{t+1}.
    # The previous mean at the target vanishes by finite speed. Adjacent fronts
    # reuse sensors. Reconstruct noisy sums on the union for each repetition.
    for mode in ('relative','absolute'):
        for sigma in ((1.e-7,1.e-6,1.e-5) if mode=='relative' else (1.e-13,1.e-12,1.e-11)):
            counts={};n=0; batches={}
            for p,records in full.items():
                for rec in records:
                    for trial in range(100):
                        values=[]
                        cache={}
                        def measure(t,site):
                            if (t,site) not in cache:
                                a=rec[t].get(site,0.)
                                scale=abs(a) if mode=='relative' else abs(rec[0][origin])
                                cache[t,site]=a+rng.gauss(0,sigma*scale)
                            return cache[t,site]
                        for t,site in targets:
                            x=measure(t,site)
                            y=measure(t+1,site)
                            w=fsum(measure(t,j) for j,_ in edges(site))
                            values.append(gap((x,y,0.,w)))
                        batches.setdefault((p,trial),[]).append(values)
                        key=str(p)+':'+label(values,.001)
                        counts[key]=counts.get(key,0)+1
                        n+=1
            correct=sum(counts.get(k,0) for k in ('4:4','5:5','6:none'))
            batch_hits={}
            for (p,trial),sample in batches.items():
                vals=[fmean(x) for x in zip(*sample)]
                key=str(p)+':'+label(vals,.001)
                batch_hits[key]=batch_hits.get(key,0)+1
            rows.append(dict(mode=mode,sd=sigma,correct=correct,total=n,counts=counts,
                batches=batch_hits,correct_batches=sum(batch_hits.get(k,0) for k in ('4:4','5:5','6:none'))))
    return rows
records,err=clean()
res=dict(clean=records,maxerr=err,controls=controls(),low_order=low_order(),noise=noise())
print(res['maxerr'],res['controls'])
for row in res['low_order']:print(row)
for row in res['noise']:print(row['mode'],row['sd'],row['correct'],row['counts'].get('5:5'),row['correct_batches'],row['batches'].get('5:5'))
Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=1)+'\n')
