from law import *
import cmath, random
from math import acos
def cross(a,b):return [a[i-2]*b[i-1]-a[i-1]*b[i-2]for i in range(3)]
def unit(x):return [v/sqrt(dot(x,x)) for v in x]
def triple(n,t,pol):
 h=.2/n;H=4*h
 p=lambda x:tuple(2*pi*r*h/80 for r in x)
 y=p((3,-1,4));k=p(t);x=tuple(r+s for r,s in zip(y,k))
 g=metric(n,k)[1];v=[sqrt(r)*2*sin(s/2)/h for r,s in zip(g,k)]
 a=unit(cross(v,[1,0,0]));b=unit(cross(v,a))
 e=[[(a[i]*a[j]-b[i]*b[j]if not pol else a[i]*b[j]+b[i]*a[j])/sqrt(2*g[i]*g[j])for j in range(3)] for i in range(3)]
 def coupling(s,r):
  T=raw(n,(s,*x),(r,*y),2)[0]
  return sum(e[i][j]*T[i+1][j+1]for i,j in product(range(3),repeat=2))
 l=coupling(0,0);r=(coupling(pi,0)-l)*H**2/4
 assert abs(coupling(1.2,-.51)-l-r*4*sin(.855)**2/H**2)<1e-10
 return H,[z(metric(n,p0)[0])for p0 in (x,y,k)],l,r
def P(x):return x[0]*x[1].conjugate()
def vertex(a,b,c,H,l,r,f):return l*f(b)-r*(f(a)-2*f(b)+f(c))/H**2
def tensor(u):return u[2]
def grad(a,b,c,H,z,l,r,g,case='both'):
 t=vertex(a,b,c,H,l,r,tensor);s=vertex(a,b,c,H,l,r,P)
 x,y,w=b
 terms=[t*y,t.conjugate()*x,s]
 if case=='no recoil':terms[:2]=[0,0]
 if case=='no source':terms[2]=0
 return [g*q-(e-2*r0*v+d)/H**2 for e,v,d,r0,q in zip(a,b,c,z,terms)]
def inner(a,b):return sum(x.conjugate()*y for x,y in zip(a,b)).real
def value(X,H,z,l,r,g):
 out=0.
 for i,b in enumerate(X):
  a=X[i-1];c=X[(i+1)%len(X)]
  out+=sum((abs(x-y)**2-2*(1-v)*abs(y)**2)/H**2 for x,y,v in zip(a,b,z))
  out+=2*g*(b[2].conjugate()*vertex(a,b,c,H,l,r,P)).real
 return out
def vary(spec,rng):
 H,z,l,r,g=spec
 rand=lambda:complex(rng.uniform(-.1,.1),rng.uniform(-.1,.1))
 X=[[rand()for j in range(3)]for i in range(7)]
 G=[grad(X[i-1],X[i],X[(i+1)%7],*spec)for i in range(7)]
 e=0.
 for j in range(3):
  D=[[rand()if j==k else 0j for k in range(3)]for i in range(7)]
  v=lambda step:value([[u+t*step for u,t in zip(b,d)]for b,d in zip(X,D)],*spec)
  e=max(e,abs((v(.001)-v(-.001))/.002-2*sum(inner(x,y)for x,y in zip(G,D))))
 return e
def charges(a,b,H,z,l,r,g):
 x,y,h=a;X,Y,B=b
 first=(x.conjugate()*X+y.conjugate()*Y).imag/H
 second=(x.conjugate()*X+h.conjugate()*B).imag/H
 return first,second+g*r*(h.conjugate()*P(b)+P(a).conjugate()*B).imag/H,second
def evolve(spec,phase,case):
 H,z,l,r,g=spec
 b=[.1+.02j,.08-.06j,.09*cmath.exp(1j*phase)]
 a=[u*cmath.exp(1j*acos(v))for u,v in zip(b,z)]
 I=charges(a,b,*spec)
 err=[0.]*3;iters=0;res=0
 peak=0.
 for i in range(round(32/H)):
  c=[2*u*v-w for u,v,w in zip(b,z,a)]
  for j in range(40):
   delta=grad(a,b,c,*spec,case)
   if max(map(abs,delta))<1e-13:break
   c=[x+H*H*d for x,d in zip(c,delta)]
  else:raise ArithmeticError('fixed point')
  peak=max(peak,*map(abs,c));res=max(res,*map(abs,delta));iters=max(iters,j)
  err=[max(x,abs(y))for x,y in zip(err,sub(charges(b,c,*spec),I))]
  a,b=b,c
 return b,err,peak,iters,res
if __name__=='__main__':
 rng=random.Random(33103)
 for n,t,p,g,phase in product((1,4,16),[(1,3,4),(2,2,1),(4,-2,5)],range(2),(.1,.2),(.13,1.71)):
  spec=(*triple(n,t,p),g)
  e=vary(spec,rng)
  free=evolve((*spec[:-1],0.),phase,'both')[0]
  end,err,peak,iters,res=evolve(spec,phase,'both')
  A=evolve(spec,phase,'no recoil');B=evolve(spec,phase,'no source')
  print(n,t[0],p,g,phase,e,*err,peak,iters,res,*map(abs,sub(end,free)),A[1][1],B[1][1],abs(A[0][0]-end[0]),abs(B[0][2]-end[2]))
