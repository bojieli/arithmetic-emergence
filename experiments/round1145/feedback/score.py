import numpy as np
from pathlib import Path
def p(q):
 v=-np.unwrap(np.angle(q))
 assert np.min(np.diff(v))>0 and len(v)==80001
 return v
def raw(u,d):
 return np.fromfile(f'../../round1144/frequency/data/u{u}d{d}.bin',complex)[:80001]
def read(u,d,h,t,k):
 a=np.fromfile(f'data/{u}_{d}_{h}_{t}_{k}').reshape(-1,3)
 return a[:,1]+1j*a[:,2]
def rms(z):return np.mean(z*z)**.5
def score(d,h,t,k):
 a=read(0,d,h,t,k);b=raw(0,d)
 for u in ([.125,.625,1] if (h,t,k)==(1,.05,0) else [1]):
  c=read(u,d,h,t,k);e=raw(u,d)
  x=p(e)-p(b);y=p(c)-p(a)
  print(d,h,t,k,u,'end',x[-1],y[-1],'ratio',y[-1]/x[-1],'rms rel',rms(y-x)/rms(x),'amp rel',rms(abs(e)-abs(c))/rms(abs(e)),'individual phase',p(c)[-1]-p(e)[-1])
if __name__=='__main__':
 for d in [1,2,4,8]:score(d,1,.05,0)
 for args in [(1,.05,1),(1,.05,2),(1,.025,0),(.5,.05,0)]:score(1,*args)
