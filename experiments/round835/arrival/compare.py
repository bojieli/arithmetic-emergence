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
for ap in [36,28,42]:
 curves=[gap(d,ap) for d in [200,240]]
 for d,f in zip([200,240],curves):
  print('R D',ap,d,'at contact',f(d/c),'delta microtime',np.round(f(d/c+np.arange(0,381,40))-f(d/c),3))
  for l,r in [(0,100),(100,200),(200,280),(140,380),(0,380)]:
   t=np.arange(l,r+1)
   s=slope(t,f(t+d/c))
   print('tau',l,r,'ppm, scaled',s,s*d/200)
  t=np.arange(480,721)
  print('lab',slope(t,f(t)))
 for a,b in [(0,280),(0,380),(140,380)]:
  t=np.arange(a,b+1)+240/c
  y=curves[1](t)
  for scale in [1,240/200]:
   shifts=np.arange(0,101)
   X=curves[0](t[None,:]-shifts[:,None])
   v=X-scale*y
   err=np.std(v,axis=1)
   print('comparison',a,b,scale,'best lag rms lab retarded',shifts[err.argmin()],err.min(),err[0],err[56])
