"""Simulator. Last axis is cell. No continuum gradients here."""
import numpy as np

def instrument(kind,full=True,perm=None):
    w=5 if full else 1
    shape=(5,w,w,5)
    x,y,s,z=np.indices(shape)
    twist=0 if kind=='plain' else x
    idx=lambda *a: np.ravel_multi_index(a,shape,mode='wrap').ravel()
    adj=[idx(x+j,y,s,z) for j in [-1,1]] + [idx(x,y+j,s,z+j*twist) for j in [-1,1]] + [idx(x,y,s+j,z) for j in [-1,1]]
    def force(X):
        acc=np.zeros_like(X)
        for nb in adj:
            d=X-X[...,nb]
            acc-=X*d*(X+X[...,nb])/16
            if kind=='edge': acc-=d**3/8
        return acc
    def T(X):
        a=X.reshape(*X.shape[:-1],-1,5)
        return np.fft.irfft(np.fft.rfft(a)*[1,-1,1],n=5).reshape(X.shape)
    def measure(X):
        if perm is not None: X=X[...,perm]
        a=force(X)
        if kind=='rev': a=(a+T(force(T(X))))*.5
        return a if perm is None else a[...,np.argsort(perm)]
    return measure
