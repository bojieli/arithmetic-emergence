import numpy as np
from scipy.optimize import least_squares
for name in ['mixed','pure']:
 y=np.load(name+'_solo_1000_1_0.05_750.npz')
 t=np.arange(1001)
 for key in ['amp','phase']:
  x=y[key]
  for t0 in [200,400,600]:
   a=t[t0:]-1000
   def err(theta):
    rate,w=theta
    f=np.exp(a*(rate+1j*w))
    z=np.linalg.lstsq(X:=np.stack([np.ones_like(a),a,np.sin(.0203*a),np.cos(.0203*a),f.real,f.imag],axis=1),x[t0:],rcond=None)[0]
    return X@z-x[t0:]
   o=least_squares(err,[.006,.797],gtol=1e-12,xtol=1e-12)
   print(name,key,t0,o.x,1-np.var(o.fun)/np.var(err([.006,.9])))
