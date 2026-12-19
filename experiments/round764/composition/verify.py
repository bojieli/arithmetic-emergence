import numpy as np,sys,importlib.util
from init import *
from score import Q
for tag,q in [('weak',Q[0]),('mixed',Q[1])]:
    mass,U=profile(tag)
    print(tag,'tail Q',mass)
    assert abs(mass-q)<1e-14
    U-=U.mean((1,2),keepdims=True)
    err=abs(U.mean((1,2))).max(axis=1)
    print('zero mean position velocity errors',err)
    assert err.max()<1e-13
spec=importlib.util.spec_from_file_location('old','../../round759/zero/init.py')
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
for D in [200,240]:
    def axis(law,job,oldcode=False):
        nr,nz,ids,d,G=(old.prepare if oldcode else prepare)(law,job,.04,2,2)
        z=(np.arange(nz)-nz//2)*.04
        out=np.empty((2,125,nz))
        for m in range(25):
            out[:,5*m:5*m+5]=next(G)[:,:,0]
            for i in range(12,nr,12):next(G)
        return z,out
    z,pair=axis('tour','mw'+str(D))
    _,w=axis('tour','w'+str(D))
    _,m=axis('tour','m'+str(D))
    _,ww=axis('tour','pair'+str(D),True)
    print('D',D,'nr nz at T440',prepare('tour','mw'+str(D),.04,2,440)[:2],'pair superposition max',abs(pair-w-m).max(),'R759 W agreement',abs(ww[:,:,z>=0]-w[:,:,z>=0]).max())
    assert np.array_equal(w+m,pair) and np.array_equal(ww[:,:,z>=0],w[:,:,z>=0])
    assert not np.any(pair[:,:,abs(z)<D/2-96])
    print('max initial axial mean',abs(pair.mean(axis=1)).max())
