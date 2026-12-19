import numpy as np
from scipy.optimize import minimize_scalar
a=np.loadtxt('octupole.dat')
assert a.shape==(3001,9)
t=a[:,0]; x=a[:,5]**2/a[600,5]**2
def score(t,x):
 t=t-40000
 def fit(f):
    A=np.c_[np.ones(len(t)),t/1e5,np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)]
    c=np.linalg.lstsq(A,x,rcond=None)[0]
    r=x-A@c
    return np.mean(r**2),c
 f=np.arange(1,601)/1e6
 err=np.array([fit(u)[0] for u in f])
 best=f[err.argmin()]
 opt=minimize_scalar(lambda z: fit(z)[0],bounds=(best-.999e-6,best+.999e-6),method='bounded',options={'xatol':1e-14})
 return opt.x,fit(opt.x)
for p,q in [(40000,100000),(100000,150000),(40000,150000)]:
 j=(t>=p)&(t<q)
 f,(e,c)=score(t[j],x[j])
 print(p,q,'period',1/f,'fraction',1-e/np.var(x[j]),'coeff',c)
 if p==40000 and q==100000:
    h=(t>=100000)&(t<150000)
    s=t[h]-40000
    pred=np.c_[np.ones(len(s)),s/1e5,np.cos(2*np.pi*f*s),np.sin(2*np.pi*f*s)]@c
    print('held tail RMS vs training mean',np.mean((x[h]-pred)**2)**.5,np.mean((x[h]-x[j].mean())**2)**.5)
