import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
with open('label.bin','wb') as f:
 b[indices(G)].tofile(f)
 for i in range(4):
  a,_=seq(np.random.default_rng(7310+i).choice(list(steps),80000))
  np.array([I[g] for g in a],dtype=np.uint8).tofile(f)
  with open(f'lane{i}.txt','w') as out:
   for h in ['.016','.008','.004','.002']:
    for k,mass in enumerate([.3594356706798569,.4156269377774533],1):
     for amp in [0,1.6]:print(i,k,h,format(amp*mass,'.14g'),format(5.5/mass,'.14g'),'.5',file=out)
