import numpy as np
from pathlib import Path
import csv
def read(path,mode):
    with np.load(next(Path(path).glob(f'mixed_{mode}_*2100_1.5_0.05_70*.npz'))) as a:return dict(a)
def pair(mode,dc,c):
    ref='../../round557/local/'
    root='../../round518/breath/r503_4' if c==1 else str(c)
    rest=ref+str(c) if dc==.02 and c!=1 else root
    move=ref+str(c) if dc==.02 and c!=1 and mode=='kick' else root
    return read(rest,'rest'),read(move,mode)
def measure(a,start,track):
    r,m=a;t=np.arange(start,2051);k='phase' if track=='peak' else 'pc'
    slope=lambda d,key:np.polyfit(t,d[key][t],1)[0]
    v=slope(m,track);w=slope(m,k)
    err=np.log(w/slope(r,k))-.5*np.log1p(-v*v)
    resid=m[k][t]-w*t
    return np.array([err,v*v/(1-v*v),v,np.std(resid),np.min(m['amp'][t])/m['amp'][0]])
def score():
    for mode,dc in [('kick',.02),('kick',.01),('boost',.02)]:
        try:sets=[pair(mode,dc,c) for c in (1-dc,1,1+dc)]
        except StopIteration:continue
        for start in [200,400]:
            for track in ['peak','centroid']:
                lo,mid,hi=[measure(a,start,track) for a in sets]
                weight=(hi[0]-lo[0])/dc/(lo[1]+hi[1])
                yield dict(mode=mode,split=dc,start=start,track=track,weight=weight,halfway=abs(weight-.062835)<.5*abs(.04754-.062835),loPPM=1e6*(lo[0]-mid[0]),hiPPM=1e6*(hi[0]-mid[0]),vLo=lo[2],vHi=hi[2],rmsMax=max(lo[3],hi[3]),minAmp=min(lo[4],hi[4]))
rows=list(score())
with open('scores.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for r in rows:print(*r.values())
