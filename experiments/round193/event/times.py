import math,cmath,json
from pathlib import Path
K=.20890894205034952
r=1+.04*(.2*math.log(84.79318771573914)-.8)
g=[1,r,r,1]
delta=math.tau/5
def predict(m,b,nt,d=8,W=None):
 step=.2/d
 lam=2*(1-math.cos(delta))
 filt=1-K*lam/d**2/(12*(1+K))
 phase=[cmath.exp(1j*m*delta*x)for x in range(5)]
 def lap(v):
  return [4*v[5*x+y]-v[5*((x+1)%5)+y]-v[5*((x-1)%5)+y]-phase[x]*v[5*x+(y+1)%5]-phase[x].conjugate()*v[5*x+(y-1)%5] for x in range(5)for y in range(5)]
 A=[1.]+[0.]*24;B=[int(i%5==b)for i in range(25)]
 P=[v*W[1] for v in A];Q=[v*W[3] for v in B];A=[v*W[0] for v in A]; B=[v*W[2] for v in B]
 Z=R=0j
 def state():
  out=[]
  for V in [A,B]:
   norm=sum(abs(x)**2 for x in V)
   out.extend([sum(abs(x)**4 for x in V)/norm**2,sum((x.conjugate()*l).real for x,l in zip(V,lap(V)))/(8*norm)])
  return out
 trace=[state()]
 for n in range(nt):
  gn=g[n%4];h=gn*g[(n+1)%4];dt=step*(1 if n else .5)*K*gn**2
  a=lap(A);l=lap(B)
  J=sum(v.conjugate()*z for v,z in zip(A,l))/25
  R+=dt*(-lam*Z+gn*filt*J);Z+=step*R/h
  P=[p-dt*z for p,z in zip(P,a)];Q=[p-dt*(z+lam*b0)for p,z,b0 in zip(Q,l,B)]
  A=[x+step*p/h for x,p in zip(A,P)];B=[x+step*p/h for x,p in zip(B,Q)]
  assert abs(Z.imag)<1e-12
  trace.append(state())
 return trace
def reference(n=1600):
 _,W=json.loads(Path('launch.json').read_text())
 trace=[predict(i+1,0,n,W=W[4*i:4*i+4])for i in range(2)]
 norm=lambda v:v
 z=[norm(a+b)for a,b in zip(*trace)]
 gap,neighbor=min((math.dist(z[797],v),i)for i,v in enumerate(z)if i!=797)
 return z[797],gap,neighbor
if __name__=='__main__':print(reference())
