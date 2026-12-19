from math import sin,cos,acos,pi,sqrt
import cmath
A=84.7944954564049
B=35.20767855410689
h=.19671567867310397
orb=[A,B,-B,-A,-A,-B,B,A]
def mat(l,u,v,du=0,dv=0,coeff=None):
 import math
 for i,x in enumerate(orb):
  g=2+h*h*(.2*math.log(abs(x))-.8-l)
  f=.2*h*h*coeff[i]/x if coeff else 0
  du,dv=g*du-dv+f*u,du
  u,v=g*u-v,u
 return u,v,du,dv
def phi(l):
 return acos(min(1,(mat(l,1,0)[0]+mat(l,0,1)[1])/2))
def eig(l):
 a,c,*_=mat(l,1,0)
 d=mat(l,0,1)[1]
 return (cmath.exp(1j*phi(l))-d)/c
def project(z,x,y):
 return (x-z.conjugate()*y)/(z-z.conjugate())
def lam(ang):
 lo=0.;hi=.01
 for _ in range(60):
  mid=(lo+hi)/2
  if phi(mid)<ang:lo=mid
  else:hi=mid
 return (lo+hi)/2
def spatial(n):return sin(pi/n)**2+4*sin(5*pi/n)**2
def coefficient():
 import math
 z=eig(15)
 c=2*project(z,A,A)
 u,v=z*c,c
 w=[]
 for x in orb:
  w.append(u)
  u,v=(2+h*h*(.2*math.log(abs(x))-15.8))*u-v,u
 z=eig(central)
 _,_,du,dv=mat(central,z.conjugate(),1,coeff=w)
 return abs(project(z,du,dv))/2
target=phi(15)/2
central=lam(target)
rate=coefficient()
if __name__=='__main__':
 print(target,central,rate)
 for n in range(3660,3710,10):print(n,(phi(spatial(n))-target)/rate*1e6)
