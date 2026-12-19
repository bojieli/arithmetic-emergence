from cross import *
from score import mctrl
import os
ref=ct.CDLL('../../round725/isotropic/solver.dylib').solve
ref.argtypes=solver.argtypes;ref.restype=ct.c_int
print('n type loop axis checks: Kxx, swappedKxx, swappedKyy discrepancy vs R725 all components')
for n in [12,24,32]:
 for cond,d in enumerate(gen(n,5520)):
    a=b[d]
    v=np.zeros(11);u=np.zeros(11)
    ref(n,a,v,1e-9)
    ref(n,np.ascontiguousarray(a[[2,1,0]]),u,1e-9)
    diff=[solve(a)-v[0],solve(a.transpose(0,3,2,1))-u[8],solve(a[[1,0,2]].transpose(0,3,1,2))-u[4]]
    print(n,cond,*diff)
    assert np.max(np.abs(diff))<1e-8
for n in [24,32,48,64,80,96]:
 z=np.fromfile('../../round733/bands/7330_64.map',np.uint8).reshape(3,64,64,64)
 if n==64:
    print('adjacency fraction in archived map along solver x/y/z for map components 0/1/2')
    for x in z:
       print(*[np.mean(np.any(left[np.take(x,range(63),axis=i)]==np.take(x,range(1,64),axis=i)[...,None],axis=-1)) for i in range(3)])
 print('expected lag1 and lag2 for cut,loop',n,mctrl(n,0,0)[5:7],mctrl(n,1,0)[5:7])
