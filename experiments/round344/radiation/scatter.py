import sys,random
sys.path[:0]=['../full','../../round335/radiation']
import graph as g
from emit import *
from math import tau,pi
from cmath import exp
from functools import lru_cache
C=L.c;D=L.D;K=law.K
def dotc(x,y):return sum(a*b.conjugate()for a,b in zip(x,y))
def samples():
 r=random.Random(34411)
 unit=lambda:norm(tuple(r.gauss(0,1)for _ in range(3)))
 for b in range(5):
  for j in range(1,5):
   for i in range(3):
    a,k=unit(),unit()
    while abs(dot(a,k))>=.45:k=unit()
    yield (j,b),(j%4+1,(2*b+1)%5),(mul(a,.85),mul(k,.95),unit(),unit())
@lru_cache(None)
def base(r):return g.xy(r,1,1)
class Study:
 def __init__(self,n,mode):
  self.n=n;self.H=.8/n if n else 0;self.mode=mode
  self.phase=lambda x:tuple(v/(n*C) for v in x)if n else (0.,)*3
  self.spec=lru_cache(None)(self.spectrum)
  self.d=lru_cache(None)(self.derivative)
 def spectrum(self,r,p):
  n=self.n
  x,y,w=[(exp(.2j*v)if self.mode=='bare'else g.corrected(v/5))for v in self.phase(p)]
  if r:
   eig,U=g.xy(r,x,y);V=base(r)[1]
   for i in range(5):
    alias=round(self.phase(p)[0]/tau)
    ref=[a*exp(-1j*tau*alias*t/5)for t,a in enumerate(V[i])]
    z=dotc(U[i],ref);U[i]=mul(U[i],z.conjugate()/abs(z))
  else:eig=[4-2*(x.real+y.real)];U=[(1.,)]
  Y=g.common(mul(self.phase(p),.2))
  def state(a,v):
   a+=2-2*w.real
   m=K*D*a
   freq=g.core.shape(g.law(Y+K*a/n**2))[1]/self.H if n else sqrt(dot(p,p)+m)
   return freq,m,v
  return [state(a,v)for a,v in zip(eig,U)]
 def shell(self,r,p):return (-self.spec(r[0],p)[r[1]][0],*p)
 def gap(self,r,p):
  a=self.spec(r[0],p[1:])[r[1]][0];b=p[0];h=self.H
  return 4*sin(.5*h*(a+b))*sin(.5*h*(a-b))/h**2 if h else (a+b)*(a-b)
 def derivative(self,p):
  if not self.n:return p
  def f(t):return sin(t)*(1+2*sin(t/2)**2/3+8*sin(t/2)**4/15)
  return (f(p[0]*self.H)/self.H,*(self.n*C*f(t)for t in self.phase(p[1:])))
 def z(self,r,p):
  if not self.n:return 1.
  def u(x):
   v=4*sin(x/2)**2
   return v*(1+v/12)
  a=u(p[0]*self.H)
  b=sum(map(u,self.phase(p[1:])))*(.8*C)**2+self.H**2*self.spec(r[0],p[1:])[r[1]][1]
  return 1-(a+b)/24+(a*a+a*b+b*b)/720-(a+b)**2/1152
 def tensor(self,p):
  z=self.z((0,0),p)
  if self.mode in ('filtered','omit','bare') and self.n:
   W=prod(((1+2*cos(v/5)+2*cos(2*v/5))/5)**2 for v in self.phase(p[1:]))
   a=W**4
   z*=a*(4+a*(-6+a*(4-a)))
  return z
 def pair(self,r,b,p,c,q,h=None):
  _,m,v=self.spec(r,p[1:])[b];_,l,u=self.spec(r,q[1:])[c]
  m=0 if self.mode=='omit' else (m+l)/2
  T=vertex(self.d(p),self.d(q),m) if h is None else scalarcontact(self.d(p),self.d(q),m,h)
  return scale(T,dotc(v,u)*self.z((r,b),p)*self.z((r,c),q))
 def geom(self,i,j,ds,t=.09):
  a,b,e,d=ds;p=self.shell(i,a);k=self.shell(j,b);R=self.shell((0,0),mul(d,t))
  mid=mul(plus(plus(p,k),R,-1)[1:],.5)
  def evalx(x):
   q=self.shell(i,plus(mid,e,x));u=self.shell(j,plus(mid,e,-x))
   return p[0]+k[0]-R[0]-q[0]-u[0],q,u
  lo=0.;hi=3.
  assert evalx(lo)[0]<0<evalx(hi)[0]
  for _ in range(54):
   x=(lo+hi)/2
   if evalx(x)[0]<0:lo=x
   else:hi=x
  er,q,u=evalx(x)
  return p,k,q,u,R,abs(er)
 def run(self,i,j,ds):
  p,k,q,u,R,er=self.geom(i,j,ds)
  zero=scale(eta,0);total=zero;sc=0;gap=1e10;linear=0;aliases=zero;off=0
  def source(label,x,y):
   nonlocal gap,linear
   r,b=label;S=plus(x,y,-1);P=scale(self.pair(r,b,x,b,y),self.tensor(S))
   w=self.gap((0,0),S);gap=min(gap,abs(w))
   if not a:linear=max(linear,length(div(self.d(S),P))/(length(self.d(S))*size(P)))
   return S,field(P,w)
  def recoil(label,x,y,T,h):
   nonlocal gap,off
   r,b=label
   force=zero
   for z,outer,inner in [(plus(x,T),True,False),(plus(y,T,-1),False,True)]:
    for l in range(5):
     w=self.gap((r,l),z);gap=min(gap,abs(w))
     X=self.pair(r,l,z,b,y);Y=self.pair(r,b,x,l,z)
     if not outer:X,Y=Y,X
     term=scale(X,contract(h,Y)/w)
     if l!=b:off=max(off,size(term))
     force=add(force,term)
   return scale(add(force,self.pair(r,b,x,b,y,h)),self.tensor(T)*self.tensor(R))
  for a in ([0] if not self.n or self.mode=='project'else [0,1,-1,2,-2]):
   # Shift outgoing labels and transform their eigenvectors through the exact magnetic cell gauge.
   shift=(0.,tau*C*self.n*a,0.,0.)
   Q=plus(q,shift,-1);U=plus(u,shift)
   S,h=source(i,p,Q);T,b=source(j,k,U)
   A=recoil(i,p,Q,T,b);B=recoil(j,k,U,S,h)
   G=scale(E.gravity(self.d(S),h,self.d(T),b,self.d(R)),self.tensor(S)*self.tensor(T)*self.tensor(R))
   x=add(add(A,B),G)
   total=add(total,x);sc+=size(A)+size(B)+size(G)
   if a:aliases=add(aliases,x)
  d=self.d(R)
  res=prod(sqrt(self.H*x[0]/sin(self.H*x[0]))for x in (p,k,q,u,R)) if self.n else 1
  return [er,gap,linear,length(div(d,total))/(length(d)*sc),size(aliases)/sc,off/sc],mul(project(R,total),res)
