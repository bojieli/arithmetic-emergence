from scan import *
from itertools import product
import numpy as np,sys
B=np.random.default_rng(718).permutation(np.repeat([81,169,324,484,841],25))
n=int(sys.argv[1])
f=direct if n==0 else cyclic(n)
w,cc,_=walk(f)
a=int(sys.argv[2])
s={bit(m-1):t for m,j,t in cc[1:]}
def edge(u,v,init=False):
 c=list(s[u]) if not init else [0]*125
 p=0;out=[]
 while True:
  out.append(p);d=c[p];assert -1<=d<4
  b=(u if d<0 else v)^((d%4).bit_count()%2)
  c[p]+=1;p=f(p,b)
  if p==0 and c[0]==4:break
  assert len(out)<600
 assert tuple(i-4 for i in c)==s[v]
 return out
assert edge(0,1,True)==w[:cc[1][1]]
E={(i,j):edge(i,j) for i,j in product(range(2),repeat=2)}
paths=[]
for k in range(3):
 t=[a]+[1-a]*k+[a]
 path=sum((E[i,j] for i,j in zip(t,t[1:])),[])
 assert all(np.bincount(path,minlength=125)==4*(k+1))
 paths.append(path)
suf=0
while suf<500 and len({p[-1-suf] for p in paths})==1:suf+=1
print(suf)
for g in range(125):
 for path in paths:
  print(*[B[(p+g)%125 if n else ((p//5+g//5)%25)*5+(p+g)%5] for p in path])
