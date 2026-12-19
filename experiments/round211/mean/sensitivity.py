from predict import *
from functools import lru_cache
from itertools import combinations
@lru_cache(None)
def table(phase):
 return [(predict(a,b,0,0),predict(a,b,1+phase*2/pi,0)) for a in range(5) for b in range(5)]
def evaluate(phase,gain):
 out=[]
 for start in [1,0]:
  success=0
  for i,v in enumerate(table(phase)):
   ds=[max(abs(gain**2*v[j]-u[j]) for j in range(start,2)) for u in table(0)]
   success+=ds[i]+1e-20<min(ds[:i]+ds[i+1:])
  out.append(success)
 return out
for s in (0,.001,.01,.03,.1):
 for e in [-s,s] if s else [0]:print(e,evaluate(e,1),evaluate(0,1+e))
from pathlib import Path
v=[float(l.split()[4]) for l in Path('equal.txt').read_text().splitlines() if l.split()[0]!='0' and l.split()[1]=='1' and l.split()[3]=='1']
print('equal',len({tuple(j for j,y in enumerate(v)if abs(x-y)<1e-13)for x in v}))
from math import atan2
def angles(delta):return [atan2(y,x) for x,y in table(delta)]
aa=angles(0)
print('angle gap',min(abs(x-y)for x,y in combinations(aa,2)))
for e in (0,-.001,.001,-.01,.01,-.03,.03,-.1,.1):
 print('angles',e,sum(i==min(range(25),key=lambda j:abs(t-aa[j])) for i,t in enumerate(angles(e))))
