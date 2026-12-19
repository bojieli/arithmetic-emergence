import nonlinear as nl
from observe import *
nl.truth=np.load('positive.npy')
ref,h,hw=nl.bundle('waves',32)
wave=response([8,9],nl.truth)[...,0]
nl.bundle=lambda name,r:(ref,wave,hw)
def data3(name,T,rate,actualrate):
    L=range(4) if name=='one' else range(4,8)
    F=response(L,np.zeros(31),True)
    act=response(L,nl.truth)[...,0]
    return L,F[...,0].ravel(),act.ravel(),F[...,1:].reshape(-1,31)
nl.data=data3
for name in ['one','two']:nl.evaluate(name,16,1e-7,'low')
src[:8]*=2
for name in ['one','two']:nl.evaluate(name,16,1e-5,'strong')
