from pathlib import Path
import csv,json,math,statistics
from collections import defaultdict
files=sorted(Path('../../round1429/orthogonal/results').glob('*/*.out'))
out={}
errors=[]
for f in files:
 data=json.loads(f.read_text())
 for t in (4800,7500,15000,30000):
  g=[x for x in data['rows'] if x['stop']==t and x['noise']==1e-6]
  assert len(g)==5
  z,=[x for x in g if x['component']=='zero']
  key=z['h'],z['dt'],z['seed'],t
  assert key not in out
  r={k:z[k] for k in ('h','dt','seed','stop','fullOdd','perpOdd','fullEven','perpEven')}
  for mode in ['full','perpendicular']:
   p,m=sorted([x for x in g if x['component']==mode],key=lambda x:-x['eps'])
   assert (p['eps'],m['eps'])==(.006,-.006)
   for k in ['initial','nonneutral']:
    r[mode+k]=(p[k]+m[k])/2-z[k]
    r[mode+k+'Odd']=(p[k]-m[k])/2
   for suffix in ('','Odd'):errors.append(abs(r[mode+'initial'+suffix]-r[mode+'nonneutral'+suffix]))
  a,b=r['fullinitial'],r['perpendicularinitial']
  good=min(a,b,r['fullOdd'],r['fullEven'])>0
  r.update(valid=good,energyRatio=b/a if good else None,oddRatio=r['perpOdd']/r['fullOdd']*math.sqrt(a/b) if good else None,evenRatio=r['perpEven']/r['fullEven']*a/b if good else None)
  out[key]=r
assert max(errors,default=0)<1e-10
print(len(files),'of 24 batches',len(errors),'checks',max(errors,default=0))
if out:
 groups=defaultdict(list)
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,next(iter(out.values())));w.writeheader()
  for (h,d,s,t),r in sorted(out.items()):
   w.writerow(r)
   groups[h,d,t].append(r)
 for key,g in sorted(groups.items()):
  ok=[r for r in g if r['valid']]
  print(key,len(g),len(ok),sum(r['oddRatio']<1 for r in ok),sum(r['oddRatio']<r['evenRatio'] for r in ok),*[statistics.median(r[k] for r in ok) if ok else None for k in ('energyRatio','oddRatio','evenRatio')])
