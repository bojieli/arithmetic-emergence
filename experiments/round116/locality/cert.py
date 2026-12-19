"""Outward fixed-point interval arithmetic. Only integers and isqrt enter certificates."""
from math import isqrt,prod
W=10**84
class I:
 def __init__(self,x,y=None):
  self.l=x*W if y is None else x
  self.r=x*W if y is None else y
  assert isinstance(self.l,int) and isinstance(self.r,int) and self.l<=self.r
 def __neg__(self):return I(-self.r,-self.l)
 def __add__(self,y):
  y=to(y)
  return I(self.l+y.l,self.r+y.r)
 __radd__=__add__
 def __sub__(self,y):return self+-to(y)
 def __rsub__(self,y):return to(y)+-self
 def __mul__(self,y):
  y=to(y)
  if self.l>=0 and y.l>=0:return I(self.l*y.l//W,-(-self.r*y.r//W))
  p=[self.l*y.l,self.r*y.l,self.l*y.r,self.r*y.r]
  return I(min(p)//W,-(-max(p)//W))
 __rmul__=__mul__
 def __truediv__(self,y):
  y=to(y)
  if y.r<0:return -self/-y
  assert y.l>0
  return I(self.l*W//(y.r if self.l>=0 else y.l),-(-self.r*W//(y.l if self.r>=0 else y.r)))
 def __rtruediv__(self,y):return to(y)/self
 def __pow__(self,n):return prod([self]*n,start=I(1))
 def sqrt(self):
  assert self.l>=0
  return I(isqrt(self.l*W),isqrt(self.r*W)+1)
 def __abs__(self):
  if self.r<0:return -self
  if self.l>=0:return self
  return I(0,max(-self.l,self.r))
 def mid(self):return (self.l+self.r)/(2*W)
def to(x):return x if isinstance(x,I) else I(x)
def logsmall(x):
 z=(1-x)/(1+x)
 assert z.l>0 and 2*z.r<=W
 u=z;w=z*z;s=I(0)
 for n in range(145):
  s+=u/(2*n+1)
  u*=w
 return -2*s-I(0,1) # 2*(1/2)^291/(291*(1−1/4)) < 1/W.
def acos(x):
 t=((1-x)/(1+x)).sqrt()
 for _ in range(5):t=t/(1+(1+t*t).sqrt())
 assert 20*t.r<W
 z=t;q=t*t;v=I(0)
 for n in range(35):
  v+=z/(2*n+1) if n%2==0 else -(z/(2*n+1))
  z*=q
 return v*64+I(-1,1) # 64*(1/20)^71/71 < 1/W
def bracket(f,a,b):
 assert f(a).r<0<f(b).l
 for _ in range(173):
  c=(a+b)/2
  y=f(c)
  if y.r<0:a=c
  elif y.l>0:b=c
  else:raise ArithmeticError('precision')
 return I(a.l,b.r)
def initialize():
 r=bracket(lambda x:2+x-1/x+logsmall(x)/125,I(41)/100,I(42)/100)
 small=-logsmall(r)/250
 eta=small+(1+small*small).sqrt()
 C=(eta-r)*25-I(1)/5
 K=C/12-1
 s0=1+(1+small*small).sqrt()
 h1=15-10*((I(5).sqrt()-1)/4)
 z=bracket(lambda x:x**5-10*x**3+h1*x-4,I(29)/10,I(3))
 lo=K*(4-z);hi=C-lo
 length=4+K*(3-I(5).sqrt())/2
 adj=(1-eta)/(1+eta)
 edge=25*(s0-(small**2+2+2*small).sqrt())
 return r,small,s0,adj,K,C,lo,hi-length,hi,edge
r,d,s0,adj,K,C,lo,sub,hi,edge=initialize()
def target(l):
 s=s0-l/25
 p=s*s-d*d
 z=1+(p*p-4*s*s)/2
 P=4*(s*(p-2)-adj*d*p)/25
 assert P.l>0 and z.l>-W and z.r<W
 return (acos(z)*(1-z*z).sqrt()/(l*P)).sqrt()
DEN=10**15
def values(start,nodes):
 return [target(start+(hi-start)*x/DEN) for x in nodes]
def bound(start,nodes):
 n=len(nodes)
 assert n>=2 and nodes==sorted(set(nodes)) and nodes[0]>=0 and nodes[-1]<=DEN
 vals=values(start,nodes)
 v=[prod(x-y for y in nodes if y!=x) for x in nodes]
 largest=min(map(abs,v))
 terms=[a*I(largest)/w for a,w in zip(vals,v)]
 err=abs(sum(terms))/sum(map(abs,terms))
 ratio=2*err/(1+err*err)
 return ratio,err
if __name__=='__main__':
 print([z.mid() for z in initialize()])
 print(target(lo).mid(),target(hi).mid())
