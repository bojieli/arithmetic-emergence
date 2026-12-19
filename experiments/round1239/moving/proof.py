"""Moving 3D ball concentration bounds."""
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
def cap(t,beta,m,n):
 # Dimensionless separation of centers in units 2R.
 d=beta*t/D
 assert d>1 and (d+1)*D<t
 def F(x):return 8*x**3-9*x**4+2*x**6
 def A(x):return 12*x**2-12*x**3+arb(12)/5*x**5
 def C(x):return 6*x**4-arb(36)/5*x**5+arb(12)/7*x**7
 def cdf(s,offset):
  a=max(arb(0),offset)
  l=abs(offset);h=arb(1)
  return F(a)+((s*s-d*d)*(A(h)-A(l))+2*d*(F(h)-F(l))-(C(h)-C(l)))/(4*d)
 def curve(s):
  j=(t*t-(s*D)**2).sqrt()
  z=m*j
  assert z>1
  g=3/(4*z)
  amp=(2/(arb.pi()*z*(1-3/(4*z*z)))).sqrt()*((1+g*g).sqrt()+g)
  return (m*m*R**3*amp*(t+D*s)/(3*c**3*j*j))**2
 low=max(arb(0),d-1)
 total=arb(0);v=arb(0)
 for i in range(1,n+1):
  offset=arb(2*i-n)/n
  s=d+offset
  w=cdf(s,offset) if i<n else arb(1)
  assert w>v,(i,w,v,s,d)
  total+=(w-v)*curve(s)
  v=w
 return total.sqrt()
def result(m,t,beta,wt,n):
 q=cap(t,beta,m,n)
 v=wt*(1+q);u=1-2*wt
 p=cap(t//2,beta,m,n) if u>0 else arb(0)
 y=(v+u+((v-u)**2+8*p*p*wt*u).sqrt())/2
 return (q,p,y)
for beta,T,wt,goal in [('.25',256,'.5','.8'),('.50',256,'.5','.8'),('.25',600,'.375','.5'),('.5',768,'.375','.5'),('.25',560,'.375','.5'),('.75',1400,'.375','.5'),('.9',3000,'.375','.5')]:
 for m in [m1,mc]:
  a,p,y=result(m,T,arb(beta),arb(wt),512)
  print(beta,T,wt,m.str(9),a.str(10),p.str(10),y.str(12),y<arb(goal))
  assert y<arb(goal)
# Uniform cap proof using pointwise envelope. L=(1-beta)t, with L>=256, so
# t - (beta*t+D) = L-D, t + (beta*t+D) >= L+D.
def uniform(L):
 z=mc*(arb(L)**2-D*D).sqrt()
 g=3/(4*z)
 F=((1+g*g).sqrt()+g)/(1-3/(4*z*z)).sqrt()
 return m1**(arb(3)/2)*R**3/(3*c**3)*(2/arb.pi()).sqrt()*F/((L-D)**(arb(5)/4)*(L+D)**(arb(1)/4))
p,q=uniform(256),uniform(512)
w=arb(3)/8
v=w*(1+q);u=1-2*w
z=(v+u+((v-u)**2+8*p*p*w*u).sqrt())/2
print('uniform',p.str(10),q.str(10),z.str(12))
assert z<arb('.5')
