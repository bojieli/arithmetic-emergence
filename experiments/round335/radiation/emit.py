import sys,os,random
os.environ['STENCIL']='mixed'
sys.path[:0]=['../../round331/local','../../round316/stencil']
import stencil,experiment as E,lattice as L,law
from continuum import *
from math import sin,cos,prod
from functools import lru_cache
from lattice import freq,shell,near,skew,avg
def norm(x):return mul(x,1/length(x))
def den(n,p):
 if not n:return lor(p,p)
 x=.8/n*freq(n,0,p[1:])
 return L.den(n,0,p)*x/sin(x) if x else L.den(n,0,p)
def factor(n,k):
 if not n:return .25
 return .25*prod(((1+2*cos(t)+2*cos(2*t))/5)**2 for t in L.ang(n,k)[1:])
@lru_cache(4096)
def V(n,p,q,old=False):
 k=plus(p,q,-1);b=factor(n,k)*(den(n,p)+den(n,q))
 if not n:return add(vertex(p,q,0),eta,b if old else 0)
 G=L.metric(n,k[1:])
 T=law.raw(n,L.ang(n,p),L.ang(n,q),2)[0]
 return mtx(lambda i,j:T[i][j]/(G[i]*G[j])-(0 if old else b*eta[i][j]))
def source(n,p,q):
 k=plus(p,q,-1);u=skew(n,k);w=lor(u,u)
 return k,field(V(n,p,q),w),abs(w)
def legs(n,p,q,k,h):
 R=plus(plus(p,q,-1),k)
 J=avg(n,R,scalarcontact(near(n,p),near(n,q),0,avg(n,k,h)))
 C=scale(eta,0);O=C;D=C;gap=1e10
 for a,out,inc in [(plus(p,k),lambda z:(z,q),lambda z:(p,z)),(plus(q,k,-1),lambda z:(p,z),lambda z:(z,q))]:
  f=den(n,a);gap=min(gap,abs(f))
  X=V(n,*out(a));Y=V(n,*inc(a))
  c=contract(h,Y);b=factor(n,k)*tr(h);U=scale(eta,factor(n,R))
  C=add(C,scale(X,c/f))
  O=add(O,scale(V(n,*out(a),True),contract(h,V(n,*inc(a),True))/f))
  # Contact from the two linear changes of external scalar variable
  # and their product in the free action. No internal propagator.
  D=add(D,add(scale(X,b),scale(U,c+f*b)))
 return C,O,D,J,gap
def momenta(n,directions,t):
 a,e,d=directions
 wave=lambda x:shell(n,0,x,1)
 p=wave(mul(a,.7));k=wave(mul(a,-.7));R=wave(mul(d,t))
 def pair(x):
  q=mul(e,x)
  return wave(q),wave(plus(mul(q,-1),R[1:],-1))
 def mismatch(x):
  q,u=pair(x)
  return p[0]+k[0]-q[0]-u[0]-R[0]
 lo=.1;hi=1.
 assert mismatch(lo)<0<mismatch(hi)
 for _ in range(56):
  x=(lo+hi)/2
  if mismatch(x)<0:lo=x
  else:hi=x
 return p,k,*pair(x),R,abs(mismatch(x))
def project(d,T):return tuple(contract(tt(d,i),T)for i in (0,1))
def run(n,dirs,t):
 p,k,q,u,R,err=momenta(n,dirs,t)
 S,H,w=source(n,p,q);K,B,v=source(n,k,u)
 A,O,D,J,a=legs(n,p,q,K,B);F,P,U,M,b=legs(n,k,u,S,H)
 G=avg(n,R,E.gravity(near(n,S),avg(n,S,H),near(n,K),avg(n,K,B),near(n,R)))
 base=add(add(J,M),G);new=add(add(A,F),base);old=add(add(O,P),base)
 same=add(old,add(D,U),-1)
 sc=sum(map(size,[A,F,J,M,G]));d=skew(n,R)
 ward=lambda x:length(div(d,x))/(length(d)*sc)
 y=project(d,new);z=project(d,old)
 return [err,min(a,b,v,w),normdiff(same,new)/sc,ward(new),ward(old),length(plus(y,z,-1))/length(y),*y,*z]
def sample():
 r=random.Random(33517)
 for i in range(32):yield tuple(norm(tuple(r.gauss(0,1)for _ in range(3)))for j in range(3))
if __name__=='__main__':
 for i,ds in enumerate(sample()):
  for n in (4,8,16,32,64,0):print(i,n,*run(n,ds,.21))
