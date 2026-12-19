import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline as CS
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
sys.path.insert(0,'../../round937/accelerations')
from calc import run,charge,c
names=dict(w='weak',m='mixed',p='pure')
root=Path('../../round928/matrix')
@lru_cache(None)
def rec(d,q):
 return np.loadtxt(root/f'uniform_{q}p{d}_.04_1080_2.txt').reshape(1081,2,3,10)
@lru_cache(None)
def point(d,q):
 t,y,x,v,_=run(d,names[q],'pure',dt=.25,ref=225)
 return [CS(t,a.T) for a in [x,v]],CS(t,y.sum(0))
def observed(a,width):
 z=a[:,:,3]*np.array([1,-1])/c
 ph=a[:,:,6]
 out=np.zeros((2,len(z),2))
 for j in range(400,len(z)):
  k=np.arange(width)+min(j-width//2,len(z)-width)
  u=2*(k-j)/width
  p=np.vander(u,3,increasing=True)
  for i in (0,1):
   arg=2*(ph[k,i]-ph[j,i])
   b=np.linalg.lstsq(np.hstack([p,p*np.sin(arg[:,None]),p*np.cos(arg[:,None])]),z[k,i],rcond=None)[0]
   out[:,j,i]=[b[0],2*b[1]/width]
 return [CS(np.arange(len(z)),x) for x in out]
def solve(d,q,j,width):
 data=rec(d,q)[:,:,j]
 pred,ref=point(d,q)
 obs=observed(data,width)
 D=d/c
 t=np.arange(3600,4289)/4
 Q=charge('pure',225)
 def slope(a):return 1e6*np.polyfit(t[::4],a[::4],1)[0]
 def rate(left,right):
  x,v=[f(t)[:,0] for f in left]
  a,w=right
  s=t-D+x
  for _ in range(7):s=t-D+x+a(s)[:,1]
  assert min(s)>400 and max(s)<1080
  u=w(s)[:,1]
  b=-Q(np.minimum(s,855))*np.sqrt((1+u)/(1-u))/(t-s)
  y=1-Q(t-D)/D-(1+b)*np.sqrt(1-v*v)
  return slope(cumulative_trapezoid(y,t,initial=0))
 base=rate(pred,pred)
 assert abs(base-slope(ref(t)))<.002,(base,slope(ref(t)))
 return np.array([base,rate(pred,obs),rate(obs,pred),rate(obs,obs)])
if __name__=='__main__':
 for d in [240,300]:
  for j,width in [(1,65),(1,41),(1,91),(0,65),(2,65)]:
   try:z=np.stack([solve(d,q,j,width) for q in 'wmp'])
   except FileNotFoundError:break
   r=z[1:]-z[0]
   print(d,j,width,'point, source change, receiver change, both change',np.round(np.c_[r[:,0],r[:,1:]-r[:,:1]],5),'pass',max(abs(r[:,3]-r[:,0]))<1)
