from math import fsum,sqrt,isfinite
from pathlib import Path
import json
h=.19671567867310397
def rms(v):
 return sqrt(fsum(x*x for x in v)/len(v))
def combine(a,b,s,t):
 assert len(a)==len(b)
 return [s*x+t*y for x,y in zip(a,b)]
forecasts={}
with Path('moments.txt').open() as f:
 for w in (152,160,168):
  mixed,direct=[],[]
  p=x=v=y=0.
  for n in range(10240):
   W,t,U,C,m,z=f.readline().split()
   assert int(W)==w and int(t)==n
   u,c,b,r=map(float,(U,C,m,z))
   x,p=2*x-p+h*h*(c*x+.2*b/u),x
   y,v=2*y-v+h*h*(c*y-r/(30*u*u)),y
   assert isfinite(x) and isfinite(y)
   if 7168<=n+1<=10240 and (n+1)%32==0:
    mixed.append(x)
    direct.append(y)
  forecasts[w]=(mixed,direct,combine(mixed,direct,1,1))
 assert not f.read()
observed={}
for row in Path('../oddmean/400.log').read_text().splitlines():
 if row.startswith('mean '):
  _,w,q,ramp,t,x=row.split()
  if 7168<=int(t)<=10240:
   observed.setdefault((int(w),int(q)),[]).append(float(x))
out=[]
for w in (152,160,168):
 a,b,c=forecasts[w]
 print(w,'terms',rms(a),rms(b),rms(c))
 cases=[]
 for q in (1,2,4):
  z=combine(observed[w,q],observed[w,-q],.5/q**3,-.5/q**3)
  def err(y):return rms(combine(y,z,1,-1))/rms(z)
  cases.append(dict(q=q,response=rms(z),error=err(c),mixed_only=err(a),direct_only=err(b)))
  print(q,rms(z),err(c),err(a),err(b))
 out.append(dict(width=w,mixed=rms(a),direct=rms(b),prediction=rms(c),cases=cases))
Path('results.json').write_text(json.dumps(out,indent=1))
