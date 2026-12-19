"""Directional derivative of the full epsilon=1 edge perturbation."""
from cases import *
from math import fsum,sqrt
from pathlib import Path
import json
n=10
V=n**3*5
def index(x,y,z,w):return z%5+5*(x%n+n*(y%n+n*(w%n)))
def edges(i):
 x=i//5%n;y=i//(5*n)%n;z=i%5;w=i//(5*n*n)
 for d in (-1,1,-5,5):
  c=K if abs(d)==1 else 1.
  yield index(x+d,y,z,w),c
  yield index(x,y+d,z+d*x,w),c
  yield index(x,y,z,w+d),c
links=[list(edges(i)) for i in range(V)]
def P(x):
 return [v for j in range(0,V,5) for v in [fsum(x[j:j+5])/5]*5]
def D(x):return [x[i]-fsum(c*(x[i]-x[j]) for j,c in ar)/(12*(1+K)) for i,ar in enumerate(links)]
def score(q,grad=False):
 mu=P(q);s=D(mu);v=[a-b+c for a,b,c in zip(q,mu,s)]
 b=[a/sqrt(1+a*a) for a in s]
 m=[.5*fsum(c*(v[i]-v[j])**2 for j,c in ar) for i,ar in enumerate(links)]
 if not grad:return fsum(a*u for a,u in zip(b,m))
 t=[fsum(c*(b[i]+b[j])*(v[i]-v[j]) for j,c in ar) for i,ar in enumerate(links)]
 dbm=[u/(1+a*a)**1.5 for u,a in zip(m,s)]
 dp=D(P([a+u for a,u in zip(t,dbm)]))
 g=[a-t0+d for a,t0,d in zip(t,P(t),dp)]
 assert abs(fsum(g)/fsum(dbm)-1)<1e-12
 return g
results=[]
for phase in (0.,1.1,-.9):
 q=[.4*cos(.01*i)+.3*sin(.17*i+phase)+.15 for i in range(V)]
 u=[sin(.28*i+phase)+.2 for i in range(V)]
 pred=fsum(a*b for a,b in zip(u,score(q,True)))
 der=[]
 for h in (1e-3,1e-4,1e-5):
  m=(score([a+h*b for a,b in zip(q,u)])-score([a-h*b for a,b in zip(q,u)]))/(2*h)
  der.append(abs(pred-m)/max(abs(pred),1e-12))
 assert der[-1]<1e-6
 results.append(dict(phase=phase,predicted=pred,relative=der))
print(results)
Path('verify.json').write_text(json.dumps(results,indent=1))
