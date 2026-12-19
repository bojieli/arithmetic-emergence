import numpy as np
for l in open('prep.log'):
 w,j,E,b=map(float,l.split())
 src=np.fromfile(f'i{w}_1.0.bin');X,P=src[2:].reshape(2,1002,25)
 r=np.arange(1000,1802)
 x=np.r_[X[:1000],(-E/(4*np.pi*r))[:,None]*np.ones((1,25))]
 p=np.r_[P[:1000],np.zeros((len(r),25))]
 np.r_[w,E,x.ravel(),p.ravel()].tofile(f'o{w}.bin')
