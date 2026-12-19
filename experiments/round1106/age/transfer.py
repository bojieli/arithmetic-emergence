from age import score,phase,base
from all_windows import search
from nesting import bound
import numpy as np
for ref,name in [('wider','widematch'),('timer','timematch'),('tr','tm'),('tr','tmatch')]:
 if not all((base/(s+'.npz')).exists() for s in (ref,name)):
  print('pending',name)
  continue
 score(ref,name)
 search(ref,name)
 p,_,_,_=phase(ref);q,v,_,_=phase(name)
 dt=np.sqrt(1-v**2)
 for gap in [1000,3000]:
  A=bound(p,q,1,dt,gap);B=bound(q,p,dt,1,gap)
  print('witness',name,gap,'outer rest' if A>=B else 'outer moving',max(A,B))
