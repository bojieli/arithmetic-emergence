import sys,csv
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0,'../../round1319/feedback')
from series import pairs,m
def bound(path,case):
 a=np.fromfile(path,dtype='<f8').reshape(9601,383)
 u=a[:,8:133]@pairs[case].T/125
 v=a[:,133:258]@pairs[case].T/125
 phase=np.unwrap(np.angle(u[:,::2]+1j*u[:,1::2]-1j*(v[:,::2]+1j*v[:,1::2])/m),axis=0)
 r=(phase[4800:]-phase[2400:-2400])/(phase[2400]-phase[0])
 lo,hi=r.min(axis=0),r.max(axis=0)
 assert np.all(lo>0)
 lower=(hi-lo)/(hi+lo)
 # Solve in ppm around c=1 for numerical conditioning.
 H=np.vstack((np.diag(lo),np.diag(hi),r*[1,-1]))
 b=np.r_[np.ones(4),np.zeros(len(r))]
 d=(H.sum(axis=1)-b)*1e6
 M=np.vstack((H,-H))
 ans=linprog([0,0,1],np.c_[M,-np.ones(len(M))],np.r_[-d,d],bounds=[(-1e6,None)]*2+[(0,None)],method='highs')
 assert ans.success,ans.message
 x,y,e=ans.x
 measured=np.abs(H@ans.x[:2]+d).max()
 assert abs(measured-e)<1e-4 and e+1e-4>=lower.max()*1e6
 return dict(launch=path.stem,ordinary_bound=lower[0]*1e6,central_bound=lower[1]*1e6,original=abs(d).max(),best=e,ordinary_shift=x,central_shift=y)
rows=[bound(Path(f'../../round1321/flux/case{i}.bin'),i) for i in [0,3,5,6]]
rows.extend(bound(p,3) for p in sorted(Path('../../round1322/balance').glob('run*.bin')))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for a in rows:print(a['launch'],*[round(v,3) for v in list(a.values())[1:]])
