"""Independent continuum radial integral. Uses no checker propagator numerics."""
from math import sqrt,pi,cos,sin,atan,fsum,log
from itertools import product
from collections import Counter
import json
K=.20890894205034952
A=1+K
T=.8
b=1+.04*(.2*log(84.79318771573914)-.8)
eta=((1+1/b)/2)**2*(1+b*b)/2
w=T*sqrt(eta*A)
den=2*pi*pi*A*A
def integral(m,h,P):
 # Integral p^2/(p^2+m^2)^2 (1-cos(w sqrt(p^2+m^2))) dp
 if not m:return pi*w/2,0.
 N=round(P/h)
 assert N%2==0
 def f(i):
  p=i*h
  return p*p/(p*p+m*m)**2*(1-cos(w*sqrt(p*p+m*m)))
 finite=h/3*(f(N)+fsum((2+2*(j%2))*f(j) for j in range(1,N)))
 tail=atan(m/P)/(2*m)+P/(2*(P*P+m*m))
 bound=2/(w*(P*P+m*m))
 return finite+tail,bound
groups=Counter((t.count(1),t.count(2)) for t in product((0,1,1,2,2),repeat=3))
result={}
for i in (.04,.02):
 total=err=0
 for (j,k),mult in groups.items():
  m=sqrt(K/A*4*(j*sin(pi/5)**2+k*sin(2*pi/5)**2))
  value,unc=integral(m,i,5000)
  total+=mult*value/den;err+=mult*unc/den
 result[i]=total
result['tail_bound']=err
result['massless']=pi*w/(2*den)
def acoustic(d,n):return 3/d*(1+K-K*(24/25)/n**2)
for n in (2,4):
 result[f'd2_per_doubling_n{n}']=T*T*eta/(4*pi*acoustic(2,n))*log(2)
result['d4_per_doubling']=625/(8*pi*pi*(.75*A)**2)*log(2)
print(json.dumps(result,indent=2))
