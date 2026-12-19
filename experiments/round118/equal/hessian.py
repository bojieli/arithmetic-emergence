"""Independent site and edge evaluation on 10 x 10 x 12 x 5 positions."""
from math import fsum,sqrt,sin,cos,pi
import random,json
from pathlib import Path
K0=.20890894205034952
C=12*(1+K0)
N=6000
def idx(x,y,t,z):return (((x%10)*10+y%10)*12+t%12)*5+z%5
coords=[(i//600,i//60%10,i//5%12,i%5) for i in range(N)]
def setup(e):
 edges=[]
 for i,(x,y,t,z) in enumerate(coords):
  k=K0*e*e
  for s,w in [(1,k),(5,1+K0-k)]:
   for j in (idx(x+s,y,t,z),idx(x,y+s,t,z+x*s),idx(x,y,t+s,z)):edges.append((i,j,w))
 return edges
def mean(v):
 return [x for i in range(0,N,5) for x in [fsum(v[i:i+5])/5]*5]
def lap(v):
 y=[0.]*N
 for i,j,w in edges:
  diff=w*(v[i]-v[j])
  y[i]+=diff;y[j]-=diff
 return y
def T(v):
 p=mean(v)
 return [x-y/C for x,y in zip(p,lap(p))]
def A(v):return [x-y/C for x,y in zip(v,lap(mean(v)))]
def dot(x,y):return fsum(a*b for a,b in zip(x,y))
def energy(u,e):
 s=T(u)
 v=A(u)
 weights=[x/sqrt(x*x+e*e) for x in s]
 return -.0005*fsum(w*(weights[i]+weights[j])*(v[i]-v[j])**2 for i,j,w in edges)
def test(e,ch):
 # mu/e = .31, spatially uniform checker has v=mu and all exact bond differences vanish.
 mu=.31*e
 state=[mu+(-1)**(x+y+t)*84.79318771573914 for x,y,t,z in coords]
 random.seed(1729)
 rnd=[random.uniform(-1,1) for _ in coords]
 m=mean(rnd)
 v=[x-y for x,y in zip(rnd,m)] if ch else m
 exact=-.002*mu/sqrt(mu*mu+e*e)*dot(v,A(lap(A(v))))
 def central(dx):
  plus=[x+dx*y for x,y in zip(state,v)]
  minus=[x-dx*y for x,y in zip(state,v)]
  return (energy(plus,e)+energy(minus,e)-2*energy(state,e))/dx**2
 coarse=central(.01*e)
 fine=central(.005*e)
 value=(4*fine-coarse)/3
 return dict(e=e,charged=ch,prediction=exact,observed=value,error=abs(value/exact-1))
out=[]
for e in [1.,1/32,1/1024]:
 edges=setup(e)
 for ch in [True,False]:out.append(test(e,ch))
print('relative Hessian error',max(r['error'] for r in out))
assert max(r['error'] for r in out)<1e-6
Path('hessian.json').write_text(json.dumps(out,indent=1)+'\n')
