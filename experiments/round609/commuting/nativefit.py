from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
for p in sorted(Path('.').glob('nat_*.npz')):
 a=np.load(p)
 if "sympure" in p.stem: continue
 if "far" not in p.stem and "purey" not in p.stem:
  print(p.stem,"discarded R240 absorber","loss1pct",np.flatnonzero(a["amp"]<.99*a["amp"][0])[0]*2,"amp at 50k/100k",a["amp"][25000],a["amp"][50000]);continue
 print(p.stem,'amp',a['amp'][::25000])
 t=np.arange(0,20000,2);win=np.hanning(len(t));win/=win.sum()
 trace=[]
 for start in range(0,2*len(a['z'])-2,20000):
  def fit(f,r,v):
   x=a[v][start//2:start//2+len(t)]*win
   def get(f):return abs(x@np.exp(-1j*t*f))
   y=np.arange(f-r,f+r,.000075)
   f=y[np.argmax([get(x) for x in y])]
   u=minimize_scalar(lambda x:-get(x),bounds=(f-.00006,f+.00006),method='bounded',options={'xatol':1e-12})
   return u.x,-u.fun
  c,m=fit(.39459,.0006,'z')
  row=[start+10000,c,m]
  for off in ([.78554] if 'pure' in p.stem else [.787585,.788656]):
   for j in ['v','z']:
    d,y=fit(c-off,.00036,j)
    row.extend([c-d,y/m])
  trace.append(row)
 data=np.array(trace)
 np.savetxt('fit_'+p.stem+'.txt',data)
 for l,h in [(50000,300000),(10000,150000),(100000,400000)]:
  x,c,v,*rest=data[(data[:,0]>=l)&(data[:,0]<h)].T
  for i in range(0,len(rest),2):
   b,a=rest[i:i+2]
   k,d=np.polyfit(x,np.log(a),1)
   print(l,h,i,'gamma %.8g freq %.8f carrier %.8f R² %.8f ratio %.7g→%.7g'%(k,b.mean(),c.mean(),1-np.var(np.log(a)-k*x)/np.var(np.log(a)),a[0],a[-1]))
