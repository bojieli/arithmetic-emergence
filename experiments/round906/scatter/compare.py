import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
c=.712768189823743
z=np.load('../../round902/roundtrip/pilot1.0_0.125.npz')
p=Path('../../round902/roundtrip')
for d,folder in [(200,'791/uniform'),(240,'811/distance'),(300,'836/forecast')]:
 i=list(z['D']).index(d);r=z['R'][:,i]
 f=(r[1]-r[0])*1e6
 forecast=np.load(f'forecast_{d}_1.0_0.125.npz')['x']
 pred=(forecast[0,0]-forecast[1,0])*1e6
 def age(q,k,n):
  x=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
  root=Path('../../round'+folder) if n==720 else p
  y=np.loadtxt(root/f'uniform_{k}{d}_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0,1,6]
  old=np.loadtxt(Path('../../round'+folder)/f'uniform_{q}{d}_.04_720_2.txt').reshape(721,2,3,10)[:,0,1,6]
  assert max(abs(old-x[:721]))<1e-5
  return CubicSpline(x,np.arange(1081),extrapolate=False)(y)
 for n in [720,1080]:
  try:y=(age('m','mw',n)-age('l','ww',n))*1e6
  except FileNotFoundError:print(d,'pending');continue
  N=min(n+1,1073)
  signal=CubicSpline(np.arange(N),np.array([f[0,:N]-y[:N],f[1,:N]-y[:N],pred[:N]]).T)
  print(d,n,'scalar full predicted')
  windows=[np.arange(660,721)] if n==720 else [np.arange(-160,-39)+2*d/c,np.arange(40,161)+2*d/c]
  for u in windows:print(u[0],np.polyfit(u,signal(u),1)[0])
