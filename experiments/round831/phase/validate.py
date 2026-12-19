from init import *
ids,d,_=data('phase1')
assert np.ptp(d)==0
_,U=profile('weak')
for phase in range(5):
 perm=np.roll(np.arange(125).reshape(25,5),phase,axis=1).ravel()
 assert np.array_equal(perm[ids],ids[perm])
 b=np.roll(U,phase,axis=2)
 assert np.array_equal(b.reshape(2,125,-1),U.reshape(2,125,-1)[:,perm])
 assert abs(U.mean((1,2))-b.mean((1,2))).max()<1e-14
 print(phase,np.linalg.norm(b-U))
