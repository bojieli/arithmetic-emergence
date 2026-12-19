from pathlib import Path
from math import *
from statistics import fmean
from cmath import phase
from bisect import bisect_left
from design import jobs
import json
paths=('nominal','drift','charge','intensity','axis','projected')
def read(c,name,spectral=False):
    lines=Path(name+('.spec' if spectral else '.txt')).read_text().splitlines();data=[];stop=None
    L=c['period'];h=c['h'];time=0;unwrapped=[None]*3
    for line in lines:
        if line.startswith('STOP'):
            stop=int(line.split()[1]);break
        v=list(map(float,line.split()[0 if spectral else 1:]))
        assert len(v)==(23 if spectral else 49) and all(map(isfinite,v))
        assert v[0]==len(data)*c['spacing']
        t=v[0]*h;I,Q,P=v[1:4];j=4 if spectral else 11
        ell=18 if spectral else 41
        at=v[j:j+2]+[v[ell]]
        for k,z in enumerate(at):
            u=unwrapped[k]
            unwrapped[k]=z if u is None else u+remainder(z-u,L)
        pp=[c['nominal']*(t-34.35),c['origin']+c['drift']*t,*unwrapped[:2],0.,unwrapped[2]]
        scan={}
        for i,key in enumerate(paths):
            pos=pp[i];x=ell+2 if i==5 else j+4+2*i
            r=dict(x=pos,signal=complex(v[x],v[x+1]))
            if not spectral and i!=4:
                a=45 if i==5 else 25+4*i
                r.update(intensity=v[a],charge=v[a+1],momentum=v[a+2],negative=v[a+3])
            scan[key]=r
        wt=dict(t=t,I=I,Q=Q,P=P,circQ=v[j+2],circI=v[j+3],paths=scan,circP=v[ell+1],Qt=v[22 if spectral else 7])
        if not spectral:wt.update(negative=v[4]/Q,mu=v[5],mu2=v[6],raw=v[7],action=v[8],peak=v[9]*c['h']/.2,mu_peak=v[10])
        data.append(wt)
    assert stop is not None or data[-1]['t']==c['T']
    return data,stop
def compare(x,y):
    out=dict(power=max(abs(a['I']/b['I']-1) for a,b in zip(x,y)),
         action=max(abs(a['Q']/b['Q']-1) for a,b in zip(x,y)),
         momentum=max(abs(a['P']/b['P']-1) for a,b in zip(x,y)),
         circQ=max(abs(a['circQ']-b['circQ']) for a,b in zip(x,y)))
    out['projectedQ']=max(abs(a['Qt']-b['Qt']) for a,b in zip(x,y))/y[0]['Qt']
    out['circP']=max(abs(a['circP']-b['circP']) for a,b in zip(x,y))
    out['signal']={}
    for k in paths:
        val=[a['paths'][k]['signal'] for a in x];ref=[b['paths'][k]['signal'] for b in y]
        out['signal'][k]=max(abs(z-w) for z,w in zip(val,ref))/max(map(abs,ref))
    return out
