import nonlinear as nl
from observe import *
nl.truth=np.load('positive.npy')
ref,h,hw=nl.bundle('waves',32)
wave=response([8,9],nl.truth)[...,0]
act=response(range(8),nl.truth)[...,0]
# Replace simulator outputs only. Keep prior and inference code fixed.
fdata=nl.data
def data2(name,T,rate,actualrate):
    L,A,b,J=fdata(name,T,rate,actualrate)
    return L,A,act[L,:2*T].ravel(),J
nl.data=data2
nl.bundle=lambda name,r:(ref,wave,hw)
for name in ['one','two']:nl.evaluate(name,16,1e-5,'positive')
