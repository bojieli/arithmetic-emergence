from pathlib import Path
from scipy.interpolate import CubicSpline
import numpy as np
c=.712768189823743
t=np.arange(1081)
z=np.load('pilot1.0_0.125.npz')
def read(folder,k,q,d,n):
 return np.loadtxt(Path(folder)/f'{k}_{q}{d}_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0,1]
def residual(d):
 folder='../../round'+{200:'791/uniform',240:'811/distance',300:'836/forecast'}[d]
 def age(q,k):
  a=read('.','uniform',k,d,1080)
  b=read('../../round860/memory','isolated',q,200,1080)
  for v,r in [(a,k),(b,q)]:
   diff=abs((v[:721]-read(folder,'uniform',r,d,720))[:,[3,6]]).max()
   print('prefix',d,r,diff,diff<1e-5)
   assert diff<1e-5
  return CubicSpline(b[:,6],t,extrapolate=False)(a[:1073,6])
 y=(age('m','mw')-age('l','ww'))*1e6
 r=z['R'][:,list(z['D']).index(d),:,:1073]
 f=(r[1]-r[0])*1e6
 assert np.isfinite(y).all()
 return CubicSpline(t[:1073],(f-y).T,extrapolate=False)
def check(d,R):
 def slope(i):
  u=np.arange(i,i+121)
  return np.polyfit(u,R(u+2*d/c),1)[0]
 a,b=slope(-160),slope(40)
 print(d,'scalar and full before',a,'after',b,'pass', (b>2)&(b>abs(a)))
def align(R):
 # Anchor all three hypotheses at D200's round trip and shift by n*(D-200)/c.
 for n in range(3):
  v=np.arange(-100,161)
  y=np.stack([r(v+(400+n*(d-200))/c)[:,1] for d,r in sorted(R.items())])
  a=np.corrcoef(y)[np.triu_indices(3,1)]
  print(n,'pairwise correlations, mean',a,a.mean())
if __name__=='__main__':
 R={}
 for d in z['D']:
  try:R[d]=residual(d);check(d,R[d])
  except FileNotFoundError:print(d,'pending')
 if len(R)==3:align(R)
