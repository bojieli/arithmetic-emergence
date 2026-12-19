"""Preregistered physical contrast and single-run decoders, Python 3 standard library."""
from pathlib import Path
from statistics import median
from launch import jobs
import math,cmath,json,hashlib
sha={}
def read(stage):
    out={}
    path=Path(stage+'.txt')
    sha[stage]=hashlib.sha256(path.read_bytes()).hexdigest()
    for row in path.read_text().splitlines():
        x,h,n,g,d,v,e,t,*a=map(float,row.split())
        assert len(a)==16 and all(map(math.isfinite,a))
        r=out.setdefault((int(g),int(d),v,e),[])
        assert t==len(r)
        r.append(a)
    expected=set()
    for m,h,n,T,g,d,v,e in jobs(stage):
        for s in ((1,-1) if v else (1,)):
            expected.add((g,d,v,s*e))
            assert len(out[g,d,v,s*e])==T+1
    assert set(out)==expected
    return out
def unwrap(a):
    phase=[a[0]]
    for x,y in zip(a,a[1:]):phase.append(phase[-1]+math.remainder(y-x,math.tau))
    return phase
def filter_phase(r):
    y=[a[9]*cmath.exp(1j*a[8]) for a in r]
    A=[.5*(y[i]+(y[i+1]-y[i-1])/(2j*math.sin(1.3))) for i in range(1,len(r)-1)]
    C=unwrap([a[6] for a in r[1:-1]])
    return A,C
def calibration(r):
    A,C=filter_phase(r)
    assert len(A)==60
    P=unwrap([cmath.phase(a) for a in A])
    ph=sum(cmath.exp(1j*(p-c)) for p,c in zip(P[19:],C[19:]))/41
    m=sum(C)/60
    slope=sum((c-m)*p for c,p in zip(C,P))/sum((c-m)**2 for c in C)
    return dict(fixed=[1.,cmath.phase(ph)],frequency=[slope,sum(P)/60-slope*m],coherence=abs(ph))
def decode(r,s,m,b):
    A,C=filter_phase(r)
    q=[s*(a*cmath.exp(-1j*(m*c+b))).real for a,c in zip(A[120:],C[120:])]
    assert len(q)==119
    k=sum(a>0 for a in q);h=sum(a>.25 for a in q)
    return dict(sign=s,correct=k,margin_success=h,min_margin=min(q),median_margin=median(q),passed=k/119>=.99 and h/119>=.95)
def physical(r,z):
    assert all(a[10:]==b[10:] for a,b in zip(r,z))
    assert all(0<=a[13]<=a[11]*(1+1e-9) and a[11]<=a[10]*(1+1e-9) for a in r)
    w=r[121:240]
    q=dict(initial=r[0][11],core_initial=median(a[13]/r[0][11] for a in w),core=median(a[13]/a[11] for a in w),
           start=median(a[14]/a[11] for a in w),axial=median(a[15]/a[11] for a in w),
           all_core=median(a[12]/a[10] for a in w),total=median(a[11]/r[0][11] for a in w),
           max_gap=max(math.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(r,z)))
    q['status']='retained' if q['core_initial']>=.25 and q['core']>=.5 else 'depleted' if max(q['core_initial'],q['core'])<=.01 else 'mixed'
    return q
if __name__=='__main__':
    test=read('test')
    cal=read('calibration')
    assert all(r[:-1]==test[k] for k,r in cal.items())
    params={g:calibration(cal[g,0,0,.01]) for g in range(4)}
    rows=[]
    for stage,data in [('test',test),('larger',read('larger'))]:
        for (g,d,v,e),r in data.items():
            if not v or e<0:continue
            contrast=physical(r,data[g,d,v,-e])
            obj=dict(stage=stage,mode=g,axis=d,v=v,contrast=contrast)
            for key in ('fixed','frequency'):
                both=[decode(data[g,d,v,s*e],s,*params[g][key]) for s in (1,-1)]
                obj[key]=dict(samples=both,passed=all(a['passed'] for a in both))
            rows.append(obj)
            print(stage,g,d,v,contrast['status'],*[f"{contrast[k]:.3g}" for k in ('core_initial','core','start','axial','total')],*[(obj[k]['passed'],min(a['correct'] for a in obj[k]['samples'])) for k in ('fixed','frequency')])
    Path('results.json').write_text(json.dumps(dict(sha256=sha,stationary=params,runs=rows),indent=2,allow_nan=False)+'\n')
