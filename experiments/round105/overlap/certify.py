"""Integer intervals, including all logarithms and trigonometric input."""
import contact as c
import json,math
from pathlib import Path
from fractions import Fraction
from functools import cache

S=10**70
def box(lo,hi):
 assert lo<=hi
 a=Interval.__new__(Interval);a.lo=lo;a.hi=hi
 return a
class Interval:
 __slots__=('lo','hi')
 def __init__(self,value):
  a=Fraction(value)*S;assert a.denominator==1
  self.lo=self.hi=a.numerator
 def __neg__(self):return box(-self.hi,-self.lo)
 def __add__(self,b):
  if not isinstance(b,Interval):b=Interval(b)
  return box(self.lo+b.lo,self.hi+b.hi)
 __radd__=__add__
 def __sub__(self,b):return self+(-b)
 def __rsub__(self,b):return (-self)+b
 def __mul__(self,b):
  if isinstance(b,int):return box(min(b*self.lo,b*self.hi),max(b*self.lo,b*self.hi))
  assert isinstance(b,Interval)
  v=[x*y for x in (self.lo,self.hi)for y in (b.lo,b.hi)]
  return box(min(v)//S,-(-max(v)//S))
 __rmul__=__mul__
 def __truediv__(self,b):
  assert type(b)==int and b>0
  return box(self.lo//b,-(-self.hi//b))
 def __pow__(self,n):
  assert n>=0
  a=Interval(1)
  for _ in range(n):a=a*self
  return a
def arctan(a):
 n=55
 assert S<(2*n+1)*a**(2*n+1)
 lo=sum(((-1)**i*S)//((2*i+1)*a**(2*i+1)) for i in range(n))
 return box(lo-1,lo+n+1)
def cos(x):
 assert max(abs(x.lo),abs(x.hi))<=8*S
 assert S*8**122<math.factorial(122)
 t=Interval(1);s=t
 z=-(x*x)
 for k in range(2,121,2):
  t=t*z/(k*(k-1));s+=t
 return s+box(-1,1)
def ln_reduced(a,b):
 # log(a/b) = 2 atanh((a-b)/(a+b)) for 1 <= a/b <= 2.
 assert b<=a<=2*b and b>0
 z=box(S*(a-b)//(a+b),-((-S*(a-b))//(a+b)))
 u=z*z
 t=z;s=Interval(0)
 n=80
 for k in range(n):
  s+=t/(2*k+1);t=t*u
 assert S*18<(2*n+1)*8*3**(2*n+1)
 return 2*s+box(0,1)
ln2=ln_reduced(2,1)
@cache
def lg(a):
 assert a>0
 r=a.bit_length()-S.bit_length()
 u,v=(a,S<<r) if r>=0 else (a<<(-r),S)
 if u<v:u*=2;r-=1
 return ln_reduced(u,v)+r*ln2
coef=Interval('.008')
def force(u):
 if u.lo==u.hi==0:return u
 tiny=S//10**50
 l=max(tiny,u.lo,-u.hi)
 h=max(tiny,-u.lo,u.hi)
 return u*box(lg(l).lo,lg(h).hi)*coef
def solve():
 data=json.loads(Path('contact.json').read_text())
 c.D=Interval;c.h=Interval('.04');c.p=Interval('1.72')
 c.cos=cos;c.tau=32*arctan(5)-8*arctan(239);c.F=force
 for f in [c.B,c.A0,c.B0]:f.cache_clear()
 for entry in data:
  a,b,k,t,i=(entry[x] for x in ['a','b','k','t','i'])
  y=(a-k*a*pow(b,-1,5))%5
  z=c.join(a,b,k*a%5,t,i)-c.join(y,b,0,t,i)
  assert z.lo*z.hi>0
  assert z.lo<=S*Fraction(entry['discrepancy'])+10**15 and S*Fraction(entry['discrepancy'])<=z.hi+10**15
  entry.update(lower=z.lo,upper=z.hi)
 print('certified',len(data),'max width',max(e['upper']-e['lower'] for e in data)/S)
 print('smallest absolute endpoint',min(min(abs(e['lower']),abs(e['upper'])) for e in data)/S)
 Path('certified.json').write_text(json.dumps(dict(denominator=S,enclosures=data),indent=1))
if __name__=='__main__':solve()
