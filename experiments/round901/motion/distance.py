import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
c=.712768189823743
t=np.arange(721)
z=np.load('../../round843/response/pilot1.0_0.125.npz')
for d,folder in [(200,'791/uniform'),(240,'811/distance'),(300,'836/forecast')]:
 def phase(q):
  return np.loadtxt(Path('../../round'+folder)/f'uniform_{q}{d}_.04_720_2.txt').reshape(721,2,3,10)[:,0,1,6]
 def age(q,k):return CubicSpline(phase(q),t,extrapolate=False)(phase(k))
 y=(age('m','mw')-age('l','ww'))*1e6
 i=list(z['D']).index(d);r=z['R'][:,i]
 a=(r[1]-r[0])*1e6-y
 def slopes(lo,hi):
  v=np.arange(lo,hi+1)
  return np.polyfit(v,CubicSpline(t,a.T)(v),1)[0]
 print(d,'2D/c',2*d/c)
 for lo in range(360,661,60):print(lo,slopes(lo,lo+60))
 for off in [100,200,280]:
  u=d/c+off
  print('after arrival',off,slopes(u-80,u))
