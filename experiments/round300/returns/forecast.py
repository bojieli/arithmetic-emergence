from itertools import permutations
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from collections import Counter
import json
def canon(f):
 return min(''.join(str((a*f[(s*x)%5]+b)%5) for x in range(5)) for a in range(1,5) for b in range(5) for s in (1,-1))
def affine(f):return len({(f[(x+1)%5]-f[x])%5 for x in range(5)})==1
def moments(f,n):
 v=[0]*125;v[0]=1
 def I(x,y,z):return 25*(x%5)+5*(y%5)+z%5
 edges=[]
 for x in range(5):
  for y in range(5):
   for z in range(5):
    edges.append((I(x-1,y,z),I(x+1,y,z),I(x,y-1,z-f[x]),I(x,y+1,z+f[x])))
 yield 1
 for _ in range(n):
  v=[4*x-v[a]-v[b]-v[c]-v[d] for x,(a,b,c,d) in zip(v,edges)]
  yield v[0]
C=F('1.0000092692679048')*F('.20890894205034952')
N=180
def score(ms,t):
 x=C*t*t
 rem=(8*x)**(N+1)/factorial(2*N+2)
 assert rem<F(1,10**60)
 # Evaluate the rational backward Horner recurrence with one common denominator.
 a,b=x.numerator,x.denominator
 u,v=ms[-1],1
 for i in range(N,0,-1):
  v*=2*i*(2*i-1)*b
  u=ms[i-1]*v-u*a
 return F(u,v)
classes=Counter(canon(f) for f in permutations(range(5)))
classes['00000']=5
assert len({canon(f) for f in permutations(range(5)) if affine(f)})==1
ref=canon(range(5));print(classes,ref)
times=range(4,65,4);rows={t:{} for t in times}
for tag in classes:
 ms=list(moments(tuple(map(int,tag)),N))
 for t in times:rows[t][tag]=score(ms,t)
gaps={t:min(abs(r[ref]-x) for k,x in r.items() if k!=ref) for t,r in rows.items()}
t=max(gaps,key=gaps.get)
assert min(gaps[t]-g for i,g in gaps.items() if i!=t)>F(1,10**40)
def floats(row):return {k:float(v) for k,v in row.items()}
print(t,float(gaps[t]),floats(rows[t]))
Path('forecast.json').write_text(json.dumps(dict(classes=classes,affine=ref,returns={t:floats(r) for t,r in rows.items()},gaps=floats(gaps),time=t),indent=1))
