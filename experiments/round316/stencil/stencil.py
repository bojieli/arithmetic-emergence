"""Apply all changes to R250 and R304 in this Python process only."""
import sys
sys.path.insert(0,'../../round304/ward')
import experiment,lattice,core
from math import sin,cos,sqrt
from cmath import exp
from functools import lru_cache
import os
variant=os.environ.get('STENCIL','mixed')
assert variant in ('base','axis','mixed','sixth')
kap=core.K;B=1+kap
m=2+core.eta+1/core.eta
Q0=2*m*(m-2);Q1=-2*m-(m-2)*(m+2);Q2=2*m
bt=(Q1/Q0+Q0/12)/25
ct=(Q2/Q0+Q1/6+Q0**2/90)/625
@lru_cache(None)
def ab(e):
 k=kap*e*e;J=B-k
 b=bt*(J+k/25)**2/J
 a=1/12+k/(7500*J)-b
 return (0.,0.)if variant=='base'else (a,0.)if variant=='axis'else (a,b)
@lru_cache(None)
def higher(e):
 if variant!='sixth':return 0.,0.,0.
 k=kap*e*e;J=B-k;a,b=ab(e)
 u=(2*bt*bt-ct)*(J+k/25)**3/J
 return 5*a/12-1/360-k/(360*5**6*J)+u,5*b/12-3*u,2*u
def factors(e,p):
 a,b=ab(e)
 z=[sin(5*y)**2 for y in p]
 if variant!='sixth':return [1+a*x-b*(sum(z)-x)for x in z]
 l,d,f=higher(e)
 return [1+a*x-b*(sum(z)-x)+l*4*sin(2.5*p[i])**2*x-d*(z[i-1]**2+z[i-2]**2)+f*z[i-1]*z[i-2] for i,x in enumerate(z)]
raw=core.features
@lru_cache(maxsize=12000)
def cached(r,band,e,p):
 if variant=='base':return raw(r,band,e,p)
 k=kap*e*e;J=B-k;a,b=ab(e)
 l6,d6,e6=higher(e)
 v=[]
 if r:v.append(sqrt(k*core.cell(r,*p[:2])[0][band]))
 for i,x in enumerate(p):
  for z in (1,-1):
   if not (r and i<2):v.append(sqrt(k/2)*(exp(1j*z*x)-1))
   d=sqrt(J/2)*(exp(5j*z*x)-1)
   v.append(sqrt(1-2*b-2*d6)*d)
   v.append(1j*z*sqrt(a)*sin(5*x)*d)
   if l6:
    v.append(sqrt(l6)*d*(exp(5j*z*x)-1)*1j*z*sin(5*x))
    v.append(-sqrt(e6)*d*sin(5*p[i-1])*sin(5*p[i-2]))
   if b:
    for l,y in enumerate(p):
     if l!=i:
      v.append(sqrt(b+d6)*cos(5*y)*d)
      if d6:v.append(sqrt(d6)*1j*z*d*cos(5*y)*sin(5*y))
 l=sum(abs(t)**2 for t in v)
 z,t,w=core.shape(l)
 return l,t,[z]+[u*w for u in v]
def features(r,band,e,p):return cached(r,band,e,tuple(p))
@lru_cache(None)
def metric(n,p):
 if not n:return (1,1,1,1)
 k=kap/n**2;J=B-k
 t=lattice.mul(p,.2/(n*lattice.c));l=features(0,0,1/n,t)[0]
 u=.04*l;f=.02*(m-2-u)*(2*m-(m+2)*u+u*u)
 return (1,*(sqrt(f/8*(k+J*x*(1+2*cos(y)+2*cos(2*y))**2))for x,y in zip(factors(1/n,t),t)))
core.features=features
lattice.metric=metric
