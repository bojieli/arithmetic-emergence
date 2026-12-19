"""Independent small-grid demonstration of a non-injective local reset."""
import json,math,itertools
from pathlib import Path
dt=.2;M=10
cells=list(itertools.product(range(M),repeat=3))
sites=[(*c,z) for c in cells for z in range(5)]
def evaluate(u,i):
 x,y,w,z=i;a=u[i];lap=0;bond=0
 for s in (-1,1,-5,5):
  k=.25 if abs(s)==1 else 1
  for j in [((x+s)%M,y,w,z),(x,(y+s)%M,w,(z+s*x)%5),(x,y,(w+s)%M,z)]:
   d=u[j]-a;lap+=k*d;bond+=k*d*d
 log=.1*math.log(max(a*a,1e-100))
 return lap+(log-1)*a,.5*bond+(1.1-log)*a*a
def step(u,p):
 return {i:2*u[i]-p[i]+dt*dt*evaluate(u,i)[0] for i in sites}
def energy(u,p,i):
 f,e=evaluate(u,i)
 return .5*(e+((u[i]-p[i])/dt+.5*dt*f)**2)
def error(a,b):return max(abs(a[i]-b[i]) for i in sites)
def projection(u):return {i:sum(u[(*i[:3],r)] for r in range(5))/5 for i in sites}
out=[]
for amplitude in (0.,.001,.01,.05):
 u={i:1+amplitude*math.cos(math.tau*i[3]/5) for i in sites}
 p=u.copy()
 lower=min(sum(energy(u,p,(*c,r)) for r in range(5))/5 for c in cells)
 assert lower>.55*math.exp(-16/10.1)
 U=projection(u);P=projection(p)
 if amplitude==0:ref=U
 states=[p,u]
 for t in range(24):states.append(step(states[-1],states[-2]))
 newer,older=states[-1],states[-2]
 for t in range(24):newer,older=older,step(older,newer)
 row=dict(amplitude=amplitude,min_energy=lower,input_gap=error(u,ref),reset_gap=max(error(U,ref),error(P,ref)),reverse_gap=max(error(newer,u),error(older,p)))
 assert row['reset_gap']<1e-14 and row['reverse_gap']<1e-11
 out.append(row)
print(out)
Path('reversibility.json').write_text(json.dumps(out,indent=1)+'\n')
