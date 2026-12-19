import numpy as np
from pathlib import Path
import sys
for r in [1,2]:
 a,b=map(Path,(sys.argv[r],sys.argv[r+2]))
 baseline=np.loadtxt(b/f't{r}_12_250_0_0.dat')[0,11]
 change=np.loadtxt(a/f'r{r}_c10_a12_rest.dat')[0,11]
 print('GPU r, λ=0, λ=1, difference, fraction',r,baseline,change,baseline-change,(baseline-change)/baseline)
def M(r):
 T=np.roll(np.eye(5),1,axis=1)
 return (np.diag(4-2*np.cos(2*np.pi*r*np.arange(5)/5))-T-T.T)/8
rng=np.random.default_rng(382)
def h(q,r):return np.fft.fft(q,axis=1)[:,r]/5
def E(q):
 val=0
 for r in [1,2]:
    u=h(q,r)
    val+=np.vdot(u*u,M(2*r)@(u*u)).real/4
 return val
def grad(q):
 z=np.arange(5)
 val=np.zeros_like(q)
 for r in [1,2]:
    u=h(q,r)
    lin=u.conj()*(M(2*r)@(u*u))
    val+=np.real(lin[:,None]*np.exp(2j*np.pi*r*z/5))
 return val
err=0
for _ in range(100):
 q=rng.normal(size=(5,5))
 g=rng.normal(size=(5,5))
 step=1e-5
 err=max(err,abs((E(q+step*g)-E(q-step*g))/(2*step)-np.sum(grad(q)*g)/5))
assert err<1e-8
print('max contact gradient error',err)
