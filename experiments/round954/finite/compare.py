from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
import os,sys
sys.path.insert(0,'../../round928/matrix')
from score import age,c
def values(pair,d):
 root=Path('../../round928/matrix')
 f=root/f'{pair}pilot1.0_0.125.npz' if pair!='mm' else Path('../../round920/swap/wave1pilot1.0_0.125.npz')
 z=np.load(f)
 a=z['R'][:,list(z['D']).index(d),:,:1073]
 scalar,full=(a[1]-a[0])*1e6
 def model(mode):
  x=np.load(f'scalar{pair}_{mode}_{d}_1.0_0.125.npz')['x'][:,0,:1073]
  return 1e6*(x[1]-x[0])
 direct=model(-1)
 returned=model(1)
 cwd=Path.cwd()
 try:
  os.chdir(root)
  observed=(age(pair,d,1)-age('w'+pair[1],d,1))*1e6
 finally:os.chdir(cwd)
 return np.array([full-observed,full-scalar,scalar-direct,direct-returned,returned+full-scalar-observed])
for d in [240,300]:
 for pair in ['mm','pm','mp','pp']:
  try:z=values(pair,d)
  except FileNotFoundError:continue
  for window,t in [('post',2*d/c+np.arange(40,161)),('late',np.arange(900,1073))]:
   print(d,pair,window,'excess charged directCorrection finiteReturn remaining',np.round(np.polyfit(t,CubicSpline(np.arange(1073),z.T)(t),1)[0],5))
