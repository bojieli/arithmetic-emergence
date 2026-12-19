from math import sin,cos,sqrt,asin,pi,log,hypot
from functools import lru_cache
K0=.20890894205034952; C=12*(1+K0); h=.2; gamma=.001
eta=1+.04*(.2*log(84.79318771573914)-.8)
g0=2/(1+eta);g1=g0*eta
X0=1+eta;Y0=1+1/eta;Z0=eta+1/eta;D0=eta-1/eta
Hfast=.25*(1/g0+1/g1)**2
E2=.5*(g0**2+g1**2)
E3=.5*(g0**3+g1**3)
R0=E3/E2
free=Hfast*E2
gap2=K0*(5-sqrt(5))/2
gap1=.21591825714206953
def W(d):
 K=K0/(d*d);H=1+K0-K
 return K,H
def c(d):
 K,H=W(d)
 return sqrt(free*(H+.04*K))
@lru_cache(25000)
def wave(d,p,law='blend'):
 K,H=W(d);a=.2/d;x=a*p
 l1=4*K*sin(.5*x)**2;l4=4*K*sin(2*x)**2;l5=4*H*sin(2.5*x)**2
 v1=2*K*a*sin(x);v4=8*K*a*sin(4*x);v5=10*H*a*sin(5*x)
 lam=l1+l5;dl=v1+v5
 if law=='full':return lam,dl,lam,dl
 return lam,dl,.8*l1+.2*l4,.8*v1+.2*v4
def dispersion(d,sector,p,F=0,beta=1,law='blend',py=0):
 # first derivatives in p, py, F
 l,x,j,k=wave(d,p,law);m,y,w,z=wave(d,py,law)
 extra={'light':0.,'r1':gap1,'r2':gap2,'nx':gap2}[sector]/(d*d)
 l+=m+extra;j+=w+extra
 neutral=sector in ('light','nx');t=1-l/C if neutral else 1
 t2=t*t
 def parts(g):
  a=g*F;den=sqrt(1+a*a);b=a/den
  local=5*beta*(a/d)**4 if neutral else 0
  D=local-2*gamma*b*j
  A=1-(2*t*D/C if neutral else 0)
  B=-2*gamma*b*t2
  return l+D*t2,A*x+B*k,A*y+B*z,t2*((20*beta*a**3/d**4 if neutral else 0)-2*gamma*j/den**3)*g
 m0=parts(g0);m1=parts(g1)
 dx=-.04*m0[0];dy=-.04*m1[0]
 dz=Y0*dx+X0*dy+dx*dy;dd=dx-dy
 a=-(2*Z0+dz)*dz+(2*D0+dd)*dd
 assert 0<a<4,(d,sector,p,py,F,a)
 rate=asin(.5*sqrt(a))*d/.4
 f=.08*d/(.8*sqrt(a*(4-a)))
 u=f*((Z0+dz)*(Y0+dy)-(D0+dd));v=f*((Z0+dz)*(X0+dx)+(D0+dd))
 return rate,u*m0[1]+v*m1[1],u*m0[2]+v*m1[2],u*m0[3]+v*m1[3]
def massratio(F):
 def b(g):return g*F/hypot(1,g*F)
 return sqrt(1-2*gamma*(g0*g0*b(g0)+g1*g1*b(g1))/(2*E2))
