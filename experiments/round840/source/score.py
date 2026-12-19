import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from pathlib import Path
ref=Path('../../round791/uniform')
def read(tag,job):
 p=ref if tag=='uniform' else Path('.')
 a=np.loadtxt(p/f'{tag}_{job}200_.04_720_2.txt').reshape(721,2,3,10)
 assert np.all(a[:,0,1,2]==36)
 return a[:,0,1]
t=np.arange(721)
def slope(y,i,j):
 u=t[i:j+1];u=u-u.mean()
 return (u@y[i:j+1])/(u@u)
for l,r in [(480,720),(540,720),(280,380),(380,480)]:
 for tag in ['uniform','full','three','half']:
  try:
   signal=read('uniform' if tag=='full' else tag,'w')[:,7]
   inc=1e6*slope(cumulative_trapezoid(signal,t,initial=0),l,r)
   val=[]
   for q,iso in [('ww','l'),('mw','m')]:
    a=read(tag,q)
    if tag=='full':assert np.max(abs(a-read('uniform',q)))<1e-8
    ip=read('uniform',iso)[:,6]
    age=CubicSpline(ip,t,extrapolate=False)(a[:,6])
    assert np.isfinite(age).all()
    val.append(1e6*slope(age-t,l,r))
  except FileNotFoundError:continue
  print(l,r,tag,'inc W M difference normalized',inc,*val,val[1]-val[0],(val[1]-val[0])/-inc)
