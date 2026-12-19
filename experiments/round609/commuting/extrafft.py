from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
for p in sorted(Path('.').glob('nat_*.npz')):
 if 'far' not in p.stem and 'purey' not in p.stem: continue
 a=np.load(p)
 print(p.stem)
 t=np.arange(0,20000,2);win=np.hanning(len(t));win/=win.sum()
 trace=[]
 for start in range(0,2*len(a['z'])-2,20000):
  x=a['z'][start//2:start//2+len(t)]*win
  def get(f):return abs(x@np.exp(-1j*t*f))
  def fit(f,r):
   y=np.arange(f-r,f+r,.0001)
   f=y[np.argmax([get(x) for x in y])]
   u=minimize_scalar(lambda x:-get(x),bounds=(f-.0001,f+.0001),method='bounded',options={'xatol':1e-12})
   return u.x,-u.fun
  c,m=fit(.3946,.001)
  row=[start+10000,c,m]
  for off in ([.45021,.445956] if 'purey' in p.stem else [.448658]):
   d,y=fit(c-off,.0012)
   row.extend([c-d,y/m])
  trace.append(row)
 data=np.array(trace)
 np.savetxt('other_'+p.stem+'.txt',data)
 for l,h in [(10000,150000),(50000,210000)]:
  x,c,v,*rest=data[(data[:,0]>=l)&(data[:,0]<h)].T
  for i in range(0,len(rest),2):
   b,a=rest[i:i+2]
   k,d=np.polyfit(x,np.log(a),1)
   print(l,h,i,'gamma %.8g freq %.8f carrier %.8f R² %.8f ratio %.7g→%.7g'%(k,b.mean(),c.mean(),1-np.var(np.log(a)-k*x)/np.var(np.log(a)),a[0],a[-1]))
