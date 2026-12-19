from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
for p in sorted(Path('.').glob('late*.npz')):
 _,family,_,q,h,dt,R,T=p.stem.split('_')
 z=np.load(p)['z']
 assert len(z)==int(T)+1
 def read(name):
  pred=next(x.split() for x in open(name+'.txt') if x.startswith('result '+family+' ') and float(x.split()[2])==float(dt) and float(x.split()[3])==float(h))
  return float(pred[4]),complex(pred[5])
 w,s=read('ground')
 _,alt=read('uniformdisc')
 print(p.stem,'predicted',s,alt,w)
 t=np.arange(10000);win=np.hanning(10000);win/=win.sum()
 trace=[]
 for start in range(0,int(T),10000):
  a=z[start:start+len(t)]*win
  def get(f):return abs(a@np.exp(-1j*t*f))
  def fit(f,r):
   y=np.arange(f-r,f+r,.00025)
   f=y[np.argmax([get(x) for x in y])]
   u=minimize_scalar(lambda x:-get(x),bounds=(f-.0002,f+.0002),method='bounded',options={'xatol':1e-12})
   return u.x,-u.fun
  c,v=fit(w,.001)
  d,u=fit(-w,.004)
  g,b=fit(w-alt.imag,.001)
  trace.append([start+5000,u/v,c-d,c,v,b/v,c-g])
 data=np.array(trace)
 np.savetxt('fit_'+p.stem+'.txt',data)
 for l,h in [(50000,300000),(100000,350000)]:
  x,a,b,c,v,f,g=data[(data[:,0]>l)&(data[:,0]<h)].T
  k,d=np.polyfit(x,np.log(a),1)
  print(l,h,'gamma %.8g freq %.8f carrier %.8f R² %.8f ratio %.7g→%.7g second gamma %.7g freq %.8f'%(k,b.mean(),c.mean(),1-np.var(np.log(a)-k*x)/np.var(np.log(a)),a[0],a[-1],np.polyfit(x,np.log(f),1)[0],g.mean()))
