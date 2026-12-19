import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
z=np.load('../../round902/roundtrip/pilot1.0_0.125.npz')
for d,folder in [(200,'791/uniform'),(240,'811/distance'),(300,'836/forecast')]:
 def phase(q):
  return np.loadtxt(Path('../../round'+folder)/f'uniform_{q}{d}_.04_720_2.txt').reshape(721,2,3,10)[:,0,1,6]
 def age(q,k):
  b=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
  print(d,q,'prefix',abs(b[:721]-phase(q)).max())
  return CubicSpline(b,np.arange(1081),extrapolate=False)(phase(k))
 y=(age('m','mw')-age('l','ww'))*1e6
 r=z['R'][:,list(z['D']).index(d),:,:721]
 a=(r[1,1]-r[0,1])*1e6-y
 def pred(f):
  x=np.load(f)['x']
  return (x[0,0,:721]-x[1,0,:721])*1e6
 b=pred(f'forecast_mixed_{d}_1.0_0.125.npz')
 m=pred(f'../../round906/scatter/forecast_{d}_1.0_0.125.npz')
 print('D lo hi full dipole monopole corrected')
 for lo in (480,600,660):
  for hi in (712,720):
   v=np.arange(lo,hi+1)
   print(d,lo,hi,np.polyfit(v,np.array([a,b,m,a-b-m]).T[v],1)[0])
