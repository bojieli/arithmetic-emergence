import math,cmath,json
from pathlib import Path
K=.20890894205034952
r=1+.04*(.2*math.log(84.79318771573914)-.8)
g=[1,r,r,1]
delta=math.tau/5
def predict(m,b,nt,d=8):
 step=.2/d
 lam=2*(1-math.cos(delta))
 filt=1-K*lam/d**2/(12*(1+K))
 phase=[cmath.exp(1j*m*delta*x)for x in range(5)]
 def lap(v):
  return [4*v[5*x+y]-v[5*((x+1)%5)+y]-v[5*((x-1)%5)+y]-phase[x]*v[5*x+(y+1)%5]-phase[x].conjugate()*v[5*x+(y-1)%5] for x in range(5)for y in range(5)]
 A=[1.]+[0.]*24;B=[int(i%5==b)for i in range(25)]
 P=Q=[0.]*25
 Z=R=0j
 trace=[]
 for n in range(nt):
  gn=g[n%4];h=gn*g[(n+1)%4];dt=step*(1 if n else .5)*K*gn**2
  a=lap(A);l=lap(B)
  J=sum(v.conjugate()*z for v,z in zip(A,l))/25
  R+=dt*(-lam*Z+gn*filt*J);Z+=step*R/h
  P=[p-dt*z for p,z in zip(P,a)];Q=[p-dt*(z+lam*b0)for p,z,b0 in zip(Q,l,B)]
  A=[x+step*p/h for x,p in zip(A,P)];B=[x+step*p/h for x,p in zip(B,Q)]
  assert abs(Z.imag)<1e-12
  if (n+1)%d==0:trace.append(Z.real)
 return trace
def unit(v):
 norm=math.hypot(*v)
 return [t/norm for t in v]
def dot(x,y):return math.fsum(a*b for a,b in zip(x,y))
def make(n,d=8):
 R=[predict(m,b,n*d,d)for m in (1,2)for b in range(3)]
 Q=[];w=[0.]*n;diags=[]
 for v in R:
  u=v[:]
  for _ in range(2):
   for q in Q:
    z=dot(q,u);u=[a-z*b for a,b in zip(u,q)]
  q=unit(u);Q.append(q);diags.append(dot(q,v))
  scale=(1-dot(w,v))/diags[-1]
  w=[a+scale*b for a,b in zip(w,q)]
 assert max(abs(dot(x,w)-1)for x in R)<1e-7
 return dict(weights=w,diag=diags,noise=math.hypot(*w),worst=sum(map(abs,w)),traces=R)
if __name__=='__main__':
 for n in [16,24,32,40,48,60,80]:
  a=make(n);print(n,a['noise'],a['worst'],a['diag'][-1],max(abs(x)for x in a['weights']))
