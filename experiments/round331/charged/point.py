"""Cross-check summation of physical aliases against a direct harmonic Gram."""
from positive import *
def test(n,r):
 rng=Random(331+n+r)
 waves=[];expanded=[]
 for i in range(5):
  p=tuple(rng.uniform(-.5,.5)for _ in range(3))
  a=gram(n,r,p,i)
  x=(-1)**i*mode(n,r,p,i)[-1]
  c=exp(1j*rng.uniform(-pi,pi))
  waves.append((a,x,c))
  for j in range(5):
   P=(p[0]+tau*j/5,*p[1:]);A=gram(n,r,P,i)
   v=a[1];w=A[1]
   u=sum(b*exp(-1j*tau*j*l/5) for l,b in enumerate(v))/5
   U=inner(w,[b*exp(-1j*tau*j*l/5) for l,b in enumerate(v)])
   expanded.append((P,A,c*u,x,c*U))
 def weight(a,b,x,y):
  t=a[0];u=b[0]
  # Direct Gram evaluation, retaining the physical Fourier coefficients separately
  O=inner(a[1],b[1]);R=deriv(r,t)*deriv(r,u)
  V=(C-a[2])*(C-b[2])
  even=sum(g*V**(j//2)for j,g in enumerate(W)if j%2==0)
  odd=sum(g*V**(j//2)for j,g in enumerate(W)if j%2==1)
  Hz=R*(inner(a[4],b[4])*(even*O+odd*inner(a[5],b[5])).conjugate()).real
  return .5*(Hz+sin(x)*sin(y)*R*abs(O)**2)
 direct=[0j]*5;cell=[0j]*5
 for j,(p,a,c,x,u)in enumerate(expanded):
  for q,b,d,y,v in expanded:
   w=weight(a,b,x,y)
   for m in range(5):
    e=w*exp(1j*(q[0]-p[0])*m)
    direct[m]+=e*c.conjugate()*d
    if j%5==0:cell[m]+=e*u.conjugate()*v*inner(a[1],b[1])/5
 err=max(abs(a-b)for a,b in zip(direct,cell))/max(map(abs,direct))
 print(n,r,'%.9g'%err,'%.9g'%min(t.real for t in direct))
 assert err<1e-10 and min(t.real for t in direct)>0
print('n r rel_error min_density')
for n,r in product([1,4,16,64],[1,2]):test(n,r)
