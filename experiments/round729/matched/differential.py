import numpy as np
from pathlib import Path
d=np.genfromtxt('pairs.csv',delimiter=',',names=True)
with Path('differential.txt').open('w') as f:
 for m in (0,1,2):
  for h in (.016,.008,.004):
   for dt in (.5,.25):
    for r in (.8,1.6):
     s=d[(d['medium']==m)&(d['h']==h)&(d['dt_h']==dt)&(d['winding_mass']==r)]
     if not len(s):continue
     assert list(s['k'])==[1,2]
     a,b=s
     residual=s['ratio']-s['finite']
     delta_geom=s['ratio']-s['geom']
     pred_v=s['v_finite'][0]-s['v_finite'][1]
     pred_ratio=s['finite'][0]-s['finite'][1]
     print('m h dt/h winding',m,h,dt,r,'dv observed predicted',a['delta_v_k1_k2'],pred_v,'ratio diff observed predicted',a['delta_ratio_k1_k2'],pred_ratio,'relative finite discrepancy',residual[0]-residual[1],'geometric discrepancy',delta_geom[0]-delta_geom[1],file=f)
