import sys
sys.path.insert(0,'../../round331/local')
import law
from math import cos,sin,tau,sqrt,hypot
from itertools import product
from cmath import exp
from random import Random
dot=law.dot
def add(x,y,a=1):return [u+a*v for u,v in zip(x,y)]
def scale(x,a):return [u*a for u in x]
def norm(A):return sqrt(sum(sum(abs(t)**2 for t in x)for x in A))
def diff(A,B):return norm([add(x,y,-1)for x,y in zip(A,B)])
def mv(A,x):return [dot(a,x)for a in A]
def solve(M,r):
 # Partial pivoting. No mass regulator or inverse of the free zero mode.
 n=len(M);A=[list(x)+[y] for x,y in zip(M,r)]
 for j in range(n):
  k=max(range(j,n),key=lambda i:abs(A[i][j]))
  A[j],A[k]=A[k],A[j]
  assert abs(A[j][j])>1e-12
  for i in range(j+1,n):
   a=A[i][j]/A[j][j]
   for l in range(j+1,n+1):A[i][l]-=a*A[j][l]
 x=[0.]*n
 for j in reversed(range(n)):
  x[j]=(A[j][-1]-dot(A[j][j+1:n],x[j+1:]))/A[j][j]
 return x
def run(n,N,twist=False):
 sites=list(product(*(range(t)for t in N)))
 m=len(sites);I=range(m)
 index=dict(zip(sites,I))
 def cyc(x,y):return index[tuple((a-b)%l for a,b,l in zip(x,y,N))]
 dif=[[cyc(x,y)for y in sites]for x in sites]
 def shift(v,i,r):
  return [v[index[t[:i]+((t[i]+r)%N[i],)+t[i+1:]]]for t in sites]
 def lap(u,i,r):return add(add(scale(u,2),shift(u,i,r),-1),shift(u,i,-r),-1)
 def box(u,i):
  out=u
  for r in [-2,-1,1,2]:out=add(out,shift(u,i,r))
  return out
 k,J,a,b=law.law(n);H=.8/n
 def factor(u,i):
  out=u
  for j in (1,2,3):out=add(out,lap(u,j,10),(a if i==j else -b)/4)
  return out
 def L(u):
  out=[0.]*m
  for i in (1,2,3):
   out=add(out,lap(u,i,1),k)
   out=add(out,lap(factor(u,i),i,5),J)
  return out
 def f(u):
  for t in (law.m-2,2,law.m):u=add(scale(u,t),L(u),-.04)
  return scale(u,.02)
 phi=__import__('math').acos(law.z(law.metric(n,(tau/N[1],0,0))[0]))if twist else 0.
 def kinetic(u):
  if twist:
   a=add(scale(shift(u,0,1),exp(1j*phi)),shift(u,0,-1),exp(-1j*phi))
   return scale(add(add(a,u,-2),L(f(u)),2),1/H**2)
  return scale(add(scale(lap(u,0,1),-1),L(f(u)),2),1/H**2)
 def metric(u,i):return scale(f(add(scale(u,k),factor(box(box(u,i),i),i),J)),1/8)
 def filt(u):
  for i in (1,2,3):u=scale(box(box(u,i),i),1/25)
  return u
 unit=[1.]+[0.]*(m-1);col=kinetic(unit)
 F=[[col[d]for d in row]for row in dif]
 def ang(t):return tuple(u*tau/l for u,l in zip(t,N))
 def sym(q):return 2*(cos(q[0]+phi)-law.z(law.metric(n,q[1:])[0]))/H**2
 waves=[ang(u)for u in sites]
 phases=[[exp(1j*dot(p,x))for x in sites]for p in waves]
 kernel=[i for i,q in enumerate(waves)if abs(sym(q))<1e-8]
 gap=min(abs(sym(q))for q in waves if abs(sym(q))>1e-8)
 ferr=max(abs(sum(z.conjugate()*v for z,v in zip(row,col))-sym(q))for q,row in zip(waves,phases))
 V=[[0.]*m for _ in I];W=[[0.]*m for _ in I]
 B=[0.]*m
 harmonics=[((1,1,0,0),(1.,-.3,.4,-.2),.31),((1,-1,1,0),(4.,9.,-5.,2.),.87),((1,0,0,1),(-1.,.8,.6,.5),1.27)]
 if twist:
  harmonics.append(((1,-1,0,0),(-.8,.2,-.5,.4),-.23))
  harmonics+=[(tuple(-z for z in mode),h,-phase)for mode,h,phase in harmonics]
 for mode,h,phase in harmonics:
  P=ang(mode)
  E=[exp(1j*(dot(P,x)+phase))for x in sites]
  u=[z.real*(.5 if twist else 1.)for z in E]
  trace=scale(u,-h[0])
  for i in (1,2,3):trace=add(trace,metric(u,i),h[i])
  B=add(B,filt(trace),.25)
  g=law.metric(n,P[1:])[1]
  tint=-h[0]+dot(g,h[1:])
  coeff=[];adj=[]
  for q in waves:
   p=tuple(add(P,q))
   T,_,_,w=law.raw(n,(p[0]+phi,*p[1:]),(q[0]+phi,*q[1:]),2)
   v=sum(T[i][i]*h[i]for i in range(4))
   coeff.append(v/m);adj.append((v-w*tint*(sym(p)+sym(q))*.25)/m)
  for U,v in ((V,coeff),(W,adj)):
   vec=[dot(t,v)for t in zip(*phases)]
   for i in I:
    for j in I:U[i][j]+=.5*E[i]*vec[dif[i][j]]if twist else (E[i]*vec[dif[i][j]]).real
 def mat(fn):return [[fn(i,j)for j in I]for i in I]
 def fsum(V,W,g):return mat(lambda i,j:V[i][j]+g*W[i][j])
 predicted=mat(lambda i,j:V[i][j]-(B[i]+B[j])*F[i][j])
 C=mat(lambda i,j:B[i]*B[j]*F[i][j]-(B[i]+B[j])*V[i][j])
 D=mat(lambda i,j:B[i]*B[j]*V[i][j])
 asym=max(diff(v,[[z.conjugate()for z in row] for row in zip(*v)])/norm(v)for v in [F,V,W,C])
 print('box',n,'x'.join(map(str,N)),gap,ferr,max(map(abs,B)),asym,diff(W,predicted)/norm(W))
 assert max(asym,diff(W,predicted)/norm(W))<1e-10 and ferr<1e-9
 if twist:
  def inner(x,y):return sum(a.conjugate()*b for a,b in zip(x,y))
  keys=[index[(0,1,0,0)],index[(0,N[1]-1,0,0)]]
  assert sorted(keys)==kernel,(keys,kernel)
  P=[scale(phases[t],1/sqrt(m))for t in keys]
  Fp=mat(lambda i,j:F[i][j]+sum(x[i]*x[j].conjugate()for x in P))
  def proj(X):return [[inner(x,mv(X,y))for y in P]for x in P]
  def rec(X):
   v=[mv(X,x)for x in P]
   assert norm(proj(X))<1e-10
   return [[inner(x,solve(Fp,y))for y in v]for x in v]
  a=rec(V);b0=rec(W);c0=proj(C)
  err=diff(a,[add(x,y,-1)for x,y in zip(b0,c0)])
  print('twist',n,phi,gap,abs(a[0][1]),abs(b0[0][1]),abs(c0[0][1]),diff(a,b0),err)
  assert err<1e-8
  return
 e=scale([1.]*m,1/sqrt(m))
 Fp=mat(lambda i,j:F[i][j]+1/m)
 def recoil(v):
  t=mv(v,e)
  assert abs(dot(t,e))<1e-10
  y=solve(Fp,t)
  return dot(y,t)
 a=recoil(V);b0=recoil(W);contact=dot(e,mv(C,e))
 print('projection',n,a,b0,contact,b0-contact-a)
 assert abs(b0-contact-a)<1e-10
 rng=Random(335+n)
 source=[rng.uniform(-1,1)for i in I];det=[rng.uniform(-1,1)for i in I]
 for sign in (-1,1):
  for mag in (.4,.2,.1,.05):
   g=sign*mag
   R=[1-g*t for t in B]
   assert min(R)>.5
   K=fsum(F,V,g);Z=mat(lambda i,j:R[i]*K[i][j]*R[j])
   M1=fsum(F,W,g);M2=fsum(M1,C,g*g);M3=fsum(M2,D,g**3)
   E=[diff(Z,Q)/norm(K)for Q in (M1,M2,M3)]
   def apply(v):return [t*z for t,z in zip(R,v)]
   x=solve(K,source);y=solve(M3,apply(source));u=solve(M3,source)
   rel=hypot(*add(x,apply(y),-1))/hypot(*x)
   s=dot(x,det)
   tests=[abs(dot(det,v)-s)/max(abs(s),1e-15)for v in (apply(y),y,apply(u))]
   print('response',n,g,*['%.10g'%v for v in E+[rel]+tests])
   assert max(E[-1],rel,tests[0])<1e-7
if __name__=='__main__':
 for n,N in [(1,(3,7,2,2)),(4,(4,6,2,2)),(16,(3,9,2,2))]:run(n,N, "--twist" in sys.argv)
