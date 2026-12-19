"""Outward rounded intervals for the crossing and mixing coefficient sign."""
from fractions import Fraction as F
from model import offdiag
from pathlib import Path
import json
S=10**29
class I:
 def __init__(self,a,b):
  assert isinstance(a,int) and isinstance(b,int) and a<=b
  self.a=a; self.b=b
 def __add__(self,t):
  y=lift(t)
  return I(self.a+y.a,self.b+y.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,t):return self+(-t)
 def __rsub__(self,t):return t+(-self)
 def __mul__(self,t):
  y=lift(t)
  v=(self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b)
  return I(min(v)//S,-(-max(v)//S))
 __rmul__=__mul__
 def inv(self):
  assert self.a>0
  return I(S*S//self.b,-(-S*S//self.a))
 def __truediv__(self,t):return self*lift(t).inv()
 def __rtruediv__(self,t):return t*self.inv()
 def __repr__(self):return f'[{self.a/S},{self.b/S}]'
def lift(x):
 if isinstance(x,I):return x
 q=F(x)*S
 return I(q//1,-(-q//1))
def span(a,b):return I(lift(a).a,lift(b).b)
def logbound(x):
 t=(1-x)/(1+x)
 assert 0<t<1
 l=-2*sum(t**(2*i+1)/(2*i+1) for i in range(40))
 return span(l-2*t**81/81/(1-t*t),l)
r0,r1=F('.41524542946407'),F('.41524542946408')
assert (r0+2-1/r0+logbound(r0)/125).b<0
assert (r1+2-1/r1+logbound(r1)/125).a>0
e0,e1=F('1.00352172164823'),F('1.00352172164825')
assert (e0-1/e0+logbound(r1)/125).b<0
assert (e1-1/e1+logbound(r0)/125).a>0
eta=span(e0,e1)
r=span(r0,r1)
C=25*(eta-r)-lift('.2')
g=2/(1+eta)
def T(l):
 x,y=1+eta-l/25,1+1/eta-l/25
 return 2+(x*y)*(x*y)-(x+y)*(x+y)
def Tp(l):
 x,y=1+eta-l/25,1+1/eta-l/25
 return -2*(x+y)*(x*y-2)/25
l,u=lift('.00030570928'),lift('.00030570932')
assert (T(l)+T(C-l)).a>0 and (T(u)+T(C-u)).b<0
z=span(l,u)
assert T(z).b<2*S and T(z).a>0
slope=(Tp(z)-Tp(C-z))/2
assert slope.b<0
det=offdiag(z,C,eta,r,g,g*eta)
print(C,z,det,slope)
assert det.b<0
# Invertibility of the periodic-orbit equations at zero mean.
J=(C-25-(eta-1)*25)*(C-75-(1/eta-1)*25)-625
assert J.a>0
assert (-100-(eta-1)*25-(1/eta-1)*25).b<0
Path('proof.json').write_text(json.dumps(dict(scale=S,C=C,lambda_bracket=z,det_times_A2=det,
 slope=slope,orbit_J=J),default=lambda x:[x.a,x.b],indent=2)+'\n')
