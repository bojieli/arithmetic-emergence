from launch import *
from scipy.special import eval_legendre
import os
a=np.load('emit.npy',mmap_mode='r')
h=2
r=np.arange(0,119,2)
u,wg=np.polynomial.legendre.leggauss(24)
for mirror in [True,False]:
    path='mirror' if mirror else 'single'
    L=220-np.arange(1101)*0. if mirror else 220-np.load('a_b_220_9_1_0.05.npz')['x']
    out=np.zeros((1101,len(r),5,5))
    sq=np.zeros_like(out)
    for n in range(1101):
        R=np.sqrt(r[:,None]**2+L[n]**2-2*L[n]*r[:,None]*u)
        c=(L[n]-r[:,None]*u)/R
        idx=(R-60)/h
        k=idx.astype(int)
        frac=(idx-k)[:,:,None,None,None]
        Y=(1-frac)*a[n,k]+frac*a[n,k+1]
        val=np.einsum('rum,rumxz->ruxz',np.polynomial.legendre.legvander(c,8),Y)
        val-=val.mean(axis=(2,3),keepdims=True)
        if mirror:val+=val[:,::-1].copy()
        out[n]=np.einsum('u,ruxz->rxz',wg*.5,val)
        sq[n]=np.einsum('u,ruxz->rxz',wg*.5,val**2)
    np.savez_compressed(f'{path}_incident.npz',Y=out,sq=sq)
    print(path,'rms',np.sqrt(np.mean(out[900:]**2,axis=(0,2,3)))[::10])
