import numpy as np
from itertools import permutations
def spectra(f,t):
 n=f.shape[-1];j=np.arange(n)
 U=np.roll(np.eye(n),1,axis=1)
 a=2-2*np.cos(2*np.pi*(f[...,None,:]+j[:,None])/n)
 return np.linalg.eigvalsh(a[...,None]*np.eye(n)+t*(2*np.eye(n)-U-U.T))
for n in [4,5,6,7,8,9]:
 fs=np.array([(0,)+z for z in permutations(range(1,n))])
 inc=(np.roll(fs,-1,axis=1)-fs)%n
 weights=1/(2-2*np.cos(2*np.pi*inc/n))
 common=np.ptp(weights+np.roll(weights,1,axis=1),axis=1)<1e-9
 aff=np.ptp(inc,axis=1)==0
 good=fs[common]
 delta=max(np.max(np.ptp(spectra(good,t),axis=-2)) for t in [.01,.1,1,3])
 print(n,len(fs),sum(aff),sum(common),delta)
 assert not n%2 or np.all(common==aff)
 if np.any(common&~aff):print('counterexample',fs[common&~aff][0])
f=np.array([2,1,3,4,0]);n=len(f)
w=1/(2-2*np.cos(2*np.pi*np.diff(np.r_[f,f[0]])/n))
pred=(w+np.roll(w,1))[np.argsort(f)[(-np.arange(n))%n]]
for t in [.1,.05,.025,.0125,.00625]:
 observed=(2*t-spectra(f,t)[:,0])/t**2
 print('second order',t,np.max(abs(observed-pred)))
print('even spacings')
for n in [6,8,10,12,14,16]:
 f=np.array([i if i%2==0 else (i+2)%n for i in range(n)])
 print(n,f,np.max(np.ptp(spectra(f,1.),axis=-2)))
