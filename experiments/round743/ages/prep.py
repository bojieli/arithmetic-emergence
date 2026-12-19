import numpy as np,sys
sys.path[:0]=['../../round734/local','../../round718/mixing']
import rotor
from cell import G,b,indices,seq,steps
V,L,_,_=rotor.graph(4)
assert V==G
head,w=rotor.run(L,np.tile([0,2],(125,1)),np.zeros(125,int))
assert len(w)==250
for j,pattern in enumerate([w,np.roll(w,91),np.roll(w,173),np.array([G.index(p) for p in seq('XY'*5)[0]])]):
 for k in (1,2):
  with open(f'{j}_{k}.bin','wb') as f:
   np.array([len(pattern)],np.int32).tofile(f)
   f.write(open(f'../../round741/boost/0_{k}.bin','rb').read()[4:4504])
   b[indices([G[t] for t in pattern])].tofile(f)
