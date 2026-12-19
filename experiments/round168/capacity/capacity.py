from itertools import combinations,product
from functools import lru_cache
from collections import Counter
import json
def norm(k,m):return min(k%m,-k%m)
def labels(m,s):
 return [(a,b,norm(a-b,m)) for a,b in combinations(s,2)]
def valid(m,k):return 0<2*k<m
def verify(m,seq):
 t=[]
 for a,b in seq:
  t.extend([a,b]);assert len(t)==len(set(t))
  k=norm(a-b,m)
  assert valid(m,k) and sum(h==k for _,_,h in labels(m,t))==1
def exhaust(m):
 @lru_cache(None)
 def peel(s):
  if not s:return True
  pairs=labels(m,s)
  counts=Counter(h for a,b,h in pairs)
  return any(valid(m,h) and counts[h]==1 and peel(tuple(x for x in s if x!=a and x!=b))for a,b,h in pairs)
 out={}
 for j in range(1,m//2+1):
  out[j]=sum(peel(s)for s in combinations(range(m),2*j))
 assert max(j for j,v in out.items()if v)==(m+1)//4
 return out
counts={m:exhaust(m)for m in range(3,18)}
for m in range(3,201):
 verify(m,[((-j)%m,j+1)for j in range((m+1)//4)])
relaxed=[(a,b) for a,b in product(range(5),repeat=2) if norm(a-b,5)==2 and all(norm(t,5)!=2 for t in [b,a-1])]
assert relaxed==[(1,4),(2,0),(2,4)]
assert all(norm(a,5)==2 or norm(b-1,5)==2 for a,b in relaxed)
print('allowed five (relaxed)',relaxed)
for m,values in counts.items():print(m,*values.values())
json.dump([counts,relaxed],open('results.json','w'))

for m in range(3,201):
 for j in range(1,(m-1)//2+1):
  assert 2*j<m and all(norm(k,m)!=j for k in range(1,j))
