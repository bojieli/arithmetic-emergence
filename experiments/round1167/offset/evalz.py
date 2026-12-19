import numpy as np,sys
from scipy.interpolate import PchipInterpolator
sys.path.insert(0,'../../round1108/path')
from scan import scan
q=[np.load('../../round1166/shared/1147-'+tag+'.npz')['q'] for tag in ('rest','wide')]
s=np.sqrt(.75);m=np.sqrt((2-2*np.cos(4*np.pi/5))/8)
t=np.arange(8001);T=s*t
def sample(q,x):
 j=int(np.floor(2*x));f=2*x-j
 return q[:,33+j:41+j]@np.array([np.prod([(f-h)/(k-h) for h in range(-3,5) if h!=k]) for k in range(-3,5)])
def phase(x):
 p=-np.unwrap(np.angle(x));return p-p[0]
def age(z,aligned=True):
 a,b=sample(q[0],z),sample(q[1],z*s)
 p,r=phase(a),phase(b)
 amp=min(min(abs(c[2000:]))/abs(c[0]) for c in [a,b])
 if amp<.05 or min(np.diff(p))<=0 or max(np.diff(p))>=np.pi or min(np.diff(r))<=0 or max(np.diff(r))>=np.pi:return None
 return PchipInterpolator(p,t,extrapolate=False)(r-z*m*.5*aligned)
def best(z,aligned=True,detail=False):
 y=age(z,aligned)
 if y is None or not np.isfinite(y[2000:]).all():return np.inf
 if detail:return scan(y,T,1000)
 d=(y[2000:]-T[2000:])*1e6;L=1155
 def value(x):
  a=d-T[2000:]*x;b=d+T[2000:]*x
  return max(np.max(a[L:]-np.minimum.accumulate(a[:-L])),np.max(np.maximum.accumulate(b[:-L])-b[L:]))
 lo=0;hi=2000.
 while value(hi)>0:hi*=2
 for _ in range(36):
  mid=(lo+hi)*.5
  if value(mid)>0:lo=mid
  else:hi=mid
 return hi
if __name__=='__main__':
 from scipy.optimize import minimize_scalar
 for aligned in [True,False]:
  print('aligned',aligned)
  for z in np.arange(2.5,3.9,.1):print(z,best(z,aligned))
  a=minimize_scalar(lambda z:best(z,aligned),bounds=(2,4),method='bounded',options={'xatol':1e-9})
  print(a.x,a.fun,best(a.x,aligned,True))
