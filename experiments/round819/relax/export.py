import numpy as np,sys
sys.path.insert(0,'../../round718/mixing')
import cell as c
idx=c.indices(c.steps.values())
paths=np.empty((3,2,125),dtype=np.int32)
seen=np.zeros((3,2),bool)
for row in open('paths.txt').readlines()[1:]:
 t=row.split()
 l,i,k,p,m,s=map(int,t[:6])
 if (l,k,p,m)==(125,6,0,1) and i<3 and s in (0,100):
    paths[i,s//100]=np.frombuffer(bytes.fromhex(t[-1]),'u1')
    seen[i,s//100]=True
    assert not np.any(paths[i,s//100]>=125)
    print(i,s,t[-2])
assert seen.all() and (idx[:,paths]==np.roll(paths,-1,axis=-1)).any(0).all()
np.savez('r821.npz',paths=paths)
