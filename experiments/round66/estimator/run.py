from pathlib import Path
from itertools import islice
from math import sqrt,remainder
import json
def slope(y):
 c=(len(y)-1)/2
 return sum((i-c)*v for i,v in enumerate(y))/sum((i-c)**2 for i in range(len(y)))
def rates(u):
 crossings=[]
 for i in range(60,600):
  a,b,c=u[i-2:i+1]
  d=u[i+1] if i+1<len(u) else 4*c-6*b+4*a-u[i-3]
  if (b<0)==(c<0):continue
  l,r=0,1
  for _ in range(40):
   x=(l+r)/2
   y=-a*x*(x-1)*(x-2)/6+b*(x+1)*(x-1)*(x-2)/2-c*(x+1)*x*(x-2)/2+d*(x+1)*x*(x-1)/6
   if (b<0)==(y<0): l=x
   else:r=x
  crossings.append((i+b/(b-c),i+(l+r)/2,1 if b<0 else -1))
 out=[]
 for start in [60,120,180]:
  for mode in [1,-1,0]:
   for interp in [0,1]:
    q=[c[interp] for c in crossings if c[0]>=start and (not mode or mode==c[2])]
    assert len(q)>=10
    out.extend([1/slope(q),(len(q)-1)/(q[-1]-q[0])])
 return out
out={}
for study,n in [('joint',1),('time',2),('mesh',2)]:
 with Path('../'+study+'/samples.txt').open() as f:
  for j in range(n):
   data={}
   for l in islice(f,180000):
    v,u,N,m,t,a,b,o,c=map(float,l.split()[:9])
    if m==0:data.setdefault((v,a,b),[]).append((u,remainder(c-o,300)))
   R={k:rates([x[0] for x in d]) for k,d in data.items()}
   primary=json.loads(Path('../'+study+'/results.json').read_text())
   if n>1:primary=primary[str(2**(j+1))]
   for v in [.25,.35,.45]:
    row=[]
    for r in primary:
     if v!=r['v']:continue
     a,b=r['a'],r['b']
     err=[x/y/r['predicted']-1 for x,y in zip(R[v,a,b],R[0,a,b])]
     assert abs(err[0]-r["error"])<1e-12
     row.append(dict(a=a,b=b,errors=err,stable=max(map(abs,err))<=.001,anypass=min(map(abs,err))<=.001,primarydiff=err[0]-r['error']))
    print(study,j,v,sum(r['stable'] for r in row),sum(r['anypass'] for r in row),max(abs(r['primarydiff']) for r in row),min(min(r['errors']) for r in row),max(max(r['errors']) for r in row))
    out[str((study,j,v))]=row
Path('results.json').write_text(json.dumps(out,indent=1))
