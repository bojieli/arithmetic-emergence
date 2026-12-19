import numpy as np
prev=np.inf
for n in (64,128,192):
 a=np.stack([np.fromfile(f'{i}_{n}.dat').reshape(33,64,125) for i in [0,1,2,7300,7301]])
 assert np.isfinite(a).all() and np.array_equal(a[:,0],np.broadcast_to(a[0,0],a[:,0].shape))
 r=np.sqrt(((a[3:,None]-a[None,:3])**2).mean((2,3,4))/np.mean(a[0,0]**2))
 print(n,'R725 vs 1D vs arithmetic',r,'decreasing',r[:,0]<prev,'pass',max(r[:,0])<.04 and np.all(r[:,0]<prev) and np.all(r[:,1:]>.1) and np.all(r[:,0,None]<r[:,1:]))
 prev=r[:,0]
