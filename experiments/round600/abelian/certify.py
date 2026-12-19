from math import isqrt
from bands import spectrum,graph
D=10**58
class Interval:
 def __init__(self,a,b=None):
  if b is None:self.l=self.h=int(a)*D
  else:self.l,self.h=a,b
 def __add__(self,v):
  v=iv(v)
  return Interval(self.l+v.l,self.h+v.h)
 __radd__=__add__
 def __neg__(self):return Interval(-self.h,-self.l)
 def __sub__(self,v):return self+-iv(v)
 def __rsub__(self,v):return iv(v)+-self
 def __mul__(self,v):
  v=iv(v)
  p=[a*b for a in (self.l,self.h) for b in (v.l,v.h)]
  return Interval(min(p)//D,-(-max(p)//D))
 __rmul__=__mul__
 def __truediv__(self,v):
  v=iv(v)
  assert v.l*v.h>0
  return self*Interval(D**2//v.h,-(-D**2//v.l))
 def __repr__(self):return str(self.l)+'..'+str(self.h)
def iv(v):return v if isinstance(v,Interval) else Interval(v)
def root(v):
 v=iv(v)
 return Interval(isqrt(v.l*D),isqrt(v.h*D)+1)
p,q,r=spectrum(root)
levels=sorted(list(map(iv,p))+q[1:]+r[1:],key=lambda z:z.l)
assert all(a.h<b.l for a,b in zip(levels,levels[1:]))
_,g=graph(1);g=g.T.tolist()
def projector(i):
 x=[iv(125)]+[iv(0)]*124
 for j,e in enumerate(levels):
  if j!=i:
   x=[((6*x[k]-sum(x[h] for h in row))/8-e*x[k])/(levels[i]-e) for k,row in enumerate(g)]
 return x
a,b=projector(1),projector(2)
T=sum(x*x*y for x,y in zip(a,b))/125
print('scale, interval for T112',D,T)
assert 51540158870*D//10**9<T.l<T.h<51540158871*D//10**9
j=levels.index(q[2]);c=projector(j)
t=sum(x*x*y for x,y in zip(c,b))/125
print('conjugate index, interval',j,t)
assert t.h<T.l or T.h<t.l
