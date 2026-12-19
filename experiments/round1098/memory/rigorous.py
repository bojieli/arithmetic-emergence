# Reconstruct the exact strict Abelian convolution via enclosing radical expressions.
from math import isqrt
from fractions import Fraction as F
from itertools import product
import numpy as np
from pathlib import Path
class Ball:
 def __init__(self,l,h=None):
  self.l=F(l);self.h=F(h if h is not None else l)
 def __neg__(self):return Ball(-self.h,-self.l)
 def __add__(self,y):y=asball(y);return Ball(self.l+y.l,self.h+y.h)
 __radd__=__add__
 def __sub__(self,y):return self+-asball(y)
 def __rsub__(self,y):return asball(y)+-self
 def __mul__(self,y):
  y=asball(y);p=[a*b for a in (self.l,self.h) for b in (y.l,y.h)]
  return Ball(min(p),max(p))
 __rmul__=__mul__
 def __truediv__(self,y):return self*F(1,y)
def asball(x):return x if isinstance(x,Ball) else Ball(x)
def root(x):
 x=asball(x)
 N=10**30
 return Ball(F(isqrt(int(x.l*N*N)),N),F(isqrt(int(x.h*N*N))+1,N))
d=root(5)
freq=[0,(5-d)/16,(5+d)/16,(5+d)/16,(5-d)/16]
cos=[1,(d-1)/4,(-1-d)/4,(-1-d)/4,(d-1)/4]
def bands(a):
 z=[(5+a)/16]+[(15-a+i*root(70+2*a))/32 for i in (-1,1)]+[(5+i*root((5+a)/2))/8 for i in (-1,1)]
 z.sort(key=lambda v:v.l)
 assert all(x.h<y.l for x,y in zip(z,z[1:]))
 return z
V=list(product(range(5),repeat=3))
def val(a,b,c):
 return freq[a]+freq[b] if c==0 else bands(d if c in (1,4) else -d)[a*pow(c,-1,5)%5]
p=list(map(int,Path('strict.log').read_text().split('[')[1].split(']')[0].split()))
assert sorted(p)==list(range(125))
eig={V[p[i]]:val(*v) for i,v in enumerate(V)}
K={v:sum(eig[w]*cos[sum(x*y for x,y in zip(v,w))%5] for w in V)/125 for v in V}
check=np.fromfile('strict0.bin','d',125**2).reshape(125,125)
err=max(abs(float(bound)-check[i,j]) for i,u in enumerate(V) for j,v in enumerate(V) for bound in (K[tuple((x-y)%5 for x,y in zip(u,v))].l,K[tuple((x-y)%5 for x,y in zip(u,v))].h))
assert err<1e-12
print('floating crosscheck',err)
for v in [(1,0,0),(1,0,1),(1,1,0)]:
 z=K[v]
 sep=min(max(z.l-y.h,y.l-z.h) for u,y in K.items() if u not in (v,tuple(-x%5 for x in v)))
 assert sep>F(4,10**5)
 print(v,'weight',float(z.l),'enclosure width',float(z.h-z.l),'min gap',float(sep))
