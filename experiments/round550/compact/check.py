import numpy as np
w=np.exp(2j*np.pi*np.arange(5)/5)
src=np.load('../../round488/array/native_0.407_4.npz')
rr=src['r'];m=np.sin(.5*np.pi*np.clip((rr-100)/60,0,1))[:,None]**2
for k in ['X','P']:
 f=src[k]-(1 if k=='X' else 0)
 c=f@w
 g=f+.4*((1j-1)*c[...,None]*w.conj()).real*m[:,:,None]
 print(k,'harmonic errors k0,k1,k2',np.max(abs((g-f).sum(-1))),np.max(abs(g@w-(1+(1j-1)*m)*c)),np.max(abs((g-f)@(w*w))))
 for j in [0,1,2,-2,-1]:
    a=np.roll(g[:,:,[0,4,3,2,1]],j,axis=-1)
    print(j,'effective k1 max error',np.max(abs(a@w-(1+(-1j-1)*m)*c.conj()*w[j])))
