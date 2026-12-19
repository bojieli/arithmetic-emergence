from pathlib import Path
from itertools import combinations,permutations
import cmath,math
for m in [5,6,7]:
 def unique(x):
  ds=[min((a-b)%m,(b-a)%m)for a,b in combinations(x,2)]
  return ds.count(ds[-1])==1
 allx=[p for p in permutations(range(m),4)if unique(p)]
 print('alphabet',m,'ordered',len(allx),'complex',sum(2*(x[2]-x[3])%m!=0 for x in allx),'with 0 1',[x for x in allx if x[:2]==(0,1)])
for m in range(4,7):
 assert not any(unique(p) and 2*(p[2]-p[3])%m for p in permutations(range(m),4))
m=7
assert unique((0,1,2,6))
x=[1.]*m
for _ in range(2400):
 y=[(4+2*math.cos(4*math.pi*i/m))*x[i]+x[(i-1)%m]+x[(i+1)%m]for i in range(m)]
 x=[v/y[0]for v in y]
l=8-y[0]
print('eigenvalue',l,'profile',x)
assert abs(l-1.2751294694326845)<1e-9
