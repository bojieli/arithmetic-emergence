"""Direct real-space versus Fourier dynamics and local charge conservation."""
from math import sin,cos,log,log1p,pi,fsum
from cmath import exp
from pathlib import Path
import json
K=.20890894205034952
dt=.2
gamma=.001
U=[84.79318771573914,35.209983648649875,-35.209983648649875,-84.79318771573914]
U+= [-x for x in U]
def test(p,steps):
 n=2*p;N=n**3;hs=list(range(1,(p+1)//2))
 def nbr(i):
  x=i%n;y=i//n%n;w=i//n//n
  for d in (1,-1,5,-5):
   c=K if abs(d)==1 else 1.
   yield (x+d)%n+n*(y+n*w),0,c
   yield x+n*((y+d)%n+n*w),d*x%p,c
   yield x+n*(y+n*((w+d)%n)),0,c
 links=[list(nbr(i)) for i in range(N)]
 def D(u):return [u[i]-sum(c*(u[i]-u[j]) for j,_,c in nh)/(12*(1+K)) for i,nh in enumerate(links)]
 def F(u):
  A=[fsum(u[p*i:p*i+p])/p for i in range(N)]
  S=D(A)
  b=[x/(1+x*x)**.5 for x in S]
  v=[x-A[k//p]+S[k//p] for k,x in enumerate(u)]
  T=[];means=[];weights=[]
  for i,nh in enumerate(links):
   m=0;z0=len(T)
   for z in range(p):
    k=p*i+z
    t=0
    for j,d,c in nh:
     diff=v[k]-v[p*j+(z+d)%p]
     t+=c*(b[i]+b[j])*diff
     m+=.5*c*diff*diff
    T.append(t)
   means.append(sum(T[z0:])/p)
   weights.append(means[-1]+m/p/(1+S[i]*S[i])**1.5)
  f=D(weights)
  return [gamma*(t-means[k//p]+f[k//p])+sum(c*(u[p*j+(k+d)%p]-u[k]) for j,d,c in links[k//p]) for k,t in enumerate(T)],b
 rot=[exp(2j*pi*i/p) for i in range(p)]
 h=[[rot[(-r*z)%p]/p for z in range(p)] for r in range((p+1)//2)]
 def project(a,r):return [sum(x*y for x,y in zip(h[r],a[k:k+p])) for k in range(0,len(a),p)]
 def rotate(a):
  c=[project(a,r) for r in [0]+hs]
  return [c[0][i].real+2*sum((c[r][i]*exp(.37j*r*r)*rot[(r*z)%p]).real for r in hs) for i in range(N) for z in range(p)]
 def residual(rows,reference):return max(abs(x-y) for x,y in zip(rows,reference))
 cur=[.016*cos(.023*k)+.019*sin(.09*(k//p))+sum(.004*cos(2*pi*r*k/p+.02*r*(k//p)) for r in hs) for k in range(p*N)]
 old=[x+sum(.001*sin(2*pi*r*k/p+.02*r*(k//p)) for r in hs) for k,x in enumerate(cur)]
 def increment(a,t,nonlinear):
  f,b=F(a)
  out=[]
  for k,x in enumerate(a):
   i=k//p
   sigma=-1 if (i%n+i//n%n+i//n//n)%2 else 1
   u=sigma*U[t%8]
   out.append(f[k]+(-.8+.2*log(abs(u)))*x+(.2*((u+x)*log1p(x/u)-x) if nonlinear else 0))
  return out,b
 rotation=[]
 for nonlinear in (False,True):
  f,_=increment(cur,0,nonlinear)
  g,_=increment(rotate(cur),0,nonlinear)
  rotation.append(residual(rotate(f),g))
 err=0;local=0;total=0;guard=0
 qstart={}
 for t in range(steps):
  f,b=increment(cur,t,False)
  nxt=[2*x-y+.04*z for x,y,z in zip(cur,old,f)]
  guard=max(guard,max(map(abs,nxt)))
  for r in hs:
   z=project(cur,r);u=project(old,r);w=project(nxt,r)
   start=[-(x.conjugate()*y).imag/dt for x,y in zip(u,z)]
   end=[-(x.conjugate()*y).imag/dt for x,y in zip(z,w)]
   if not t:qstart[r]=fsum(start)
   total=max(total,abs(fsum(end)-qstart[r]))
   for i,nh in enumerate(links):
    transfer=sum(c*(1-gamma*(b[i]+b[j]))*(z[j]*rot[r*d%p]-z[i]) for j,d,c in nh)
    expected=2*z[i]-u[i]+.04*(transfer+(-.8+.2*log(abs(U[t%8])))*z[i])
    err=max(err,abs(expected-w[i]))
    flux=sum(c*(1-gamma*(b[i]+b[j]))*(z[i].conjugate()*rot[r*d%p]*z[j]).imag for j,d,c in nh)
    local=max(local,abs(end[i]-start[i]+dt*flux))
  cur,old=nxt,cur
 out=dict(p=p,n=n,steps=steps,charge=qstart,peak=guard,rotation=rotation[0],log_rotation=rotation[1],step_error=err,local=local,total=total)
 print(out,flush=True)
 assert max(rotation[0],err,local,total)<1e-10 and guard<1 and rotation[1]>1e-10
 return out
Path('symmetry.json').write_text(json.dumps([test(5,32),test(9,4)],indent=1))
