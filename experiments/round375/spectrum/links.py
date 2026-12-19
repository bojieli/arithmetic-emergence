from itertools import product
import numpy as np
n=5;f=np.array(list(product(range(n),repeat=n)))
x=np.arange(n);u=np.roll(np.eye(n),1,axis=1)
a=2-2*np.cos(2*np.pi*(f[:,None,:]+x[None,:,None])/n)
perm=np.all(np.sort(f)==x,axis=1)
for r in [0,.25,.5,.9,.99,.999,1,1.001,1.01,1.1,2]:
 h=a[...,None]*np.eye(n)+(2*np.eye(n)-u-u.T+r*(2*np.eye(n)-u@u-u.T@u.T))/(1+r)
 e=np.linalg.eigvalsh(h/8)
 y=np.sqrt(np.maximum(e[:,:,0],0));d=np.ptp(y,axis=1)/np.max(y,axis=1)
 full=np.max(np.ptp(e,axis=1),axis=1)
 print(r,np.sum(d<1e-10),np.sum(full<1e-10),np.max(d[perm]),np.min(d[~perm]))
 if r==1:assert np.all((full<1e-10)==perm)
