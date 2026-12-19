import sys,cmath
sys.path.insert(0,'../../round335/radiation')
import weights as W
from emit import *
from functools import lru_cache
from math import dist
sg=(-1,-1,1,1)
axes=[norm(x)for x in [(1,2,3),(1,-3,2),(-2,3,1),(4,1,2),(2,4,-1),(-1,1,4)]]
def geo(n):
 c=sqrt(law.metric(n,(0,0,0))[1][0])/L.c
 return c,[ (x[0],*mul(x[1:],c)) for x in W.balanced(n,None)]
def maxabs(A):return max(abs(v)for row in A for v in row)
def anti(A):return mtx(lambda i,j:A[i][j]-A[j][i])
def skewsize(A):return maxabs(anti(A))
def lin(A,v):return tuple(dot(a,v)for a in zip(*A))
def summ(v):return tuple(map(sum,zip(*v)))
def shift(x,j,a):return tuple(v+(a if i==j else 0)for i,v in enumerate(x))
def real(A):return mtx(lambda i,j:A[i][j].real)
def change(X,i,x):return [x if j==i else y for j,y in enumerate(X)]
def grad(phi,x,eps):return tuple(phi(shift(x,j,1j*eps)).imag/eps for j in I)
def boost(n,x,y,u,v,variant):
  D=plus(x,y,-1);e=(.8/n)**2/24
  T=vertex(x,y,0)
  alpha=1-e*dot(D,D) if variant!='notscale' else 1.
  L=mtx(lambda i,j:int(i==j)-(e*D[i]*D[j]if (not i)!=(not j)and variant!='notboost'else 0))
  return mtx(lambda i,j:alpha*sum(L[i][a]*T[a][b]*L[j][b]for a in I for b in I)/cmath.sqrt(u*v))
def elastic(n,mode,X,side=1,variant='full',eps=1e-22):
 # Canonical coordinates have the same linearized transfer in all four slots.
 c=geo(n)[0];h=.2/n;H=4*h;G=c*L.c
 a=lambda x:(H*x[0],*mul(x[1:],h/G))
 law.sin,law.cos=cmath.sin,cmath.cos
 def F(p):return 2*(cmath.cos(p[0])-law.z(law.metric(n,p[1:])[0]))/H**2
 def weight(x):
  y=1-cmath.cos(x[0]*H)
  return (1+y/6+19*y*y/360)**2 if mode else 1.
 def Z(x):
  p=a(x);k,J,A,B=law.law(n);l=law.metric(n,p[1:])[0]
  y=[law.sin(5*v)**2 for v in p[1:]];t=[4*law.sin(2.5*v)**2 for v in p[1:]]
  u=law.m-2-l/25;r=2-l/25;v=law.m-l/25
  g=law.f(l)-l*(r*v+u*v+u*r)/1250
  def dl(i,x):
   return 2*k*law.sin(x)+10*J*law.sin(5*x)*(1+(A+B)*y[i]-B*sum(y)+law.cos(5*x)*((A+B)*t[i]-B*sum(t)))
  return (-2*law.sin(p[0])/H,*(2*h*g*dl(i,v)/(H**2*G) for i,v in enumerate(p[1:])))
 def ZW(x):return mul(Z(x),weight(x))
 def J(x):
  vals=[Z(shift(x,j,1j*eps))for j in I]
  return mtx(lambda i,j:vals[i][j].imag/eps)
 @lru_cache(None)
 def hard(x,y):
  p,q=a(x),a(y);r=law.sub(p,q)
  g=law.metric(n,r[1:])[1];Gs=[1,*map(cmath.sqrt,g)]
  if variant in ('boost','notboost','notscale'):return boost(n,x,y,weight(x),weight(y),variant)
  if variant in ('lorentz','match','matchF','matchpoly'):
   v=vertex(x,y,0)
   if variant=='lorentz':return v
   if variant=='matchpoly':return scale(v,prod(1-(1-cmath.cos(t[0]*H))/6 for t in (x,y)))
   return scale(v,1/cmath.sqrt(weight(x)*weight(y)))
  v,_,_,w=law.raw(n,p,q,2 if variant!='nocurl'else 0)
  u=0 if variant=='raw'else .25*w*(F(p)+F(q))
  scale0=cmath.sqrt(weight(x)*weight(y)) if variant!='nofilter'else 1.
  if variant=='nobox':scale0/=w
  return mtx(lambda i,j:scale0*(v[i][j]/(Gs[i]*Gs[j])-u*eta[i][j]))
 def E(X):
  D=plus(X[side],X[side+2],-1)
  den=lor(D,D) if variant in ('lorentz','flatprop','match','matchpoly')else F(a(D))
  return contract(hard(X[0],X[2]),field(hard(X[1],X[3]),den))
 try:
  A=E(X).real
  GA=[grad(lambda y:E(change(X,i,y)),x,eps)for i,x in enumerate(X)]
  z=[tuple(y.real for y in Z(x))for x in X]
  w=[weight(x).real for x in X]
  dw=[grad(weight,x,eps)for x in X]
  Hs=[J(x)for x in X]
 finally:law.sin,law.cos=sin,cos
 return A,GA,z,w,dw,Hs
