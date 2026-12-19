from pathlib import Path
import json
def rows(p):
 out={}
 for line in Path(p).read_text().splitlines():
  k,*v=line.split()
  out[k]=list(map(float,v))
 return out
v=rows('audit.txt');r=rows('records.txt')
from cases import manifest
matches=[]
for k,d in manifest().items():
 if d['mode']==0 and len(set(d['weights']))==1:
  matches.append(max(abs(x-y) for x,y in zip(r[k],v[f"direct{d['d']}"])))
h=.19671567867310397
loss=-8*(h*h/4)**4
print('direct',matches,'tick4',loss)
twists=[]
for typ in ['lin','large','small']:
 for q in range(3):
  a,b=[v[f'twist{q}{z}{typ}'] for z in range(2)]
  early=max(abs(x-y) for x,y in zip(a[:4],b[:4]))
  err=a[4]-b[4]-(loss if q else 0.)
  twin=max(abs(x-y) for x,y in zip(a,v[f'twist{(2*q)%5 if q<2 else 1}0{typ}']))
  neutral=max(abs(x-y) for x,y in zip(b,v['twist01'+typ]))
  print(typ,q,early,err,twin,neutral)
  twists.append(dict(q=q,typ=typ,early=early,tick4=a[4]-b[4],err=err,twin=twin,neutral=neutral))
  if typ=='lin':assert max(early,abs(err),twin,neutral)<1e-12
replicas=[v[f'replica{j}'] for j in range(65)]
peaks=[max(map(abs,p)) for p in zip(*replicas)]
assert max(peaks[:3])<1e-8 and min(map(abs,replicas[2][-2:]))>1e-7
assert len(matches)==3 and max(matches)<1e-12
print('replicas',peaks)
Path('audit.json').write_text(json.dumps(dict(direct=matches,loss=loss,twists=twists,peaks=peaks,replicas=replicas),indent=1)+'\n')
