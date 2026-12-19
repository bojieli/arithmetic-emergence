import numpy as np
from scipy.interpolate import PchipInterpolator
from pathlib import Path
def series(pre,c,s):
 def read(a):
  f=f'{pre}_{c}_{a}_{s if a else 0}'
  z=np.fromfile(f+'.bin',np.complex128)
  E=np.loadtxt(f+'.energy')
  p=-np.unwrap(np.angle(z))
  assert np.min(np.diff(p))>0 and len(p)==80101
  return p-p[0],np.min(E[50:81,2])/E[0,1]
 p,l=read(0)
 inv=PchipInterpolator(p,np.arange(len(p))/10,extrapolate=False)
 y=[inv(read(a)[0][50000:80001:10]) for a in [.001,-.001]]
 assert np.isfinite(y).all()
 return (y[0]-y[1])/2,l,p
def peak(d):
 best=(-1.,)
 for i in range(2001):
  z=1e6*(d[i+1000:]-d[i])/np.arange(1000,3001-i)
  k=abs(z).argmax()
  best=max(best,(float(abs(z[k])),float(z[k]),i+5000,int(i+k+6000)))
 return best[1:]
for c in ['1_0.1','1_0.05','0.5_0.05']:
 for s in [200,600]:
  a,l1,p=series('../../round1121/plateau/data/f',c,s)
  b,l2,q=series('data/m',c,s)
  d=b-a
  print(c,s,'mean ppm',(d[-1]-d[0])*1e6/3000,'peak',peak(d),'minE',l1,l2,'quiet end phase gap',q[80000]-p[80000])
