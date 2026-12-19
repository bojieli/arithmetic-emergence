import numpy as np
from scipy.integrate import quad
a=.0031655
lo,hi=1/(1+a),1/(1-a)
a1,a2,a3=a*15/8,a*10/np.sqrt(3),a*60
D1=a1*hi**3
D2=a2*hi**4+3*a1*a1*hi**5
D3=a3*hi**5+10*a1*a2*hi**6+15*a1**3*hi**7
N=2*hi*D2/3+D1**2
K0=N/lo**2
K1=(2*hi*D3/3+8*D1*D2/3)/lo**2+2*D1*N/lo**3
C0=(hi/lo)**2-1
C1=4*D1*hi**2/lo**3
print('constants D1,D2,D3,K0,K1,C0,C1',D1,D2,D3,K0,K1,C0,C1)
def edge(x):
 y=np.clip(x,0,1)
 return (y**4*(2.5+y*(-3+y))+np.maximum(x-1,0),y**3*(10+y*(-15+6*y)),30*y*y*(1-y)**2)
def inv(x,e):
 z=x.copy()
 for _ in range(5):
  p,b,d=edge(z);q,c,k=edge(z-2)
  z-=(z+e*(p-q)-x)/(1+e*(b-c))
 w=1/(1+e*(b-c))
 return z,w,-e*(d-k)*w**3
def coeff(x,e,rho):
 p,u,du=inv(x+rho,e);m,v,dv=inv(x-rho,e)
 g=(p-m)/(2*rho);k=u*v/g**2
 return k-1,k*(du/u+dv/v-(u-v)/(rho*g))
def test(sign,R=1):
 e=sign*a
 A=3+2*e
 def integrand(t):
  p,b,d=edge(t);q,c,k=edge(t-2)
  return e**2*(d-k)**2/(1+e*(b-c))**3
 ss=quad(integrand,0,3,points=[1,2],epsabs=1e-16)[0]
 print('sign',sign,'predicted L*velocity,terminal position',R**2*ss/3,R**2*ss*A/6)
 for L in [1,2,4,8,16,32,64,128,256]:
  r=R/L
  x=np.linspace(-r,A+r,65537)
  j,d=coeff(x,e,r)
  assert np.max(abs(j))<min(C0,K0*r*r)*1.00001
  assert np.max(abs(d))<min(C1,K1*r*r)*1.00001
  v=-L*np.trapezoid(j,x);q=-L*L*np.trapezoid((A+r-x)*j,x)
  print('L',L,'K0obs K1obs L*velocity terminal_position',np.max(abs(j))/r**2,np.max(abs(d))/r**2,L*v,q)
if __name__=='__main__':
 test(-1)
 test(1)
