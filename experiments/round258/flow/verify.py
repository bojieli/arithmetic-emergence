"""Interval coefficients for the exact periodic neutral 1D kernel."""
from fractions import Fraction as Q
from math import isqrt
from decimal import Decimal as D,getcontext
import json
getcontext().prec=135
# Endpoints in units 10^-150. Endpoints of inputs are enclosed exactly.
S=10**150
class I:
 def __init__(self,l,h=None):
  if h is None:
   x=Q(l)*S
   self.l=x.numerator//x.denominator
   self.h=-((-x.numerator)//x.denominator)
  else:self.l,self.h=l,h
  assert self.l<=self.h
 def __add__(self,y):
  if not isinstance(y,I):y=I(y)
  return I(self.l+y.l,self.h+y.h)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l)
 def __sub__(self,y):return self+-y
 def __rsub__(self,y):return -self+y
 def __mul__(self,y):
  if not isinstance(y,I):y=I(y)
  p=[x*z for x in (self.l,self.h)for z in (y.l,y.h)]
  return I(min(p)//S,-(-max(p)//S))
 __rmul__=__mul__
 def inv(self):
  assert self.l>0
  return I(S*S//self.h,-(-S*S//self.l))
 def sqrt(self):
  assert self.l>0
  return I(isqrt(self.l*S),isqrt(self.h*S)+1)
 def mid(self):return D(self.l+self.h)/D(2*S)
def logbound(x):
 z=(x-1)/(x+1)
 n=165
 y=sum(2*z**(2*j+1)/(2*j+1) for j in range(n))
 return I(I(y).l,I(y+2*z**(2*n+1)/((2*n+1)*(1-z*z))).h)
def mul(a,b):
 out=[I(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
r=1+I('.008')*(6*logbound(Q(2))+logbound(Q('84.79318771573914')/64)-4)
assert r.l>S and r.h<1004*S//1000
m=2+r+r.inv()
# f, z, R² are polynomials in t=lambda/5.
f=mul([I('.02')*(m-2),I('-.004')],[2*m,-I('.2')*(m+2),I('.04')])
z=[I(1)]+[-5*x for x in f]
poly=mul(f,[I(2)]+z[1:])
degree=385
R=[poly[0].sqrt()]
for n in range(1,degree+1):
 c=poly[n]if n<len(poly)else I(0)
 for j in range(1,n):c-=R[j]*R[n-j]
 R.append(c*(2*R[0]).inv())
K=mul([I(0)]+[5*x for x in z],R)[:degree+1]
# |lambda|<=10 gives |R|<2, |lambda z R|<200.
# lambda/5 has spectrum inside [0,1]. Tail ≤ M 2^-degree.
pad=-((-200*S)//(2**degree))
assert pad*10**112<S
def kernel(N):
 # On an even periodic ring the sign-transformed matrix L/5 is nonnegative.
 # Each coefficient on the stencil is exactly represented at the chosen precision.
 k=Q('.20890894205034952')*Q(100,N)**2
 h=1+Q('.20890894205034952')-k
 assert N%2==0 and 0<k and 0<h and 4*(k+h)<5
 a,b=(x*S/5 for x in (k,h))
 assert a.denominator==b.denominator==1
 a,b=int(a),int(b)
 c=2*(a+b)
 lo,hi=[S]+[0]*(N-1),[S]+[0]*(N-1)
 kl,kh=[0]*N,[0]*N
 rr=[0]*N
 for n in range(degree+1):
  d=K[n];r=R[n].l+R[n].h
  nlo=[];nhi=[]
  for i in range(N):
   l,h=lo[i],hi[i]
   kl[i]+=d.l*(l if d.l>=0 else h)
   kh[i]+=d.h*(h if d.h>=0 else l)
   rr[i]+=r*(l+h)
   nlo.append((c*l+a*(lo[i-1]+lo[(i+1)%N])+b*(lo[i-5]+lo[(i+5)%N]))//S)
   nhi.append((c*h+a*(hi[i-1]+hi[(i+1)%N])+b*(hi[i-5]+hi[(i+5)%N])+S-1)//S)
  lo,hi=nlo,nhi
 return ([(-1 if i%2 else 1)*I(kl[i]//S-pad,-(-kh[i]//S)+pad)for i in range(N)],
         [D((-1 if i%2 else 1)*rr[i])/D(4*S*S)for i in range(N)])
def reconstruction(N,a,b,rr):
 # Independent flux inference from the two adjacent density arrays with zero mean.
 m=N//2
 k=D('.20890894205034952')*(D(100)/N)**2
 j=1+D('.20890894205034952')-k
 H=D(80)/N
 def lap(t):
  return [2*(k+j)*x-k*(t[i-1]+t[(i+1)%N])-j*(t[i-5]+t[(i+5)%N])for i,x in enumerate(t)]
 def apply_z(t):
  v=[D(0)]*N
  for g in z[::-1]:
   v=[x/5+g.mid()*y for x,y in zip(lap(v),t)]
  return v
 X=[D(int(i==a or i==m+a))for i in range(N)]
 P=[D(int(i==N-b)-int(i==m-b))for i in range(N)]
 rp=[rr[i+b-N]-rr[i+b-m]for i in range(N)]
 lr=lap([rr[i-a]+rr[i-m-a]for i in range(N)])
 zx=apply_z(X);zp=apply_z(P)
 def rho(t,p):
  return [(p[i]**2+sum(q*((x-t[i-l])**2+(x-t[(i+l)%N])**2)/2 for l,q in [(1,k),(5,j)]))/(2*H**2)for i,x in enumerate(t)]
 def future(s):return rho([x+s*y for x,y in zip(zx,rp)],[x-s*y for x,y in zip(zp,lr)])
 plus,minus=future(1),future(-1)
 face=[];v=D(0)
 for x,y in zip(plus,minus):
  v-=(x-y)/8
  face.append(v)
 return (face[0]+face[-1])/2-sum(face)/N,rho(X,P)
def main():
 out=[]
 for N in [200,400,800]:
  kk,rr=kernel(N);m=N//2
  for radius,a in [(4,30),(25,35),(50,60),(100,110)]:
   if min(a,m-a)<=max(radius+5,25):continue
   d=2*a
   J=kk[d]*Q(N*N,4*80**2)
   measured,rho=reconstruction(N,a,a,rr)
   assert not (J.l<=0<=J.h)
   assert max(rho[-radius:]+rho[:radius+1])==0
   rel=abs(measured/J.mid()-1)
   assert rel<D('1e-30'),rel
   out.append(dict(N=N,radius=radius,a=a,d=d,flux=str(J.mid()),low_units=str(J.l),high_units=str(J.h),relative_discrepancy=str(rel),sum_density=str(sum(rho))))
 print(json.dumps(dict(scale=str(S),degree=degree,rows=out),indent=2))
if __name__=='__main__':main()
