from pathlib import Path
import numpy as np
base=Path('../../round518/breath')
exec((base/'fit.py').read_text().split('def compare')[0])
def load(fam,mode,s,folder):
 return dict(np.load(folder/f'{fam}_{mode}_{s}2100_1.5_0.05_70.trace.npz'))
def period(t,x):return fit(t,x)[0]
for fam in ['mixed','pure']:
 for start in (200,400):
  for track,key in [('peak','amp'),('centroid','ac')]:
   t=np.arange(start,2051)
   for mode in ['rest','kick']:
    folder=base/('r518_4' if mode=='rest' else 'r526')
    pair=[load(fam,mode,s,folder) for s in ('0.005_','-0.005_')]
    a,b=[np.log(d[key][t]) for d in pair]
    center=.5*(a+b)
    if mode=='kick':center=.25*center+.75*np.log(load(fam,mode,'',base/'r503_4')[key][t])
    v=np.mean([np.polyfit(t,d[track][t],1)[0] for d in pair])
    p,m=[period(t,center+s*(a-b)/4) for s in (1,-1)]
    print(fam,start,track,mode,'priorV',round(v,6),'plus minus diff',*np.round([p,m,period(t,a-b)],4))
