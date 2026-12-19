import sys,os
os.environ['STENCIL']='sixth'
sys.path.insert(0,'../../round316/stencil')
import stencil as s, eig
from math import cos,sin,sqrt,pi,tau,prod,hypot
from cmath import exp
from functools import lru_cache
from itertools import product
from random import Random
C=12*s.B
m=s.m
def coef(r):return 15-10*cos(tau*r/5)
def deriv(r,t):return 5*t**4-30*t*t+coef(r)
def dd(r,t,u):return sum(t**i*u**(4-i)for i in range(5))-10*(t*t+t*u+u*u)+coef(r)
def f(p):return 2*(cos(5*p[0])+cos(5*p[1]))
def lc(n,p):
 k=s.kap/n**2
 return k*(6-2*cos(p[2]))+(s.B-k)*sum(4*sin(2.5*x)**2*a for a,x in zip(s.factors(1/n,p),p))
def conv(a,b):return [sum(x*y for i,x in enumerate(a)for j,y in enumerate(b)if i+j==l)for l in range(len(a)+len(b)-1)]
u=.04*C
F=[.02*x for x in conv([m-2-u,.04],[2*m-(m+2)*u+u*u,.04*(m+2-2*u),.04**2])]
G=[2-C*F[0],*(F[i]-C*F[i+1]for i in range(3)),F[-1]]
W=conv(F,G);assert min(F+G+W)>0
# z(l)=G(C-l)-1
def zp(l,h):return -sum(w*sum((C-l)**i*(C-h)**(j-1-i)for i in range(j))for j,w in enumerate(G))
def inner(a,b):return sum(x.conjugate()*y for x,y in zip(a,b))
def ds(F,p,q):
 a=list(p);ans=[0.]*3
 for order in [(0,1,2),(2,1,0)]:
  a=list(p)
  for i in order:
   x=F(a);a[i]=q[i];y=F(a)
   ans[i]+=.5*(y-x)/(2*sin((q[i]-p[i])/2))
 return ans
def mode(n,r,p,i):
 t,v=eig.harper(r,*p[:2]);t=t[i];v=v[i]
 l=lc(n,p)-s.kap*t/n**2
 z,theta,_=s.core.shape(l)
 return t,v,l,z,theta
def ward():
 rng=Random(331)
 print('n r cases divergence no_short diagonal_energy velocity min_weight max_weight')
 for n,r in product([1,4,16,64],[1,2]):
  k=s.kap/n**2
  errs=[];bad=[];weights=[];diag=[];vel=[]
  for _ in range(4):
   p=tuple(rng.uniform(-.6,.6)for _ in range(3));q=tuple(rng.uniform(-.6,.6)for _ in range(3))
   for i,j in product(range(5),repeat=2):
    t,v,l,z,x=mode(n,r,p,i);u,w,h,Z,y=mode(n,r,q,j)
    if i==j:
     weights.append(deriv(r,t)**2)
     diag.append(abs((sin(x)*dd(r,t,t))**2-(1-z*z)*weights[-1])/weights[-1])
     for a in range(3):
      def shift(d):return tuple(v+d*(b==a)for b,v in enumerate(p))
      step=1e-5
      d=lambda fn:(fn(shift(step))-fn(shift(-step)))/(2*step)
      vx=d(lambda P:mode(n,r,P,i)[-1])
      jx=zp(l,l)*(deriv(r,t)*d(lambda P:lc(n,P))-k*d(f))
      vel.append(abs(vx+jx/(deriv(r,t)*sin(x))))
    b=dd(r,t,u)
    for m in range(5):
     Q=(q[0]+tau*m/5,*q[1:])
     O=sum(a.conjugate()*c*exp(-1j*tau*m*j/5) for j,(a,c) in enumerate(zip(v,w)))
     L=ds(lambda P:lc(n,P),p,Q);D=ds(f,p,Q)
     S=[zp(l,h)*(b*a-k*d)for a,d in zip(L,D)]
     for g,jj in product([1,-1],repeat=2):
      K=[2*sin((jj*y-g*x)/2),*(2*sin((a-b)/2)for a,b in zip(Q,p))]
      J=[b*sin((g*x+jj*y)/2),*S]
      # Tensor is O times J_mu J_nu. Normalize by max(1, norm J).
      residual=abs(O*inner(K,J))
      errs.append(residual/max(1,hypot(*J)))
      bad.append(abs(O*inner(K,[J[0],*(zp(l,h)*b*a for a in L)]))/max(1,hypot(*J)))
  print(n,r,len(errs),*['%.8g'%a for a in [max(errs),max(bad),max(diag),max(vel),min(weights),max(weights)]])
  assert max(errs)<1e-10 and max(diag)<1e-12 and max(vel)<1e-6
if __name__=='__main__':ward()
