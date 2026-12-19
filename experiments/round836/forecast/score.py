from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
def gap(d,ap=36):
 p=Path('.') if d==300 else Path('../../round791/uniform' if d==200 else '../../round811/distance')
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
t,p=np.loadtxt('frozen.txt').T
assert np.allclose(p,predict(t,36),atol=1e-9,rtol=0)
for ap in [36,28,42]:
 try:f=gap(300,ap)
 except FileNotFoundError:continue
 a=f(t)-f(t[0])
 m=predict(t,ap)
 ref=np.mean([d/300*(gap(d,ap)(t)-gap(d,ap)(t[0])) for d in [200,240]],axis=0)
 rms=lambda z:np.sqrt(np.mean(z*z))
 ok=rms(m-a)<min(350,rms(ref-a)/2)
 print(ap,'rms unshifted shifted',rms(ref-a),rms(m-a))
 for l,r in [(0,100),(100,200),(200,280)]:
  s=slice(l,r+1)
  z=slope(t[s],a[s]);w=slope(t[s],m[s])
  if l!=100:ok=ok and z*w>0 and abs(z-w)<6
  print(l,r,'observed expected',z,w)
 print('pass',ok)
