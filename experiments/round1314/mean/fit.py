import numpy as np
from math import comb
def relation(c,f,lam):
 rho=c.mean(axis=1,keepdims=True)
 y=c-rho
 mean=f.mean(axis=1,keepdims=True)
 return ((rho*mean-y*(f-mean))/(rho+lam*y)).mean(axis=1)
def moments(trace,h):
 m=8
 X=trace[:,1,:]
 c=X[m:-m]
 a=np.zeros_like(c)
 for k in range(1,m+1):
  w=(-1)**(k+1)*2*comb(2*m,m+k)/(k*k*comb(2*m,m)*.5**2)
  a+=w*(X[m+k:len(X)-m+k]-c+ (X[m-k:len(X)-m-k]-c))
 lap=((10+h)*(trace[m:-m,2]-c)+(10-h)*(trace[m:-m,0]-c))/(10*h*h)
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def avg(x):return np.convolve(x,w,'valid')
 return np.array([[avg(relation(c,v,lam)) for v in (a,lap)] for lam in np.arange(5)/4])
def fit(trace,h):
 a,z=moments(trace[:1201],h).transpose(1,0,2)
 b=np.sum(a*z,axis=1)/np.sum(z*z,axis=1)
 a,z=moments(trace[1201:2401],h).transpose(1,0,2)
 rms=np.sqrt(np.mean((a-b[:,None]*z)**2,axis=1))
 order=np.argsort(np.where(b>0,rms,np.inf))
 j=order[0]
 return dict(choice=float(j/4) if b[j]>0 else None,B=float(b[j]),ratio=float(rms[order[1]]/rms[j]),rms=float(rms[j]))
