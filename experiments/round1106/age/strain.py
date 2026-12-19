import age,numpy as np
from pathlib import Path
import all_windows
from nesting import bound
original=age.phase
def load(name):
 age.base=Path('../../round1107/strain/compact') if name in ('amp2','iso2','ax2','iso3','ax3') else Path('../../round1103/moving/compact')
 return original(name)
age.phase=load
all_windows.phase=load
for ref,name in [('symr','amp2'),('symr','iso2'),('symr','ax2'),('tr','tmatch'),('tr','iso3'),('tr','ax3')]:
 try:p,_,_,_=load(ref);q,v,_,_=load(name)
 except FileNotFoundError:
  print('pending',name);continue
 age.score(ref,name);all_windows.search(ref,name)
 dt=np.sqrt(1-v**2)
 for gap in (1000,3000):
  A=bound(p,q,1,dt,gap);B=bound(q,p,dt,1,gap)
  print('witness',name,gap,'outer rest' if A>=B else 'outer moving',max(A,B))
