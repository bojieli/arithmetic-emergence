from beat import *
# Matrix divided differences of F in the eigenbasis of the finite cell
def improved(c,r,p,virtual):
 n=c.n;H=c.H;f,b=r
 states=c.spec(f,p[1:]);_,m,v=states[b]
 phases=c.phase(p[1:])
 def coord(x):return sum(a*exp(1j*x*(.2-i)) for a,i in zip(g.A,g.nodes))
 def deriv(x):return sum(1j*(.2-i)*a*exp(1j*x*(.2-i))for a,i in zip(g.A,g.nodes))/(C*n)
 def lambda0(m):return g.common(mul(phases,.2))+m/D/n**2
 def zeta(y):
  x=g.law(y);return law.z(x)
 def slope(y):
  x=g.law(y);a,t,w=[z-x/25 for z in (law.m-2,2,law.m)]
  return -g.slope(y)*(law.f(x)-x*(a*t+t*w+w*a)/1250)
 def ratio(x,y):return (zeta(x)-zeta(y))/(x-y) if abs(x-y)>1e-7 else slope((x+y)/2)
 Z=c.z(r,p);rec=1+(1-Z*Z)+(1-Z*Z)**2
 out=[mul(v,-sin(H*p[0])/H*rec)]
 for j,x in enumerate(phases):
  t=4*sin(.5*x)**2
  main=2*g.B*sin(x)*(1+t/6+t*t/30)/(n*C)
  dx=deriv(x)
  if j==0:dv=[-dx*v[(i+1)%5]-dx.conjugate()*v[(i-1)%5]for i in range(5)]
  else:dv=[-2*(dx*exp(1j*tau*f*i/5 if j==1 else 0j)).real*v[i]for i in range(5)]
  U=plus(mul(v,main),dv,K/n**2)
  G=mul(v,0.)
  for a,ma,u in states:
   val=-rec*ratio(lambda0(m),lambda0(ma))/H**2
   G=plus(G,u,val*dotc(U,u))
  out.append(G)
 Q=c.gap(r,p)*rec
 if virtual:
  def u(x):
   t=4*sin(x/2)**2
   return t*(1+t/12)
  a=u(H*p[0]);b=sum(map(u,phases))*(.8*C)**2+H**2*m
  for j,x in enumerate((H*p[0],*phases)):
   du=2*sin(x)*(1+4*sin(x/2)**2/6)
   dw=du*(H if j==0 else H*H*n*C)*(-1/12+((2*a+b) if j==0 else (a+2*b))/360)
   out[j]=plus(out[j],v,-rec*Q*dw/2)
 return out,Q,v
from contact import Coupled
from continuum_test import reference
class Mixed(Coupled):
 def __init__(self,n,virtual):
  super().__init__(n,'unfiltered')
  self.grad=lru_cache(None)(lambda r,p:improved(self,r,p,virtual))
 def pair(self,r,b,p,c,q,h=None):
  if h is not None:return super().pair(r,b,p,c,q,h)
  A,X,v=self.grad((r,b),p);B,Y,w=self.grad((r,c),q)
  d=self.d(plus(p,q,-1))
  z=dotc(v,w)*(lor(d,d)-X-Y)/4
  T=mtx(lambda i,j:.5*(dotc(A[i],B[j])+dotc(A[j],B[i]))+eta[i][j]*z)
  return scale(T,self.z((r,b),p)*self.z((r,c),q))
if __name__=='__main__':
 for ix,(i,j,ds) in enumerate(samples()):
  ref,_=reference(i,j,ds)
  for n in (4,8,16,32):
   for virtual in (0,1):
    z,v=Mixed(n,virtual).run(i,j,ds)
    print(ix,n,virtual,*z,length(plus(v,ref,-1))/length(ref),flush=True)
