from math import pi,sqrt
import numpy as np
from scipy.special import erf
from scipy.integrate import simpson,cumulative_simpson
def check(S,g,M):
 R=16*S/g**2
 eps=g**4/(S**4*R**2)
 u=np.linspace(0,32,M+1)
 v=u.copy();v[0]=1
 base=erf(u)
 f=base.copy()
 for it in range(20):
  q=f**5/v**3
  h=cumulative_simpson(q,x=u,initial=0)
  j=cumulative_simpson((q/v)[::-1],x=-u[::-1],initial=0)[::-1]
  # first tail estimate assumes constant F beyond the integration domain
  nextf=base-eps*(h+u*(j+f[-1]**5/(3*u[-1]**3)))
  err=max(abs(nextf-f));f=nextf
  if err<5e-15:break
 assert err<1e-13 and min(f)>-1e-11 and max(f-base)<1e-13
 # enclose omitted tail using bounds on F on [32,infinity)
 C=1.5
 low=erf(32)-C*eps
 lower=h[-1]+low**5/(2*32**2);upper=h[-1]+1/(2*32**2)
 D=simpson(f*4*u*np.exp(-u**2)/sqrt(pi),x=u)
 V=simpson(f**6/v**4,x=u)+1/(3*32**3)
 # multiply equation by field; gradient plus integral of sixth power equals attraction
 energy=1.5/R**2-g**2/(S*R)*(.5*D+eps*V/3)
 assert 0<lower<=upper<C and energy<0
 return eps,lower,upper,energy,err,it
print('S g eps lower_loss_over_eps upper_loss_over_eps energy error iterations')
for S in (1,4*pi):
 for g in (1,.5,.25,.125):
  a,b=check(S,g,8192),check(S,g,16384)
  assert abs(a[1]-b[1])<1e-9 and abs(a[3]/b[3]-1)<1e-9
  print(S,g,*b)
