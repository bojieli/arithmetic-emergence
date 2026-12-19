"""Integer interval proof. All products enclose endpoints before rounding."""
from fractions import Fraction as F
from pathlib import Path
import json
D=10**20
def lift(a):
 if isinstance(a,I):return a
 x=F(a)*D
 return I(x//1,-(-x//1))
class I:
 def __init__(self,a,b):
  assert isinstance(a,int) and isinstance(b,int) and a<=b
  self.a=a
  self.b=b
 def __add__(self,x):
  x=lift(x)
  return I(self.a+x.a,self.b+x.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,x):return self+(-x)
 def __rsub__(self,x):return x+(-self)
 def __mul__(self,x):
  x=lift(x)
  t=(self.a*x.a,self.a*x.b,self.b*x.a,self.b*x.b)
  return I(min(t)//D,-(-max(t)//D))
 __rmul__=__mul__
 def inv(self):
  assert self.a>0
  return I(D**2//self.b,-(-D**2//self.a))
 def __truediv__(self,x):return self*lift(x).inv()
 def __rtruediv__(self,x):return x*self.inv()
 def __repr__(self):return f'[{self.a/D},{self.b/D}]'
def span(a,b):return I(lift(a).a,lift(b).b)
def logbound(x):
 t=(1-x)/(1+x)
 assert 0<t<1
 l=-2*sum(t**(2*i+1)/(2*i+1) for i in range(28))
 return span(l-2*t**57/57/(1-t*t),l)
r0,r1=F('0.41524542946'),F('0.41524542947')
assert (r0+2-1/r0+logbound(r0)/125).b<0
assert (r1+2-1/r1+logbound(r1)/125).a>0
e0,e1=F('1.00352172164'),F('1.00352172166')
assert (e0-1/e0+logbound(r1)/125).b<0
assert (e1-1/e1+logbound(r0)/125).a>0
eta=span(e0,e1)
tau=lift('.04')
K=((eta-span(r0,r1))/tau-lift('.2'))/12-1
assert K.a>lift('.20890').b and K.b<lift('.20892').a
sqrt5=span('2.23606797749','2.23606797751')
assert sqrt5.a**2<5*D**2<sqrt5.b**2
coeff=[]
for r,x in [(1,span('2.96644798912','2.96644798916')),(2,span('2.61803398873','2.61803398877'))]:
 t=15-10*((sqrt5 if r==1 else -sqrt5)-1)/4
 def poly(a):return a**5-10*a**3+t*a-4
 assert poly(F(x.a,D)).b<0 and poly(F(x.b,D)).a>0
 P=5*x*x*x*x-30*x*x+t
 assert P.a>25*D
 gap=K*(4-x)
 assert gap.b*3<2*lift('.44').a
 coeff.append(dict(root=x,gap=gap,axis=(25+K*25/P)/(25+K)))
assert coeff[0]['gap'].b<coeff[1]['gap'].a
assert coeff[0]['axis'].b<coeff[1]['axis'].a
S=2+eta+1/eta
ga,gb=2/(1+eta),2*eta/(1+eta)
N=18
# For 0<=u<=.15, tails of A and A' above degree 18 are both below 1e-18.
z=F('.075')
assert z**(N+1)/(1-z)<F('1e-18')
assert z**N*((N+1)-N*z)/(2*(1-z)**2)<F('1e-18')
tiny=span(0,'1e-18')
a=[F(1)]
for i in range(1,N+1):a.append(a[-1]*i/(2*i+1))
def check(l):
 t=tau*l
 x=1+eta-t
 y=1+1/eta-t
 f=S-2-t
 b=2*S-(S+2)*t+t*t
 Q=tau*f*b/2
 Qp=tau*tau*(f*(2*t-S-2)-b)/2
 u=l*Q
 assert 0<=u.a<=u.b<=lift('.15').a
 A=lift(a[-1])
 Ap=lift(0)
 for j in range(N-1,-1,-1):
  Ap=A+u*Ap
  A=a[j]+u*A
 A=A+tiny
 Ap=Ap+tiny
 J=(1-u/2)*A
 Jp=(1-u/2)*Ap-A/2
 p=tau*(x*y*(ga*y+gb*x)-2*(x+y))
 pp=tau*tau*(4-ga*y*y-gb*x*x-4*x*y)
 up=tau*(x+y)*(x*y-2)
 upp=tau*tau*(4-x*x-y*y-4*x*y)
 Ep=2*up*A/F('.64')
 Epp=2*(upp*A+up*up*Ap)/F('.64')
 R=p/(Q*J)
 Rp=(pp-R*(Qp*J+Q*up*Jp))/(Q*J)
 return dict(Ep=Ep,Epp=Epp,R=R,Rp=Rp)
def hull(rows):
 return {k:I(min(r[k].a for r in rows),max(r[k].b for r in rows)) for k in rows[0]}
n=1024
rows=[check(span(F(11*j,25*n),F(11*(j+1),25*n))) for j in range(n)]
all_j=hull(rows)
at0=check(lift(0))
atmax=check(lift('.44'))
print(K,coeff,all_j,at0,atmax)
assert all_j['Epp'].a>0 and all_j['Rp'].a>0
assert at0['R'].a>D and atmax['R'].b<lift('1.002').a
assert coeff[0]['axis'].a>lift('.99').b
assert (atmax['Ep']/at0['Ep']).b<lift('1.01').a
assert (atmax['Ep']/at0['Ep']*coeff[1]['axis']).b<D
# The four-tick parity-paired trace coincidence must be excluded separately.
C=12*(1+K)
def T(l):
 x,y=1+eta-tau*l,1+1/eta-tau*l
 return (x*y)*(x*y)-(x+y)*(x+y)+2
def Tp(l):
 x,y=1+eta-tau*l,1+1/eta-tau*l
 return -2*tau*(x+y)*(x*y-2)
l=span(0,'.44')
slope=Tp(l)-Tp(C-l)
assert slope.b<0
for p,d in zip(coeff,[2119,2834]):
 lo=3*p['gap']/(d-1)
 hi=3*p['gap']/d
 before=T(lo)+T(C-lo)
 after=T(hi)+T(C-hi)
 print(d,slope,before,after)
 assert before.b<0<after.a
 p.update(first_d_above=d,before=before,after=after)
Path('proof.json').write_text(json.dumps(dict(scale=D,intervals=n,K=K,coeff=coeff,
 slope=slope,bounds=all_j,at0=at0,atmax=atmax),default=lambda x:[x.a,x.b],indent=2)+'\n')
