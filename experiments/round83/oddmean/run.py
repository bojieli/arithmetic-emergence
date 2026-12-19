from math import sqrt,fsum,isfinite
from pathlib import Path
import json
def dot(a,b):return fsum(x*y for x,y in zip(a,b))/len(a)
def rms(a):return sqrt(dot(a,a))
def lincomb(a,b,p,q):return [p*x+q*y for x,y in zip(a,b)]
traces={}
for row in Path('400.log').read_text().splitlines():
 if row.startswith('mean '):
  _,w,g,r,t,x=row.split()
  assert r=='816' and isfinite(float(x))
  traces.setdefault((int(w),int(g)),[]).append((int(t),float(x)))
assert len(traces)==18
Y={}
for k,curve in traces.items():
 assert [t for t,x in curve]==list(range(32,12288+817,32))
 Y[k]=[x for t,x in curve if 7168<=t<=10240]
O={(w,g):lincomb(y,Y[w,-g],.5,-.5) for (w,g),y in Y.items() if g>0}
E={(w,g):lincomb(y,Y[w,-g],.5,.5) for (w,g),y in Y.items() if g>0}
out=[]
for w in (152,160,168):
 odd=[rms(O[w,g]) for g in (1,2,4)]
 even=[rms(E[w,g]) for g in (1,2,4)]
 err=[rms(lincomb(O[w,2*g],O[w,g],1,-8))/rms(O[w,2*g]) for g in (1,2)]
 ratio=odd[-1]/even[-1]
 control=odd[-1]/rms(O[160,4])
 print(w,odd,even,err,ratio,control)
 out.append(dict(width=w,odd=odd,even=even,error=err,ratio=ratio,control=control))
corr=dot(O[152,4],O[168,4])/(rms(O[152,4])*rms(O[168,4]))
print('cosine',corr)
Path('results.json').write_text(json.dumps(dict(results=out,cosine=corr),indent=1))
