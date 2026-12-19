from solve import phase
from exact import *
from math import cos,pi,fsum
from functools import lru_cache
from random import Random
@lru_cache(None)
def params(d):
 f4=[2+.04*float(z) for z in f]
 K=.04*.20890894205034952/d**2
 G=[float(e[j%4])**2 for j in range(20*d)]
 B=[(3-2*r,[4-2*cos(2*pi*(j+r*i)/5) for i in range(5)]) for r in (1,2) for j in range(5)]
 return f4,K,G,B
def trajectory(d,a,u):
 F,K,G,B=params(d);z=a-u/(20*d);n=a
 p=[]
 for i in range(20*d):
  if abs(n)>.1:raise ArithmeticError
  p.append(.032*n/sqrt(1+n*n))
  n,z=F[i%4]*n-z-.04*n**5/d**4,n
 return p,fsum(x*y for x,y in zip(G,p))/fsum(G)
def read(d,a,u):
 F,K,G,B=params(d)
 p,avg=trajectory(d,a,u)
 m=[K*(1-2*y) for y in p]
 out=[0.]*20
 for sign,c in B:
  q=v=[1.,0.,0.,0.,0.]
  for t,z in enumerate(m):
   q,v=[F[t%4]*s-v[i]-z*(c[i]*s-q[i-1]-q[(i+1)%5]) for i,s in enumerate(q)],q
   if (t+1)%d==0:out[(t+1)//d-1]+=sign*q[0]/5
 return out
def estimate(d,obs,design,vac):
 a=u=0.
 for i in range(3):
  y=vac if i==0 else read(d,a,u)
  w=[x-y[j-1] for x,j in zip(obs,design['js'])]
  A,U=(fsum(x*y for x,y in zip(w,r)) for r in design['inverse'])
  a+=A;u+=U
  if max(abs(a),abs(u))>.05:raise ArithmeticError
 return a,u
def study(d,k,design):
 rows=json.loads(Path('examples.json').read_text())[str(d)]
 controls=[(float(v['a']),float(v['b'])*20*d) for v in rows.values()]
 g=Random(226+d*100)
 rows=controls+[(g.uniform(-.004,.004),g.uniform(-.004,.004)) for _ in range(32)]
 data=[(read(d,*t),trajectory(d,*t)) for t in rows]
 vac=read(d,0,0)
 err=[];state=[];ph=[]
 js=design['js']
 for t,(y,(p,mu)) in zip(rows,data):
  fit=estimate(d,[y[j-1] for j in js],design,vac)
  h,q=trajectory(d,*fit)
  err.append(abs(q-mu));state.append(max(abs(x-z) for x,z in zip(t,fit)))
  if t in controls:
   for r in (1,2):ph.append(abs(phase(d,r,p,[0.]*len(p))[0]-phase(d,r,h,[0.]*len(p))[0]))
 noiseless=dict(P=max(err),state=max(state),phase=max(ph))
 U,V=design['inverse']
 s=design['threshold']
 out={}
 for j,mul in enumerate((.1,1.,10.)):
  rng=Random(226+d*1000+10*k+j)
  errors=[]
  for t in rows[4:]:
   for i in range(512):
    z=[rng.gauss(0,s*mul*sqrt(8/5)) for _ in js]
    errors.append(fsum(x*y for x,y in zip(z,design['project'])))
  out[mul]=sqrt(fsum(x*x for x in errors)/len(errors))
 rng=Random(226+d*1000+10*k+3)
 errs=[];failed=0
 for i in range(128):
  y,(p,mu)=data[4+i%32]
  z=[y[j-1]+rng.gauss(0,s*sqrt(8/5)) for j in js]
  try:
   fit=estimate(d,z,design,vac)
   q=trajectory(d,*fit)[1]
  except ArithmeticError:
   failed+=1
   continue
  errs.append(q-mu)
 rms=sqrt(fsum(x*x for x in errs)/128) if not failed else None
 print(d,k,noiseless,out,rms,failed)
 return dict(noiseless=noiseless,linear=out,rms=rms,failed=failed)
if __name__=='__main__':
 ref=json.loads(Path('exact.json').read_text())
 def project(d,v):
  x,y=ref[d]['mean']
  return dict(**v,project=[x*a+y*b/(20*int(d)) for a,b in zip(*v['inverse'])])
 out={d:{k:study(int(d),j,project(d,v)) for j,(k,v) in enumerate(r.items())} for d,r in json.loads(Path('designs.json').read_text()).items()}
 Path('results.json').write_text(json.dumps(out,indent=1))
