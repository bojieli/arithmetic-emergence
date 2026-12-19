import sys,os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round928/matrix')
from score import age,c
def fine(q,s,j):
 def phase(k,i):
  return np.loadtxt(f'half_{k}240_.04_1080_2.txt').reshape(1081,2,3,10)[:,i,j,6]
 a=phase(''.join(sorted(q+s)),int(q+s=='pm'))
 b=phase(q,0)
 y=CubicSpline(b,np.arange(1081),extrapolate=False)(a[:1073])
 assert np.isfinite(y).all()
 return y
def windows(a):
 g=CubicSpline(np.arange(1073),a[:1073]*1e6)
 return np.array([np.polyfit(t,g(t),1)[0] for t in [480/c+np.arange(40,161),np.arange(900,1073)]])
def prediction(q,s):
 a=np.load(f'../../round955/cadence/{q+s}pilot1.0_0.02.npz')['R'][:,0,1]
 root=Path('../../round928/matrix')
 f=root/f'forecast_{q+s}' if q+s!='mm' else Path('../../round920/swap/forecast_mixed')
 x=np.load(f'{f}_240_1.0_0.125.npz')['x'][:,0]
 return windows(a[1]-a[0]+x[1]-x[0])
cwd=Path.cwd()
for j in [1,0,2]:
 for s in 'mp':
  os.chdir('../../round928/matrix')
  coarse=np.array([age(q+s,240,j) for q in 'mp'])
  os.chdir(cwd)
  p=np.array([prediction(q,s) for q in 'mp'])
  sub=lambda a:a[1]-a[0]
  r=sub(p)-windows(sub(coarse))
  print(j,s,'coarse PM residual',r)
  try:b=np.array([fine(q,s,j) for q in 'mp'])
  except FileNotFoundError:continue
  shift=np.array([windows(x) for x in b-coarse])
  print('individual changes, final age changes',shift,1e6*(b-coarse)[:,-1])
  print('differential',sub(shift),'remaining',r-sub(shift),'pass',max(abs(sub(shift)))<.5)
