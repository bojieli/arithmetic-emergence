import numpy as np,json
from cmath import exp
from math import tau,pi,sin,cos,sqrt
p=np.array([.23,.31,.37]);ex=np.array([1.,0.,0.]);idx=np.arange(5)
def hop(v,r,p,d,h):
 if d==0:return exp(1j*h*p[0])*np.roll(v,-h)
 if d==1:return np.exp(1j*h*(p[1]+tau*r*idx/5))*v
 return exp(1j*h*p[2])*v
def lap(v,r,p):
 return sum(v-hop(v,r,p,d,h)for d in range(3)for h in (-1,1))
def solve(r,p):
 H=np.array([lap(v,r,p)for v in np.eye(5)]).T
 assert np.max(abs(H-H.conj().T))<1e-12
 vals,V=np.linalg.eigh(H)
 return np.sqrt(vals),V*sqrt(5.)
def gaps(r):
 # Harper XY adjacency energy bands. All roots ordered by ascending energy.
 c=15-10*cos(tau*r/5)
 values=[]
 for t in [-4.,4.]:
  roots=np.roots([1.,0.,-10.,0.,c,-t])
  assert max(abs(roots.imag))<1e-10
  values.append(sorted(roots.real))
 for x,y in [(.1,.8),(.35,-.17),(.25,.16)]:
  w,V=solve(r,[x,y,0])
  z=4-w*w
  assert max(abs(z**5-10*z**3+c*z-2*cos(5*x)-2*cos(5*y)))<1e-10
 band=np.array(values)
 widths=np.min(band[:,1:],axis=0)-np.max(band[:,:-1],axis=0)
 return widths,min(widths)/(4*sqrt(12))
def resonances(r):
 a,V=solve(r,p)
 def f(k):return a[:,None]-solve(r,p-k*ex)[0][None,:]-2*sin(k/2)
 grid=np.linspace(0,pi,257);table=np.stack([f(k)for k in grid])
 found=[];miss=[]
 for i in range(1,5):
  for j in range(i):
   ok=False
   for m in range(len(grid)-1):
    l,h=grid[m:m+2]
    if table[m,i,j]*table[m+1,i,j]>0:continue
    for _ in range(56):
     t=(l+h)/2
     if f(t)[i,j]*f(l)[i,j]<=0:h=t
     else:l=t
    k=(l+h)/2
    err=float(f(k)[i,j]);assert abs(err)<1e-11
    b,W=solve(r,p-k*ex);ov=np.vdot(W[:,j],V[:,i])/5
    found.append((float(k),i,j,float(abs(ov)),err));ok=True
   if not ok:miss.append((i,j))
 return sorted(found),miss
def project(r,k,i,j,a,b,free):
 h,V=solve(r,p);l,W=solve(r,p-k*ex)
 u=V[:,i];v=W[:,j].conj();m=(u*v).mean()
 # Rephase the high mode to make the overlap positive.
 u=u*np.conj(m)/abs(m)
 m=(u*v).mean()
 s=h[i];t=l[j];w=2*sin(k/2);om=s-t
 ru=lap(u,r,p);rv=lap(v,-r,-p+k*ex)
 y=2*a*s*t*u*v-2*a*(u*rv+v*ru)
 for d in range(3):
  for sign in (-1,1):
   x=hop(u,r,p,d,sign);z=hop(v,-r,-p+k*ex,d,sign)
   if free:
    # d/dq_i [F(q_i)-F(q_j)]²/2 = F'(q_i)*(F(q_i)-F(q_j))
    y+=a*(u*(v-z)+v*(u-x)+u*v-x*z)
   else:y-=b*((u+x)*(v-z)+(v+z)*(u-x)+(u-x)*(v-z))
 physical=0j if free else -(a+b)*(s*s+t*t+w*w)*m
 artifact=a*(w*w-om*om)*m
 raw=y.mean()
 assert abs(raw-physical-artifact)<1e-9
 return s,t,w,om,m,physical,artifact,raw
def integrate(w,om,raw):
 # y''+w² y = raw exp(−i om t). Track (y'−i w y)e^(i w t)/t.
 y=z=0j;steps=1024;dt=tau/(steps*w);out=[]
 c=exp(-.5j*om*dt)
 for n in range(steps*16):
  r=raw*exp(-1j*n*om*dt)
  y1=z;z1=r-w*w*y
  y2=z+.5*dt*z1;z2=r*c-w*w*(y+.5*dt*y1)
  y3=z+.5*dt*z2;z3=r*c-w*w*(y+.5*dt*y2)
  y4=z+dt*z3;z4=r*c*c-w*w*(y+dt*y3)
  y+=dt*(y1+2*y2+2*y3+y4)/6;z+=dt*(z1+2*z2+2*z3+z4)/6
  if n+1 in [steps,4*steps,16*steps]:
   T=(n+1)*dt
   out.append((z-1j*w*y)*exp(1j*w*T)/T)
 return out
def pair(z):return [float(z.real),float(z.imag)]
results={}
for r in [1,2]:
 widths,bound=gaps(r)
 roots,miss=resonances(r)
 print('r',r,'band gaps',widths,'soft frequency exclusion',bound,'roots',len(roots),'miss',miss)
 k,i,j,m,err=next(z for z in roots if z[3]>1e-5)
 print('selected',k,i,j,m,err)
 tests=[]
 for frac in [1.,.5]:
  for a,b,free in [(1,0,0),(0,1,0),(-1,0,0),(1,-1,0),(1,-1,1)]:
   s,t,w,om,m,S,A,R=project(r,k*frac,i,j,a,b,free)
   data=integrate(w,om,R)
   delta=w-om
   ideal=[S if frac==1 else R*(exp(1j*delta*T)-1)/(1j*delta*T)for T in (tau/w,4*tau/w,16*tau/w)]
   error=max(abs(x-y)for x,y in zip(data,ideal))
   assert error<1e-6
   print(frac,a,b,free,'w1 w2 neutral',s,t,w,'raw physical alias',R.real,S.real,A.real,'abs response',*[abs(x)for x in data],'error',error)
   tests.append(dict(fraction=frac,a=a,b=b,free=free,s=s,t=t,w=w,ov=pair(m),physical=pair(S),artifact=pair(A),raw=pair(R),rates=list(map(pair,data)),error=float(error)))
 results[r]=dict(roots=roots,miss=miss,gaps=widths.tolist(),bound=bound,tests=tests)
json.dump(results,open('modes.json','w'),indent=1)
