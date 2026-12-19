import sys
sys.path.insert(0,'../../round340/match')
import match as M
from match import *
from statistics import median
from math import pi
a=[list(map(float,x.split())) for x in open('../../round340/match/speed.txt')]
for n in (4,8,16,32):
 c=M.prepare(n,6,2)
 for k in (0,1,2,-1):
  b=[r for r in a if r[0]==6 and r[1]==n and (k<0 or r[2]==k)and r[4]==2]
  assert len(b)==[12,32,24,68][k]
  print('total',n,k,len(b),median(x[8]for x in b),max(x[8]for x in b))
 # Same spatial phase, opposite temporal signs. Include off-diagonal free wave interference.
 for rho in (.1,.5,.9,1.):
  p=tuple(pi*rho*5*n*c for j in range(3))
  P=shell(n,0,p,1);Q=shell(n,0,p,-1)
  def deriv(x):
   return tuple(sin(v)*(1+2*sin(v/2)**2/3+8*sin(v/2)**4/15)*(n/.8 if not j else 5*n*c) for j,v in enumerate(L.ang(n,x)))
  d=deriv(plus(P,Q,-1))
  V=vertex(deriv(P),deriv(Q),0)
  def filter(x):
   b=[4*sin(y/2)**2 for y in L.ang(n,x)]
   b=[v*(1+v/12)for v in b]
   a=b[0];v=sum(b[1:])*(4*c)**2
   y=-(a+v)/12
   return 1+y/2+(a*a+a*v+v*v)/720-y*y/8
  V=scale(V,filter(P)*filter(Q)*filter(plus(P,Q,-1)))
  err=length(div(d,V))/(length(d)*size(V))
  print('free',n,rho,abs(P[0])*.8/n,length(d),size(V),err)
  if rho==1:assert abs(err-.5)<1e-12 and length(d)>0 and size(V)>0
