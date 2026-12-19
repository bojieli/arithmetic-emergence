import numpy as np
from pathlib import Path
import csv

def get(profile,c,mode):
    if c==1:
        folder='r503_5' if profile=='weak' else 'r503_4'
        path=Path('../../round518/breath')/folder/f'{profile}_{mode}_2100_1.5_0.05_70.trace.npz'
    else:
        folder=Path('.') if profile=='weak' else Path('../../round557/local')
        path=folder/str(c)/f'{profile}_{mode}_0.0_2100_1.5_0.05_70.npz'
    with np.load(path) as d:return dict(d)

def measure(traces,start,track):
    k='phase' if track=='peak' else 'pc'
    t=np.arange(start,2051)
    slope=lambda a,key:np.polyfit(t,a[key][t],1)[0]
    rest,kick=traces
    v=slope(kick,track)
    w=abs(slope(rest,k))
    return np.array([np.log(w),np.log(abs(slope(kick,k))/w)-.5*np.log1p(-v*v),v*v/(1-v*v),v,min(np.min(a['amp'][t])/a['amp'][0] for a in traces)])

def score():
    for family,pred in [('mixed',.062834803),('weak',.024974443)]:
        try:sets=[[get(family,c,m) for m in ('rest','kick')] for c in (.98,1,1.02)]
        except FileNotFoundError:continue
        for start in (200,400):
            for track in ('peak','centroid'):
                lo,mid,hi=[measure(a,start,track) for a in sets]
                r,delta=(hi-lo)[:2]/.04
                alpha=delta/((hi[2]+lo[2])/2)
                yield dict(profile=family,start=start,track=track,restSlope=r,restPrediction=3*pred,restRelDiffPct=100*(r/(3*pred)-1),weight=alpha,staticWeight=pred,loPPM=1e6*(lo[1]-mid[1]),hiPPM=1e6*(hi[1]-mid[1]),vLo=lo[3],vHi=hi[3],ampMin=min(lo[4],hi[4]))
if __name__=='__main__':
    rows=list(score())
    with open('scores.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    for x in rows:print(*list(x.values())[:3],*(round(z,6) for z in list(x.values())[3:]))
