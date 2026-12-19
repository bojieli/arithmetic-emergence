import json,math
from pathlib import Path
from statistics import mean
ref=json.loads(Path('../../round77/secular/results.json').read_text())[0]['rows']
h=.19671567867310397
res=[]
for N,q in [(300,'1'),(500,'1'),(800,'1'),(400,'.125'),(400,'8')]:
 path=Path(f'{N}-{q}.log');a=float(q)
 logs={}
 for line in path.read_text().splitlines():
  if not line.startswith('mean '):continue
  _,k,s,t,v=line.split()
  logs[float(s),int(t)]=float(v)
 end=max(t for s,t in logs)
 x=y=0.;rows=[]
 for t in range(end):
  u=[84.7944954564049,35.20767855410689,35.20767855410689,84.7944954564049][t%4]
  j=a*(1 if t>=32 else .5-.5*math.cos(math.pi*t/32))/(N*.2)**3
  x,y=2*x-y+h*h*((-.8+.2*math.log(u))*x+j),x
  n=t+1
  if n%16:continue
  g=(logs[a,n]-logs[-a,n])*.5
  rows.append((n,g,g/x-1))
 f=N/400/a**(1/3)
 def at(seq,n):
  i=int(n/16)-1;s=n/16-i-1
  return (1-s)*seq[i]+s*seq[i+1]
 base=[at([p['measured'] for p in ref],n) for n in range(1000,8001,1000)]
 new=[f*at([r[1] for r in rows],(n-16)*f+16) for n in range(1000,8001,1000)]
 curve=math.sqrt(sum((x-y)**2 for x,y in zip(base,new))/sum(x*x for x in base))
 actual=[next(t for t,v,err in rows if t>256 and abs(err)>u) for u in [.01,.1]]
 pred=[(n-16)*f+16 for n in [2624,3824]]
 err=[t/p-1 for t,p in zip(actual,pred)]
 print(N,q,actual,pred,err,curve)
 res.append(dict(N=N,q=q,curve=curve,new=new,base=base,actual=actual,pred=pred,errors=err))
Path('results.json').write_text(json.dumps(res,indent=1))
