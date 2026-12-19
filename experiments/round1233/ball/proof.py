"""3D concentration bounds and positive-frequency radial examples."""
from flint import arb,ctx
from functools import lru_cache
ctx.prec=300
c=arb('.95').sqrt()
a=(arb(5).sqrt()-1)/4
b=(-arb(5).sqrt()-1)/4
def char(x):
 p,q,r=2-8*x,4-2*a-8*x,3-2*b-8*x
 return p*(q*r-1)-2*r
l,h=arb('.129'),arb('.130')
assert char(l)>0 and char(h)<0
for i in range(240):
 mid=(l+h)/2
 if char(mid)>0:l=mid
 else:
  assert char(mid)<0
  h=mid
mc=arb(l.mid(),(h-l).upper()).sqrt()
m1=((1-a)/4).sqrt()
print(mc.str(20),m1.str(20))
from flint import arb_mat
R=24
D=2*R/c
def upper(m,t):
 j=(t*t-D*D).sqrt()
 z=m*j
 B=(2/(arb.pi()*z*(1-3/(4*z*z)))).sqrt()*(1+3/(2*z))
 return m*m*R**3/(3*c**3*j)*B*(t+(arb(8)/5).sqrt()*R/c)/j
def cheb(x,C):
 p,q=arb(1),x
 y=C[0]+C[1]*x
 for a in C[2:]:
  p,q=q,2*x*q-p
  y+=a*q
 return y*(x+1)/10000
def witness(m,C):
 n=48;nx=22;K=arb('.2');v=arb(128);eta=arb('.9')
 x,w=zip(*(arb.legendre_p_root(n,j,True) for j in range(n)))
 k=[(u+1)*K/2 for u in x]
 f=[cheb(u,C) for u in x]
 h=[(m*m+(c*u)**2).sqrt() for u in k]
 den=sum(w[j]*K/2*f[j]**2 for j in range(n))
 a=[w[j]*K/2*f[j] for j in range(n)]
 def matrix(sin):
  return arb_mat([[a[j]*(h[j]*t).sin() if sin else a[j]*(h[j]*t).cos() for t in range(0,129,2)] for j in range(n)])
 co=matrix(False)
 si=matrix(True)
 rows=[]
 for i in range(nx):
  y,g=arb.legendre_p_root(nx,i,True)
  r=(y+1)*R/2
  b=(g*R/(2*arb.pi())).sqrt()
  u=[b*(r*z).sin() for z in k]
  rows.extend([u,[m*p/H for p,H in zip(u,h)],[c*(z*b*(r*z).cos()-p/r)/H for z,p,H in zip(k,u,h)]])
 P=arb_mat(rows)
 L=P*co;M=P*si
 ret=[sum(L[i,t]**2+M[i,t]**2 for i in range(nx*3))/den for t in range(65)]
 sample=min(ret)
 # Quadrature control using separate ellipses for r and each k
 d=K*eta.sinh()/2
 Lk=K*(1+eta.cosh())/2
 F=(1+eta.cosh())*sum(abs(g)*(i*eta).exp() for i,g in enumerate(C))/10000
 F0=2*sum(abs(g) for g in C)/arb(10000)
 M=(m*m-c*c*d*d).sqrt()
 amp=1+(m*m+c*c*Lk*Lk)/(M*M)
 # Angular integral bounds |j0|, |j1| ≤ exp(|Im kr|)
 A=K*K*R/arb.pi()*(R*Lk)**2*amp*(F*F0)*((R+c*v)*d).exp()
 ex=arb('1.5')
 B=K*K*R/arb.pi()*(K*R*(1+ex.cosh())/2)**2*3*F0*F0*(K*R*ex.sinh()).exp()
 err=(8*A*(-2*n*eta).exp()/(1-(-eta).exp())+4*B*(-2*nx*ex).exp()/(1-(-ex).exp()))/den
 band=(m*m+c*c*K*K).sqrt()-m
 # Piecewise linear interpolation error with second derivative bounded by band squared.
 rem=band**2/2
 minimum=sample-err-rem
 print('sample min',sample.str(12),'error',err.str(5),'time loss',rem.str(8),'lower',minimum.str(12))
 assert minimum>arb('.5')
for m,C in [(m1,[-21626,28535,7817,-10724,-5534,2743,1843]),(mc,[-21372,27205,7463,-12539,-5573,4206,2309])]:
 print('mass',m.str(12))
 for T in [256,480,496,512,600,2000]:
  q=upper(m,T)
  p=upper(m,T//2)
  z=(1+q/2+((q/2)**2+2*p*p).sqrt())/3
  print(T,'two',( (1+q)/2 ).str(12),'three',z.str(12))
 witness(m,C)
