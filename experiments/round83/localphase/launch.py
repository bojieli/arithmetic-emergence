"""Prepare the two traveling waves on the staggered branch. Uses Python standard library and C++17."""
import math as m, cmath, subprocess, tempfile, json
from pathlib import Path
from functools import cache
pi=m.pi
dt=.2
K=.20890894205034952
C=12*(1+K)
A,B=84.79318771573914,35.209983648649875
U=[A,B,-B,-A,-A,-B,B,A]
D=[.8-.2*m.log(abs(u)) for u in U[:4]]
def disp(k):
 return 4*(m.sin(2.5*k)**2+K*m.sin(.5*k)**2)
def pot(n,x):
 return 4*K*m.sin(pi*n*x/5)**2
@cache
def modes(n):
 # Even x basis (x=0, ±1, ±2) normalized with square root multiplicities.
 d=[2*K,2*K+pot(n,1),K+pot(n,2)]
 off=[-m.sqrt(2)*K,-K]
 def columns(t):
  x=(t-d[0])/off[0]
  y=((t-d[1])*x-off[0])/off[1]
  return x,y,(t-d[2])*y-off[1]*x
 roots=[]
 for i in range(-1,200):
  a,b=i*.01,(i+1)*.01
  if columns(a)[-1]*columns(b)[-1]<=0:
   r=root(lambda t:columns(t)[-1],a,b)
   x,y,_=columns(r)
   norm=m.sqrt(5/(1+x*x+y*y))
   g=norm/m.sqrt(2)
   roots.append((r,[norm,g*x,g*y,g*y,g*x]))
 assert len(roots)==3
 return roots
def root(f,a,b):
 y=f(a)
 assert y*f(b)<=0
 for j in range(65):
  x=(a+b)/2
  if y*f(x)>0:a=x
  else:b=x
 return (a+b)/2
def theta(l,full=False):
 a,b,c,d=1.,0.,0.,1.
 for v in D:
  t=2-dt*dt*(l+v)
  a,b,c,d=t*a-c,t*b-d,a,b
 ang=m.acos(max(-1,min(1,(a+d)/2)))
 if not full:return ang
 z=(cmath.exp(1j*ang)-a)/b
 w=[z,1.]
 for v in D:
  w.append((2-dt*dt*(l+v))*w[-1]-w[-2])
 return ang,w
def launch(q,p):
 out=[]
 for i,j,k in [(1,0,p*q),(2,2,(2*p-1)*q)]:
  lo=modes(i)[j]
  th,z=theta(lo[0]+disp(k),True)
  out.append([[x*(r if i==1 else r.conjugate()) for x in lo[1]] for r in z[:2]])
 return ' '.join(f'{s.real} {s.imag}' for t in range(2) for x in range(5) for s in (out[0][t][x],out[1][t][x]))

