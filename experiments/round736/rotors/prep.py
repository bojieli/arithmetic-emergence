import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
sys.path.insert(0,'../../round734/local')
import rotor
V,left,_,_=rotor.graph(4)
assert V==list(G)
with open('label.bin','wb') as f:
 b[indices(G)].tofile(f)
 for i in range(4):
  order=[0,2] if i%2==0 else [0,1,2,3]
  head,w=rotor.run(left,np.tile(order,(125,1)),np.zeros(125,int))
  print(i,len(head),len(w),len(set(w)))
  a=np.r_[head if i<2 else [],np.tile(w,320)][:80000]
  a.astype(np.uint8).tofile(f)
  with open(f'lane{i}.txt','w') as out:
   for h in ['.016','.008','.004','.002']:
    for k,mass in enumerate([.3594356706798569,.4156269377774533],1):
     for amp in [0,1.6]:print(i,k,h,format(amp*mass,'.14g'),format(5.5/mass,'.14g'),'.5',file=out)
