import sys
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round943/center')
from demod import demod,c
t=np.arange(480,681)
def slope(x):return np.polyfit(t,x,1)[0]
def measure(q,j):
 def read(tag):
  a=np.loadtxt(f'{tag}_{q}200_.02_720_2.txt').reshape(721,2,3,10)[:,0,j]
  x=demod(a[:,3]/c,a[:,6])[0]
  return x[t],a[:,6]
 x,p=read('rest')
 cal=CubicSpline(p,np.arange(721),extrapolate=False)
 def shift(tag):
  u,v=read(tag)
  y=cal(v[t])-t
  assert np.isfinite(y).all()
  s=slope(u-x)
  return np.array([s,1e6*slope(y),-1e6*s*s/(1+np.sqrt(1-s*s))])
 a,b=shift('plus'),shift('minus')
 e=(a+b)/2;o=(a-b)/2
 print(q,j,'rest speed',slope(x),'± relative speed, shift, prediction',a,b,'odd',o,'even',e,'passes',abs(o[0]/.008-1)<.02,abs(e[1]-e[2])<2,abs(o[1])<2)
 return o[0]
for j in [1,0,2]:
 speeds=[]
 for q in 'lmp':
  try:speeds.append(measure(q,j))
  except FileNotFoundError as ex:print(ex.filename,'pending')
 if len(speeds)==3:print('relative spread',np.ptp(speeds)/.008,np.ptp(speeds)<.00008)
