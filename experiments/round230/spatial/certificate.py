# Python integer ball arithmetic, fixed unit 10^-90.
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
R=10**90
class B:
 __slots__=('x','r')
 def __init__(self,x,r):self.x=x;self.r=r
 @classmethod
 def from_q(cls,q):
  q=F(q)*R
  return cls(q.numerator//q.denominator,int(q.denominator!=1))
 def __neg__(self):return B(-self.x,self.r)
 def __add__(self,o):
  if type(o)==int:return B(self.x+o*R,self.r)
  return B(self.x+o.x,self.r+o.r)
 __radd__=__add__
 def __sub__(self,o):return self+(-o)
 def __rsub__(self,o):return o+(-self)
 def __mul__(self,o):
  if type(o)==int:return B(self.x*o,self.r*abs(o))
  return B(self.x*o.x//R,1+(abs(self.x)*o.r+abs(o.x)*self.r+self.r*o.r)//R)
 __rmul__=__mul__
 def __pow__(self,s):
  assert s==2
  return self*self
 def reciprocal(self):
  assert self.x>self.r
  lo=R**2//(self.x+self.r)
  hi=R**2//(self.x-self.r)+1
  return B((lo+hi)//2,(hi-lo+1)//2)
 def upper(self):return abs(self.x)+self.r
def inv(x):
 if type(x)==int:return B.from_q(F(1,x))
 return x.reciprocal()
def atan(n):
 # alternating series at 1/n, truncate when next term below one arithmetic unit.
 y=F(0)
 for k in range(1000):
  t=F((-1)**k,(2*k+1)*n**(2*k+1))
  if abs(t)*R<1:
   r=B.from_q(y);r.r+=1;return r
  y+=t
 raise AssertionError
pi=16*atan(5)-4*atan(239)
def angle(m,n):
 m=m%n
 if m>n//2:m=n-m
 x=2*pi*m*inv(n)
 t=B.from_q(1);y=t
 for k in range(1,65):
  t=-t*(x*x)*inv(2*k*(2*k-1))
  y=y+t
 # first omitted term |x|^130/130!, at |x|<4.
 from math import factorial
 assert 4**130*R<factorial(130)
 y.r+=1
 return 2*y
def matrix(d):
 # Retain the same algebraic operations as rank.system but replace trigonometry and arithmetic.
 from functools import lru_cache
 n=520*d;T=20*d
 number=B.from_q
 def red(x):return x
 @lru_cache(None)
 def cos2(m):return angle(m,n)
 K0=number('.20890894205034952');K=red(K0*inv(d*d));H=red(1+K0-K)
 C=12*(1+K0)
 f=[number(a) for a in ['.08804304120602668','-.08773406624564173','-.08773406624564173','.08804304120602668']]
 g=number('.032');h=number('.04')
 E=[1,red((1+h*f[0])**2),red((1+h*f[0])**2),1]
 Z=inv(sum(E)*5*d)
 def apply(b,q):
  return [red(K*(b[i]*v-q[i-1]-q[(i+1)%5])) for i,v in enumerate(q)]
 free=[]
 for r in (1,2):
  for j in range(5):
   b=[red(4-cos2((r*i+j)*(n//5))) for i in range(5)]
   q=u=[1,0,0,0,0];sol=[]
   for t in range(T):
    a=apply(b,q);sol.append(a)
    q,u=[red(2*y-w+h*(f[t%4]*y-x)) for y,w,x in zip(q,u,a)],q
   free.append((b,sol,3-2*r))
 columns=[]
 for m in range(T-2):
  l=red(K*(2-cos2(m))+H*(2-cos2(5*m)))
  c=red(g*(1-l*inv(C)))
  x=y=1;v=[]
  for t in range(T):
   v.append(red(c*x))
   x,y=red(2*x-y+h*(f[t%4]-l)*x),x
  G=red(sum(a*E[t%4] for t,a in enumerate(v))*Z)
  k=[0]*T
  for b,sol,sg in free:
   q=u=[0]*5
   for t in range(T):
    q,u=[red(2*y-w+h*((f[t%4]-l)*y-x+2*v[t]*y0)) for y,w,x,y0 in zip(q,u,apply(b,q),sol[t])],q
    k[t]+=sg*q[0]
  columns.append([red(x*inv(5)) for x in k[3:]]+[G])
 return [list(row) for row in zip(*columns)]
def prove(q,r):
 w=[B.from_q(F(str(x))) for x in r['weights']]
 p=len(w)
 assert len(q)==p+1
 errors=[]
 for j,g in enumerate(q[-1]):
  c=g-sum(w[i]*q[i][j] for i in range(p))
  errors.append(c.upper())
 noise=F(isqrt(8*sum(x.upper()**2 for x in w)//5)+1,R*10**8)
 bias=F(max(errors)*6,1000*R)
 # Round displayed upper bounds up in units of 10^-13.
 def ceil13(x):return 1+(x*10**13).numerator//(x*10**13).denominator
 assert noise+bias<F(11,10**8)
 return dict(noise=ceil13(noise),bias=ceil13(bias),combined=ceil13(noise+bias))
if __name__=='__main__':
 data=json.loads(Path('certificate_weights.json').read_text())
 out={}
 for d in (1,2,3):
  q=matrix(d)
  out[d]={tag:prove([row[:lim] for row in q],data[str(d)][tag]) for tag,lim in [('smooth',9),('all',len(q))]}
  print(d,out[d])
 Path('certificate.json').write_text(json.dumps(out,indent=1))
