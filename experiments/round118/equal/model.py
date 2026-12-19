"""Periodic reference and trace invariants for the filtered bond interaction."""
import sys
from pathlib import Path
from functools import lru_cache
import decimal,cmath
import math
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round117'/'species'))
import equal as raw
from equal import D,k0,C,A,B,tau,eta,ga,gb,g0,trace,omega,root,R,fp
lstar=root(lambda t:-trace(t)-trace(C-t),0,'.01')
R0=R(D(0))
def F(x):return x*(fp(x)-D('.2'))
def linear(rows):
 rows=[row[:] for row in rows]
 for i,line in enumerate(rows):
  v=line[i]
  rows[i]=[x/v for x in line]
  for j,z in enumerate(rows):
   if i!=j:rows[j]=[x-z[i]*y for x,y in zip(z,rows[i])]
 return [row[-1] for row in rows]
@lru_cache(None)
def orbit(mu):
 v,a,b=mu*ga,A,B
 for _ in range(14):
  w=2*mu-v
  def coeff(x,y):
   p,q=F(x+y),F(x-y)
   d,e=fp(x+y),fp(x-y)
   return (p+q)/2,(p-q)/2,(d+e)/2,(d-e)/2
  f0,g1,d0,b0=coeff(v,a)
  f1,g2,d1,b1=coeff(w,b)
  rows=[[-100-d0-d1,-b0,b1,f0-f1-50*(w-v)],[-b0,C-25-d0,D(25),g1-25*(b-a)-C*a],
        [b1,D(25),C-75-d1,g2-25*(a-3*b)-C*b]]
  if max(abs(t[-1]) for t in rows)<D('1e-53'):
   return [(d0,b0,v),(d1,b1,w),(d1,-b1,w),(d0,-b0,v)],-(f0+f1)/2
  u,h,k=linear(rows)
  v+=u;a+=h;b+=k
 raise ValueError('orbit failed')
def mult(A,B):
 return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def adj(M):return [[M[1][1],-M[0][1]],[-M[1][0],M[0][0]]]
def plus(X,Y):return [[x+y for x,y in zip(a,b)] for a,b in zip(X,Y)]
def det(X):return X[0][0]*X[1][1]-X[0][1]*X[1][0]
def offdiag(t,k,a,b,g,h):
 # Factor out the common inverse amplitude 1/A.
 Z=a*0
 I=[[Z+1,Z],[Z,Z+1]]
 L=H=I
 J=G=[[Z,Z],[Z,Z]]
 for f,m in [(a+1,g/5),(1+1/a,h/(5*b)),(1+1/a,-h/(5*b)),(a+1,-g/5)]:
  U=[[f-t/25,Z-1],[Z+1,Z]]
  V=[[f-(k-t)/25,Z-1],[Z+1,Z]]
  X=[[m/25,Z],[Z,Z]]
  J=plus(mult(U,J),mult(X,H))
  G=plus(mult(V,G),mult(X,L))
  L=mult(U,L);H=mult(V,H)
 return det(plus(J,adj([[-x for x in row] for row in G])))
off=offdiag(lstar,C,eta,raw.r,ga,gb)/(A*A)
def Tp(t):
 x,y=1+eta-tau*t,1+1/eta-tau*t
 return -2*tau*(x+y)*(x*y-2)
def tracephi(t,charged,gamma=g0):
 x,y=1+eta-tau*t,1+1/eta-tau*t
 return 4*tau*gamma*t*(x*y*(ga*y+gb*x)-2*(x+y))*(1 if charged else (1-t/C)**2)
sp=(Tp(lstar)-Tp(C-lstar))/2
def shift(charged,gamma=g0):
 return -(tracephi(lstar,charged,gamma)+tracephi(C-lstar,charged,gamma))/(2*sp)
def transfer(l,e,P,charged,gamma=g0,blocks=False):
 rows,_=orbit(e*P)
 M=[[D(int(i==j)) for i in range(4)] for j in range(4)]
 for d,b,u in rows:
  s=2*gamma*u/(e*e+u*u).sqrt()
  def diag(t):return 2+tau*(d-t+s*t*(1 if charged else (1-t/C)**2))
  x,y=diag(l),diag(C-l)
  M=[[x*f-p+tau*b*h,f,y*h-w+tau*b*f,h] for f,p,h,w in M]
 M=[[f,p,-h,-w] for f,p,h,w in M]
 m=sum(M[i][i] for i in range(4))/2
 d=(sum(M[i][j]*M[j][i] for i in range(4) for j in range(4))+4)/2-m*m
 if blocks:return m,d,M[0][0]+M[1][1]-m
 return m,d
def rest(r,e):
 return e*e*k0*D(str(r))
if __name__=='__main__':
 print('star',lstar,'off',off,'scaled',off*A*A,'sp',sp,'half',(-off).sqrt()/abs(sp))
 print('s',shift(True),shift(False))
 for e in [D(1),D(1)/32,D(1)/4096]:
  for P in [D('.001'),D('.1'),D('1'),D('5')]:
   print(float(e),float(P),float(orbit(e*P)[1]),[float(transfer(lstar+P*shift(q),e,P,q)[1]/(e*P)**2) for q in [0,1]])
