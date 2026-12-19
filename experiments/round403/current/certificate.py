from fractions import Fraction as F
from math import isqrt
class I:
 def __init__(self,a,b=None): self.l,self.r=F(a),F(a if b is None else b)
 def __add__(self,y):
  if not isinstance(y,I):y=I(y)
  return I(self.l+y.l,self.r+y.r)
 __radd__=__add__
 def __neg__(self):return I(-self.r,-self.l)
 def __sub__(self,y):return self+(-y)
 def __rsub__(self,y):return -self+y
 def __mul__(self,y):
  if not isinstance(y,I):y=I(y)
  t=[a*b for a in [self.l,self.r] for b in [y.l,y.r]]
  return I(min(t),max(t))
 __rmul__=__mul__
 def sign(self):
  assert self.l>0 or self.r<0
  return 1 if self.l>0 else -1
 def __repr__(self):return str((float(self.l),float(self.r)))
N=10**24;s=isqrt(5*N*N);rt=I(F(s,N),F(s+1,N))
def cell(z,r):
 a=(5-r*rt)*F(1,2);b=5-a
 u=1-4*z;v=(2+a-8*z)*u-1
 return [I(1),u,v],(1+b-8*z)*v-u
def brackets(r,centers):
 for n in centers:
  x=F(n-1,10**6);y=F(n+1,10**6)
  assert cell(I(x),r)[1].sign()!=cell(I(y),r)[1].sign()
  print(r,I(x,y))
  yield I(x,y)
a=list(brackets(1,[129194,452254,668552]))
b=list(brackets(-1,[172746,285661,791594]))
assert b[-1].l>4*a[0].r
u=cell(a[0],1)[0];v=cell(b[-1],-1)[0]
d=sum(c*x*x*y for c,x,y in zip([1,2,2],u,v))
print('raw overlap',d,d.sign())