def recoil(X,z,r,path):
 q,u=X[2:]
 a=norm(plus(q[1:],u[1:],-1))
 if path==1:a=norm(plus(a,(.3,-.4,.6)))
 if path==2:a=norm(plus(a,(.6,.2,-.3)))
 b=mul(r[1:],-.4 if path==2 else 0)
 v,w=[mul(x[1:],-1/x[0])for x in z[2:]]
 t=(-r[0]+dot(w,r[1:])-dot(plus(v,w,-1),b))/dot(plus(v,w,-1),a)
 dq=plus(b,a,t);du=mul(plus(r[1:],dq),-1)
 return [(0,)*4]*2+[(dot(v,dq),*dq),(dot(w,du),*du)]
def parts(n,X,d,path=0):
 A,GA,z,w,dw,Hs=d
 c=geo(n)[0]
 S=summ([mul(z[i],w[i]*sg[i])for i in I])
 D=[recoil(X,z,tuple(int(j==k)for k in I),path)for j in I]
 # i is the incident transfer index and j the output divergence component
 intrinsic=mtx(lambda i,j:c/4*sum(w[t]*z[t][j]*GA[t][i]for t in I))
 gradw=mtx(lambda i,j:c*A/8*sum(z[t][j]*dw[t][i]for t in I))
 sym=mtx(lambda i,j:c*A/4*sum(w[t]*(.5*Hs[t][i][j]-eta[i][j])for t in I))
 pathA=mtx(lambda i,j:c/4*S[j]*sum(dot(GA[t],D[i][t])for t in I))
 pathS=mtx(lambda i,j:c*A/4*sum(sg[t]*(w[t]*lin(Hs[t],D[i][t])[j]+z[t][j]*dot(dw[t],D[i][t]))for t in I))
 total=add(add(intrinsic,gradw),add(sym,add(pathA,pathS)))
 return total,intrinsic,gradw,sym,pathA,pathS,mul(S,A/4)
if __name__=='__main__':
 print('mode n skew hard weight sym pathA pathS path_delta1 path_delta2 side_invariance max_D0')
 for mode in [0,1]:
  for n in (4,8,16,32,64):
   c,X=geo(n);d=elastic(n,mode,X)
   x=parts(n,X,d)
   paths=[parts(n,X,d,j)[0]for j in (1,2)]
   other=parts(n,X,elastic(n,mode,X,0))[0]
   print(mode,n,*['%.11g'%a for a in [*map(skewsize,x[:6]),*(skewsize(add(y,x[0],-1))for y in paths),maxabs(add(other,x[0],-1)),length(x[-1])]])
