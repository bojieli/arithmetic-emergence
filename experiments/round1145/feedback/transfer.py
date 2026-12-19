import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
def phase(v):
 p=-np.unwrap(np.angle(v))
 assert min(np.diff(p))>0 and len(p)==80101
 return p-p[0]
def read(w,u,a=0,s=600):
 v=np.fromfile(f'data/e{w}_{u}_{a}_{s}').reshape(-1,5)
 return phase(v[:,1]+1j*v[:,2])
def contrast(w,func):
 p=func(w,1)[:80001]-func(w,0)[:80001]
 print(w,'phase at 1000,4000,8000',p[10000],p[40000],p[-1])
 return p
def full(w,u):
 return phase(np.fromfile(f'data/full{w}_{u}',complex))
def peak(d):
 best=(-1.,)
 for i in range(2001):
  q=1e6*(d[i+1000:]-d[i])/np.arange(1000,3001-i)
  k=abs(q).argmax()
  best=max(best,(float(abs(q[k])),float(q[k]),i+5000,int(i+6000+k)))
 return best[1:]
def out(u,s,orig):
 def get(a):
  if not orig:return read(70,u,a,s if a else 600)
  pre=('../../round1127/similarity/data/m' if u else '../../round1121/plateau/data/f')+'_1_0.05_'
  return phase(np.fromfile(pre+str(a)+'_'+str(s if a else 0)+'.bin',complex))
 inv=PchipInterpolator(get(0),np.arange(80101)/10,extrapolate=False)
 r=(inv(get(.001)[50000:80001:10])-inv(get(-.001)[50000:80001:10]))/2
 assert np.isfinite(r).all()
 return r
if __name__=='__main__':
 for w in [60,80]:
  x=contrast(w,read)
  if Path(f'data/full{w}_1').exists():
   y=contrast(w,full)
   print('fractional errors',abs(x[-1]/y[-1]-1),np.linalg.norm(x-y)/np.linalg.norm(y))
 for s in (200,600):
  d,e=[out(1,s,f)-out(0,s,f) for f in (False,True)]
  print(s,'model',peak(d),'actual',peak(e),'difference',peak(d-e))
