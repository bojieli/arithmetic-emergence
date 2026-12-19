from pathlib import Path
import math,cmath,json
from statistics import mean
h=.19671567867310397
out=[]
for N in (400,800):
 L=math.sin(math.pi/N)**2+4*math.sin(5*math.pi/N)**2
 linear=[];x=y=0
 for t in range(320):
  field=[84.7944954564049,35.20767855410689,35.20767855410689,84.7944954564049][t%4]
  x,y=2*x-y+h*h*((-.8+.2*math.log(field)-L)*x+.0001),x
  linear.append(x)
 obs={}
 for line in Path(str(N)+'.bin').read_text().splitlines():
  s=line.split()
  m,k,t=map(int,s[:3])
  a,b,g=map(float,s[3:]);z=complex(a,b)
  r=obs.setdefault((m,k),[])
  assert t==len(r)+1
  pred=3*round(cmath.phase(z)*5/math.tau)%5 if abs(z)>1e-24 else None
  r.append((pred,g,math.sqrt(abs(z))))
 assert len(obs)==86
 for (m,k),r in obs.items():
  assert len(r)==320
  target=k//5*(k%5)%5
  diff=lambda z: math.sqrt(sum((p[1]-q)**2 for p,q in zip(r,z))/sum(q*q for q in z))
  out.append(dict(N=N,m=m,k=k,at20=r[21][0]==target,correct=sum(x[0]==target for x in r[2:]),abstain=sum(x[0]==None for x in r[2:]),error=diff(linear),ref=diff([u[1] for u in obs[3,0]]),peak=max(abs(x[1]) for x in r),theory=max(linear),lo=min(x[2] for x in r[2:]),hi=max(x[2] for x in r[2:])))
 for m in range(6):
  rows=[r for r in out if r['N']==N and r['m']==m]
  print(N,m,sum(r['at20'] for r in rows),sum(r['correct'] for r in rows),sum(r['abstain'] for r in rows),*[float('%.4g'%max(x[k] for x in rows)) for k in ['error','ref','peak','theory','hi']])
Path('results.json').write_text(json.dumps(out,indent=1))
