from decimal import Decimal as D,getcontext
from functools import lru_cache
from pathlib import Path
from math import asin,sqrt,cos
import json
getcontext().prec=52
h=D('.2');dt=h*h;gamma=D('.001')
r=D('.41524542946407314085609063793194413791045534166494')
d=-r.ln()/250
eta=d+(d*d+1).sqrt()
C=25*(eta-r)-h;K=C/12-1
A=(5*(1+C+(r-1)/dt)).exp();B=r*A
R0=D('1.000006179461022')
def f(a):return a*(a.copy_abs().ln()/5-1)
def fp(a):return a.copy_abs().ln()/5-D('.8')
def both(F,a,x):return (F(a+x)+F(a-x))/2,(F(a+x)-F(a-x))/2
@lru_cache(None)
def orbit(phi):
 a,b,x=A,B,2*phi/(1+eta)
 for i in range(12):
  y=2*phi-x
  u,p=both(f,a,x);v,q=both(f,b,y)
  m,s=both(fp,a,x);n,t=both(fp,b,y)
  L=(b-a)/dt+C*a-u;M=(a-3*b)/dt+C*b-v
  Z=2*(y-x)/dt-p+q
  if max(abs(L),abs(M),abs(Z))<D('1e-43'):break
  z=[[C-25-m,D(25),-s,-L],[D(25),C-75-n,t,-M],[-s,t,-100-m-n,-Z]]
  for j in range(3):
   pivot=z[j][j];z[j]=[c/pivot for c in z[j]]
   for k in range(3):
    if k!=j:z[k]=[w-z[k][j]*c for w,c in zip(z[k],z[j])]
  a+=z[0][3];b+=z[1][3];x+=z[2][3]
 else:raise ValueError
 return [(m,s,x),(n,t,y),(n,-t,y),(m,-s,x)],-(p+q)/2
def transfer(l,e,P,rule):
 factors=[]
 for m,s,x in orbit(e*P)[0]:
  scale=e if rule=='new' else D(1)
  fac=1 if rule=='zero' else 1-2*gamma*x/(x*x+scale*scale).sqrt()
  factors.append((2+dt*(m-l*fac),2+dt*(m-(C-l)*fac),dt*s))
 def step(j):
  u,p,v,w=[D(int(j==i)) for i in range(4)]
  for a,b,c in factors:u,p,v,w=a*u-p+c*v,u,b*v-w+c*u,v
  return u,p,-v,-w
 T=[step(j) for j in range(4)]
 tr=sum(T[j][j] for j in range(4))
 tr2=sum(T[i][j]*T[j][i] for i in range(4) for j in range(4))
 y=tr/2
 return y,(tr2+4)/2-y*y,T
def frequency(l,e,P,rule):
 y,disc,_=transfer(l,e,P,rule)
 z=disc.sqrt()
 a,b=1+eta-dt*l,1+1/eta-dt*l
 target=1+((a*b)**2-(a+b)**2)/2
 x=min(((y+z)/2,(y-z)/2),key=lambda x:abs(x-target))
 assert -1<x<1
 return 2*asin(sqrt(float(1-x)/2))/(.8*float(e))
def calc(e,m,p,P):
 # stable sin^2 version, q=.2 epsilon p
 from math import sin
 q=float(e)*p*.2
 l=e*e*m+4*(1+K-K*e*e)*D(str(sin(2.5*q)))**2+4*K*e*e*D(str(sin(.5*q)))**2
 w=frequency(l,e,0,'zero')
 out=dict(e=float(e),m=float(m),p=p,P=float(P),w=w,J=float(orbit(e*P)[1]/e**3))
 for rule in ('zero','old','new'):
  y=[(1-frequency(l,e,s*P,rule)/w)/float(gamma*R0*P*s) for s in [1,-1]]
  out[rule]=dict(plus=y[0],minus=y[1],odd=sum(y)/2,even=(y[0]-y[1])/2)
 return out
if __name__=='__main__':
 out=[calc(D(1)/2**i,m,p,P) for i in range(8) for m in map(D,['.21591825714206947','.2887050573598009']) for p in (0,.5) for P in map(D,['.001','.01','.1'])]
 for x in out:
  if x['p']==0 and x['m']<.23:print(x['e'],x['P'],*[round(x[k][v],8) for k,v in [('old','odd'),('new','odd'),('new','plus'),('new','minus'),('zero','even')]],format(x['J'],'.5g'))
 Path('results.json').write_text(json.dumps(out,indent=1))
