from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
def gap(d,ap=36):
 p=Path('../../round791/uniform' if d==200 else '../../round811/distance')
 def load(tag):
  a=np.loadtxt(p/f'uniform_{tag}{d}_.04_720_2.txt')
  r=a[(a[:,2]==ap)&(a[:,1]==0)]
  assert len(r)==721
  return r[:,6]
 t=np.arange(721)
 def age(q):
  iso=load('l' if q=='w' else 'm')
  return CubicSpline(iso,t,extrapolate=False)(load(q+'w'))
 a=(age('m')-age('w'))*1e6
 assert np.isfinite(a).all()
 return CubicSpline(t,a,extrapolate=False)
def slope(t,y):
 u=t-t.mean()
 return u@y/(u@u)
def predict(t,ap):
 u=t-300/c
 return np.mean([d/300*(gap(d,ap)(u+d/c)-gap(d,ap)(d/c)) for d in [200,240]],axis=0)
t=300/c+np.arange(281)
v=predict(t,36)
for a,b in [(0,100),(100,200),(200,280),(0,280)]:
 s=slice(a,b+1)
 print(a,b,slope(t[s],v[s]))
print('minimum',np.argmin(v),v.min(),'final',v[-1])
np.savetxt('frozen.txt',np.c_[t,v])
