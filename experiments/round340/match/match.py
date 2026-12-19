import sys
sys.path.insert(0,'../../round335/radiation')
from emit import *
from moving import moving,vectors
from math import atan
import inspect
exec(inspect.getsource(moving).replace('def moving','def zero').replace('shell(n,','shell(0,'))
# All simulation expressions are pure functions once a rule is selected.
cached0=stencil.cached
src=inspect.getsource(cached0).replace('def cached(', 'def capped(').replace('d=sqrt(J/2)', 'd=sqrt((J-24*k/25*(1-cos(2.5*x)**8)**3)/2)')
assert 'cos(2.5*x)**8' in src
exec(src,stencil.__dict__)
def prepare(n,order,fixed):
 stencil.cached=stencil.capped if fixed==2 else cached0
 k=law.K/n**2
 stencil.B=1+law.K+(24*k/25 if fixed else 0.)
 switch(order)
 c0=sqrt(stencil.core.shape(0)[2]**2/.64*(stencil.B-k+k/25))
 return c0
axes=[(1,2,3),(1,-3,2),(-2,3,1),(4,1,2),(2,4,-1),(-1,1,4)]
def examples():
 for axis in axes:
  for s in (-1,1):yield 0,(None,None,mul(norm(axis),s)),.01
 for v in sample():yield 1,v,.21
 r=random.Random(34031)
 def direction():return norm(tuple(r.gauss(0,1)for _ in range(3)))
 for _ in range(24):
  a,b=direction(),direction()
  while abs(dot(a,b))>.55:b=direction()
  yield 2,(mul(a,.65),mul(b,.85),direction(),direction()),.07
def geometry(n,kind,ds,t,ref=False):
 if kind==1:return momenta(n,ds,t)
 if kind==0:return zero(n,ds,t) if ref else moving(n,ds,t)
 p,k,e,d=ds
 w=lambda x:shell(0 if ref else n,0,x,1)
 p,k=w(p),w(k);R=w(mul(d,t));C=mul(plus(plus(p,k),R,-1)[1:],.5)
 def state(x):
  q,u=w(plus(C,e,x)),w(plus(C,e,-x))
  return p[0]+k[0]-R[0]-q[0]-u[0],q,u
 lo,hi=0.,4.
 assert state(lo)[0]<0<state(hi)[0]
 for _ in range(55):
  x=(lo+hi)/2
  if state(x)[0]<0:lo=x
  else:hi=x
 err,q,u=state(x)
 return p,k,q,u,R,abs(err)
def switch(order):
 stencil.variant='sixth' if order==6 else 'mixed'
 for f in [stencil.cached,stencil.ab,stencil.higher,stencil.metric,L.freq]:f.cache_clear()
def run(n,pts,order,mode):
 p,k,q,u,R,err=pts
 H=.8/n if n else 1
 c0=speed if n else L.c
 s=c0/L.c
 degree=2 if mode=='low' else order
 @lru_cache(None)
 def d(x):
  if not n:return x
  def diff(y):
   v=sin(y/2)**2
   return sin(y)*(1+(2*v/3 if degree>=4 else 0)+(8*v*v/15 if degree>=6 else 0))
  return tuple(diff(y)*(1/H if i==0 else 5*n*c0)for i,y in enumerate(L.ang(n,x)))
 @lru_cache(None)
 def z(x,tensor=False):
  if not n or mode=='none' or (mode=='scalar' and tensor):return 1.
  b=[4*sin(y/2)**2 for y in L.ang(n,x)]
  b=[v*(1+v/12)for v in b]
  a=b[0];v=sum(b[1:])*(4*c0)**2
  y=-(a+v)/12
  return 1+y/2+((a*a+a*v+v*v)/720-y*y/8 if order==6 else 0)
 def V(x,y):
  return scale(vertex(d(x),d(y),0),z(x)*z(y)*z(plus(x,y,-1),True))
 def source(x,y):
  S=plus(x,y,-1);P=V(x,y);w=den(n,S)
  return S,field(P,w),abs(w),length(div(d(S),P))/(length(d(S))*size(P))
 def recoil(x,y,T,h):
  a=plus(x,T);b=plus(y,T,-1)
  A=scale(V(a,y),contract(h,V(x,a))/den(n,a))
  B=scale(V(x,b),contract(h,V(b,y))/den(n,b))
  J=scale(scalarcontact(d(x),d(y),0,h),z(x)*z(y)*z(T,True)*z(R,True))
  return add(A,B),J,min(abs(den(n,a)),abs(den(n,b)))
 S,h,w,l1=source(p,q);K,b,v,l2=source(k,u)
 A,J,f=recoil(p,q,K,b);B,M,g=recoil(k,u,S,h)
 G=scale(E.gravity(d(S),h,d(K),b,d(R)),z(S,True)*z(K,True)*z(R,True))
 total=add(add(A,B),add(add(J,M),G))
 scale0=sum(map(size,[A,B,J,M,G]))
 # Normalize by the actual discrete residue relative to the same frequency in continuum units.
 res=prod(sqrt(H*x[0]/sin(H*x[0]))for x in (p,k,q,u,R)) if n else 1.
 axis=(-length(R[1:]),*R[1:])
 return [err,min(w,v,f,g),max(l1,l2),length(div(d(R),total))/(length(d(R))*scale0),length(div((R[0],*mul(R[1:],s)),total))/(length(R)*scale0),*mul(project(axis,total),res)]
if __name__=='__main__':
 for fixed in (0,1,2):
  for order in (4,6):
   for n in (4,8,16,32):
    speed=prepare(n,order,fixed)
    scale2=(speed/L.c)**2
    for i,(kind,ds,t) in enumerate(examples()):
     pts=geometry(n,kind,ds,t)
     ref=geometry(n,kind,ds,t,True) if kind==0 else geometry(0,kind,ds,t)
     r=run(0,ref,order,'full')
     x=run(n,pts,order,'full')
     y=x[-2:];b=r[-2:]
     err=lambda y:length(plus(y,b,-1))/length(b)
     print(order,n,kind,i,fixed,*x,err(y),r[3],err(mul(y,1/scale2)),scale2,*b)
