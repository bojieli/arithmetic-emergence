import math as m
from scipy.integrate import quad
from scipy.optimize import brentq
def calc(d,g,S,R):
 C=S*m.gamma(d/2)/2
 K=d/(2*R**2);a=d*C*R**(d-2)/4;b=C*R**d*3**(-d/2)/6;c=g*(2/3)**(d/2)
 amp=brentq(lambda x:2*a*x+6*b*x**5-c,0,min(c/a,(c/b)**.2),xtol=1e-100)
 return K+a*amp**2+b*amp**6-c*amp,amp
def test(d,g,S):
 E,R,b=min((e,2.**j,b)for j in range(-12,31)for e,b in [calc(d,g,S,2.**j)])
 C=S*m.gamma(d/2)/2;B=(C*R**d)**(-.5)
 def integ(i):
  def f(x):
   u=B*m.exp(-x*x/2);v=b*m.exp(-x*x/2)
   return S*R**d*x**(d-1)*[u*u,(x*u/R)**2,.5*(x*v/R)**2,v**6/6,g*v*u*u,u**2.4][i]
  return quad(f,0,15,epsabs=1e-32,epsrel=1e-12)[0]
 M,K,G,V,I,J=[integ(i) for i in range(6)]
 assert abs(M-1)<1e-11 and abs(K+G+V-I-E)<1e-11*(K+G+V+I)
 U=(2*m.sqrt(K)/S)**.2*(2*m.sqrt(K)/(d-1))**((d-1)/5) if d<=6 else None
 assert J<=U*(1+1e-9)
 assert I-V<=5/6*g**1.2*U*(1+1e-9)
 if d>2:
  H=g*g/(2*S*(d-2))*(4*K/(d-2)**2)**((d-2)/2)
  assert I-G<=H*(1+1e-9)
 print(d,g,*['%.9g'%x for x in [S,R,b,E,K,G,V,I]],'negative' if E<0 else 'no')
print('D g S R amplitude E K G V attraction verdict')
for d in range(2,6):
 for S in (1,2*m.pi**(d/2)/m.gamma(d/2)):
  for g in (1,10,100):test(d,g,S)
