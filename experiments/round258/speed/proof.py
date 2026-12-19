from fractions import Fraction as F
from math import comb
def mul(*xs):
 out=[1]
 for x in xs:
  c=[0]*(len(x)+len(out)-1)
  for i,t in enumerate(x):
   for j,v in enumerate(out):c[i+j]+=t*v
  out=c
 return out
def sub(a,b):
 return [(a[i] if i<len(a) else 0)-(b[i]if i<len(b)else 0) for i in range(max(len(a),len(b)))]
def shift(p,C):
 return [sum(v*comb(j,i)*C**(j-i)*(-1)**i for j,v in enumerate(p) if j>=i)for i in range(len(p))]
class Interval:
 def __init__(self,a,b=None):
  self.a=F(a);self.b=F(b) if b is not None else self.a
  assert self.a<=self.b
 def __neg__(self):return Interval(-self.b,-self.a)
 def __add__(self,y):
  y=box(y)
  return Interval(self.a+y.a,self.b+y.b)
 __radd__=__add__
 def __sub__(self,y):return self+-box(y)
 def __rsub__(self,y):return box(y)+-self
 def __mul__(self,y):
  y=box(y)
  vals=self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b
  return Interval(min(vals),max(vals))
 __rmul__=__mul__
 def __truediv__(self,y):
  y=box(y);assert y.a>0
  return self*Interval(1/y.b,1/y.a)
 def __rtruediv__(self,y):return box(y)/self
 def show(self,name):
  lo=self.a*10**13;hi=self.b*10**13
  print(name,lo//1,-(-hi//1))
def box(x):return x if isinstance(x,Interval) else Interval(x)
def log(x):
 z=(x-1)/(x+1)
 s=sum(2*z**j/j for j in range(1,65,2))
 return Interval(s,s+2*z**65/(65*(1-z*z)))
def check():
 C=12*(1+F('.20890894205034952'));R=C/25
 r=1+(6*log(F(2))+log(F('84.79318771573914')/64)-4)/125
 assert r.a>F('1.00352172164824106') and r.b<F('1.00352172164824108')
 m=2+r+1/r
 # Replace by this short outward enclosure before subsequent operations.
 assert m.a>F('4.00001235899841') and m.b<F('4.00001235899842')
 m=Interval(F('4.00001235899841'),F('4.00001235899842'))
 Q=mul([m-2,-1],[2*m,-(m+2),1])
 Pt=[(i+1)*v for i,v in enumerate(Q)]
 Z=sub([4],[0]+Q)
 B=1/R-(3*Q[1]/Q[0]+Q[0]/4)
 D=sub(mul([Q[0]],Q,Z,[1,-B]),mul([4],Pt,Pt,[1,-1/R]))
 # D[0] and D[1] vanish by algebra, no inference from interval zero inclusion.
 assert all(t.a<=0<=t.b for t in D[:2])
 print('quantity lower upper in units 1e-13')
 (B/25).show('beta')
 for name,p in [('Q',Q),('Z',Z),('D_over_u2',D[2:])]:
  for i,v in enumerate(shift(p,R)):
   v=box(v);v.show(name+'_'+str(i));assert v.a>0
if __name__=='__main__':check()
