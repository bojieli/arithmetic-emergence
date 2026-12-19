from pathlib import Path
import numpy as np
base=Path('../../round518/breath')
exec((base/'fit.py').read_text().split('def compare')[0])
for fam in ['mixed','pure']:
 for start in [200,400]:
  t=np.arange(start,2051)
  for det,key in [('peak','amp'),('centroid','ac')]:
   prior=[]
   for mode,folder in [('rest','r518_4'),('kick','r526')]:
    a=[np.load(base/folder/f'{fam}_{mode}_{sig}0.005_2100_1.5_0.05_70.trace.npz') for sig in ('','-')]
    x=[np.log(d[key][t]) for d in a]
    v=np.array([np.polyfit(t,d[det][t],1)[0] for d in a])
    y=[fit(t,z) for z in x]
    wave=[A*np.cos(2*np.pi*(t-t.mean())/P-p) for P,R,A,p in y]
    T=fit(t,x[0]-x[1])[0];syn=fit(t,wave[0]-wave[1])[0]
    prior.append(np.array([y[0][0],y[1][0],T,syn]))
   print(fam,start,det,'periods + − difference synthetic',*np.round(prior,2).tolist(),'errors%',np.round(100*(prior[0]/prior[1]/np.sqrt(1-np.r_[v,v.mean(),v.mean()]**2)-1),3))
