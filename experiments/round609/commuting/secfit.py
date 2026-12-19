from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
for p in sorted(Path('.').glob('sec_*.npz')):
 a=np.load(p)
 print(p.stem,'E100',a['E'][0],a['E'][-1],a['E'].min(),'1pct',2*np.flatnonzero(a['E']<.99*a['E'][0])[:1])
 t=np.arange(0,10000,2);win=np.hanning(len(t));win/=win.sum()
 trace=[]
 for start in range(0,2*len(a['z'])-10000,10000):
  x=a['z'][start//2:start//2+len(t)]*win
  def get(f):return abs(x@np.exp(-1j*t*f))
  def fit(f,r):
   y=np.arange(f-r,f+r,.0001)
   f=y[np.argmax([get(x) for x in y])]
   u=minimize_scalar(lambda x:-get(x),bounds=(f-.0001,f+.0001),method='bounded',options={'xatol':1e-12})
   return u.x,-u.fun
  c,m=fit(.7908,.0005);d,y=fit(.58174,.0005)
  trace.append([start+5000,c/2,m,d,y/.2332,c-d])
 data=np.array(trace)
 np.savetxt('fit_'+p.stem+'.txt',data)
 for l,h in [(100000,1100000),(10000,250000),(500000,1000000)]:
  x,c,v,b,a,f=data[(data[:,0]>=l)&(data[:,0]<h)].T
  k,d=np.polyfit(x,np.log(a),1)
  print(l,h,'gamma %.8g freq %.8f carrier %.8f R² %.8f ratio %.7g→%.7g intercept %.7g'%(k,b.mean(),c.mean(),1-np.var(np.log(a)-k*x)/np.var(np.log(a)),a[0],a[-1],np.exp(d)))
