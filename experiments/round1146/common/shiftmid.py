"""Search explicitly for a feasible offset in the remaining gaps of R1161."""
import common,sys
from midtime import read
from verify import table_score
import numpy as np
from functools import lru_cache
@lru_cache(None)
def data(name):
 tag=name.split(':')[-1]
 return read('midtime',tag)
def dataset(name):
 p,t=data(name)
 return p+(offset if name.endswith('wide') else 0),t
common.raw=dataset
names=['midtime:'+tag for tag in ['rest','axial','wide']]
for j,offset in enumerate([.527,.71,.786,.864,.938,1.01]):
 key='tables/midtime-offset'+str(j)
 if common.solve(names,499.9,key):
  d=np.load(key+'.npz')
  for n in names:
   p,t=common.get(n)
   print(offset,n,table_score(np.interp(p,d['x'],d['y']),t))
  break
