import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
base=Path('../../round1103/moving/compact')
def phase(name):
 d=np.load(base/(name+'.npz'))
 x=d['nominal']
 a=x[:,0]+1j*x[:,1]
 T,h,dt,v,b=d['params']
 assert b==1 and T==8000 and len(a)==8001
 p=np.r_[0,np.cumsum(np.angle(a[:-1]*a[1:].conj())%(2*np.pi))]
 assert np.max(np.diff(p))<np.pi
 largest=np.max(p[12:]-p[:-12])
 assert largest<2*np.pi
 # independent nonuniform-event replay retaining both endpoints
 r=np.random.default_rng(1106)
 ids=[0]
 for stop in (2000,5000,8000):
  while ids[-1]<stop:ids.append(min(stop,ids[-1]+r.integers(1,13)))
 q=a[ids]
 sparse=np.r_[0,np.cumsum(np.angle(q[:-1]*q[1:].conj())%(2*np.pi))]
 assert np.max(abs(p[ids]-sparse))<2e-9
 return p,v,min(abs(a[2000:]))/abs(a[0]),largest
def score(ref,name):
 p,zero,amin,margin=phase(ref)
 q,v,bmin,marg=phase(name)
 assert zero==0 and q.max()<p.max() and p.min()==0
 t=np.arange(len(q));tau=t*np.sqrt(1-v*v)
 r=PchipInterpolator(p,t,extrapolate=False)(q)
 assert np.isfinite(r).all()
 rate=(p[8000]-p[2000])/6000
 mass=np.sqrt((1-np.cos(2*np.pi/5))/4)
 print(name,'min-amplitude %.5f gap12 %.5f usable'%(min(amin,bmin),max(margin,marg)),min(amin,bmin)>.05)
 for cal,y in [('inverse',r),('late',q/rate),('mass',q/mass)]:
  ppm=lambda n:(np.diff(np.stack([y[2000:-n],y[2000+n:]]),axis=0)[0]/tau[n]-1)*1e6
  block=ppm(3000)
  e=y[2000:]-tau[2000:]
  print(cal,'whole halves worst1000 worst3000 RMSage',*['%.3f'%x for x in [ppm(6000)[0],block[0],block[-1],max(abs(ppm(1000))),max(abs(block)),np.mean(e*e)**.5]])
if __name__=='__main__':
 for ref,name in [('rest','moving'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('rest','match'),('freer','freem')]:
  if all((base/(s+'.npz')).exists() for s in (ref,name)):score(ref,name)
  else:print('pending',name)
