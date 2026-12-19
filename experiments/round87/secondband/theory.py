from math import log,sin,pi,acos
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
 a,b=900.,4000.
 for i in range(70):
  m=(a+b)*.5
  if angle(spatial(m))>theta:a=m
  else:b=m
 return (a+b)*.5
theta=angle(15)
center=inverse(theta)
def coefficients():
 z=basis(15)
 C=project(z,A,A)
 w=[]
 advance(15,2*C*z,2*C,seq=w)
 car=[-abs(f)**2*f/(80*a*a) for a,f in zip(orbit,w)]
 beta=project(z,*advance(15,0.,0.,car))*exp(-1j*theta)/C
 z=basis(center)
 v=[]
 advance(center,z,1,seq=v)
 dc=[-.05*abs(f)**2*p/(a*a) for a,f,p in zip(orbit,w,v)]
 pos=[-.025*f**2*p.conjugate()/(a*a) for a,f,p in zip(orbit,w,v)]
 alpha=project(z,*advance(center,0.,0.,dc))*exp(-1j*theta)
 g=abs(project(z,*advance(center,0.,0.,pos)))
 assert max(abs(alpha.real),abs(beta.real))<1e-8
 return alpha.imag,beta.imag,g
alpha,beta,g=coefficients()
if __name__=='__main__':
 print('theta,lambda,N',theta,center,period(theta))
 print('alpha,beta,g',alpha,beta,g)
 for ppm in (1000,500,300,150):
  e=(ppm*1e-6)**2
  print(ppm,'ticks',8*round(8/(g*e)),'band',*(period(theta+(beta-alpha+t*g)*e) for t in (1,0,-1)))
