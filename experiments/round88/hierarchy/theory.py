from math import log,sin,pi,acos,comb
from cmath import exp
A=84.7944954564049
B=35.207678554106884
h=.19671567867310397
orbit=(A,B,-B,-A,-A,-B,B,A)
def advance(l,x,y,forcing=None,seq=None):
 for i,a in enumerate(orbit):
  if seq is not None:seq.append(x)
  f=forcing[i] if forcing else 0.
  x,y=(2+h*h*(.2*log(abs(a))-.8-l))*x-y+h*h*f,x
 return x,y
def angle(l):
 return acos(min(1.,max(-1.,(advance(l,1.,0.)[0]+advance(l,0.,1.)[1])/2)))
def basis(l):
 return (exp(1j*angle(l))-advance(l,0.,1.)[1])/advance(l,1.,0.)[1]
def project(z,x,y):
 return (x-z.conjugate()*y)/(z-z.conjugate())
def inverse(theta):
 a,b=0.,.01
 for i in range(70):
  m=(a+b)*.5
  if angle(m)<theta:a=m
  else:b=m
 return (a+b)*.5
def spatial(n):return sin(pi/n)**2+4*sin(5*pi/n)**2
def period(theta):
 a,b=400.,4000.
 for i in range(70):
  m=(a+b)*.5
  if angle(spatial(m))>theta:a=m
  else:b=m
 return (a+b)*.5
theta=angle(15)
center=inverse(theta)
def harmonic(x,n,l):
 if (n-l)%2 or l>n:return 0j
 m=(n+l)//2
 return comb(n,m)*(x/2)**m*(x.conjugate()/2)**(n-m)
def coefficients(n,l):
 assert l>0
 center=inverse(theta*l*.5)
 z=basis(15)
 C=project(z,A,A)
 w=[]
 advance(15,2*C*z,2*C,seq=w)
 cn=[.2*(-1)**(n-1)/(n*a**n) for a in orbit]
 car=[c*harmonic(f,n+1,1)/(n+1) for c,f in zip(cn,w)]
 beta=project(z,*advance(15,0.,0.,car))*exp(-1j*theta)/C
 z=basis(center)
 v=[]
 advance(center,z,1,seq=v)
 dc=[c*harmonic(f,n,0)*p for c,f,p in zip(cn,w,v)]
 pos=[c*harmonic(f,n,l)*p.conjugate() for c,f,p in zip(cn,w,v)]
 alpha=project(z,*advance(center,0.,0.,dc))*exp(-1j*theta*l*.5)
 g=abs(project(z,*advance(center,0.,0.,pos)))
 assert max(abs(alpha.real),abs(beta.real))<1e-7
 return alpha.imag,beta.imag,g
if __name__=='__main__':
 for n in range(1,6):
  for l in range(n,0,-2):
   alpha,beta,g=coefficients(n,l)
   e=.01**n
   print(n,l,'g',g,'shift',beta*l*.5-alpha,'ticks',8*round(8/(g*e)),'P',period(theta*l*.5))
   if n>1:print(*(period(theta*l*.5+(beta*l*.5-alpha+u*g)*e) for u in (1,0,-1)))
