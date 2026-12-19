import numpy as np
from scipy.optimize import minimize_scalar
from pathlib import Path
t=np.arange(65)*.625
out={}
for p in sorted(Path('.').glob('*.dat')):
 seed,n,k,d=map(int,p.stem.split('_'))
 h=20/n;dt=h/5
 m=[.3594356706798569,.4156269377774533][k-1]
 z=np.fromfile(p).reshape(65,-1)
 a=z@z[0]/(z[0]@z[0])
 def loss(w):return np.mean((a-np.cos(w*t))**2)
 g=np.linspace(.2,.9,701)
 w0=g[np.argmin(list(map(loss,g)))]
 w=minimize_scalar(loss,bounds=(w0-.001,w0+.001),method='bounded',options={'xatol':1e-12}).x
 c=np.sqrt(((2*np.sin(w*dt/2)/dt)**2-m*m)/(1+d))/(2*np.sin(np.pi/n)/h)
 print(seed,n,k,d,w,c,np.sqrt(loss(w)))
 out[n,seed,d,k]=c
for n in (64,128,192):
 x=np.array([v for key,v in sorted(out.items()) if key[0]==n])
 if len(x)==12:
  e=x-.88941
  print('N',n,'range',x.min(),x.max(),'max error',max(abs(e)),'max gap',abs(np.diff(x.reshape(-1,2),axis=1)).max(),'rms',np.mean(e**2)**.5)
