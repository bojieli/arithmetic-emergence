"""All-graph static corrector using a periodic cell cut and PCG."""
import numpy as np
import sys
from scipy.fft import rfft,irfft
from pathlib import Path
def solve(table,h,T,origin=67500,verbose=False):
    half=int(np.ceil((1.45*T+178)/h))+4
    seq=table['v'][origin-half:origin+half+1]
    B=table['T'][seq].T.copy()
    ids=table['ids']
    n=B.shape[1]
    assert len(seq)==2*half+1
    def op(u):
        grad=(np.roll(u,-1,axis=1)-u)*B
        z=np.roll(grad,1,axis=1)-grad
        for p in ids[:,1:].T:z+=h*h/8*(u-u[p])
        return z
    # precondition b by geometric mean and internal M by .35*orthogonal projection
    k=4*np.sin(np.pi*np.arange(n//2+1)/n)**2*.65
    fac=1/(k+h*h*.35)
    fac0=np.r_[0.,1/k[1:]]
    def pre(r):
        w=rfft(r)
        a=w.mean(axis=0)
        w*=fac
        w+=a*(fac0-fac)
        return irfft(w,n=n)
    x=np.zeros_like(B)
    r=B-np.roll(B,1,axis=1)
    p=pre(r)
    d=np.vdot(p,r)
    for step in range(121):
        if step%5==0 and verbose: print(step,np.linalg.norm(r)/np.sqrt(r.size),flush=True,file=sys.stderr)
        z=op(p)
        alpha=d/np.vdot(z,p)
        x+=alpha*p
        r-=alpha*z
        if np.linalg.norm(r)<1.e-11*np.sqrt(r.size):break
        z=pre(r);e=np.vdot(r,z)
        p*=e/d;p+=z;d=e
    x-=x.mean()
    residual=np.linalg.norm(op(x)-(B-np.roll(B,1,axis=1)))/np.sqrt(x.size)
    assert residual<2.e-10
    if verbose:
        fl=np.mean(B*(np.roll(x,-1,axis=1)-x+1),axis=0)
        print('residual, range hχ, flux min max c',residual,x.min()*h,x.max()*h,fl.min(),fl.max(),np.sqrt(fl.mean()),file=sys.stderr)
    return x.T
if __name__=='__main__':
    x=solve(np.load('../../round998/arithreturn/walk.npz'),.04,960,verbose=True)
    np.save('chi.npy',x)
