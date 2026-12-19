import base64,csv,json,statistics
from pathlib import Path
import numpy as np
root=Path('../../round1462/even')
targets={(float(r['h']),float(r['dt']),int(r['seed']),r['arm'],int(r['start'])):r for r in csv.DictReader((root/'summary.csv').open())}
data={}
for p in Path('results').glob('*/*/*.out'):
 q=root/p
 if not q.exists():continue
 _,h,d,_,_,seed=p.stem.split('_')
 k=float(h),float(d),int(seed)
 assert k not in data
 x=json.loads(q.read_text())
 assert x['check']<1e-9
 data[k]=json.loads(p.read_text()),np.frombuffer(base64.b64decode(x['history'],validate=True),dtype='<f8').reshape(60001,2)
rows=[]
for (h,d,s),(weights,y) in sorted(data.items()):
 if s==158 or (h,d,158) not in data or (h,d,s,'full',0) not in targets:continue
 base,z=data[h,d,158]
 for j,arm in enumerate(['full','perpendicular']):
  f,g=np.array(weights[str(j)])/base['1']
  for start,sl in [(0,slice(0,30001)),(15000,slice(30000,None))]:
   r=targets[h,d,s,arm,start]
   def error(a):return np.linalg.norm(y[sl,j]-a*float(r['scale'])*z[sl,1])/np.linalg.norm(y[sl,j])
   assert abs(error(1)-float(r['relative']))<1e-10
   rows.append(dict(h=h,dt=d,seed=s,arm=arm,start=start,frequency=f,inverse=g,energy=error(1),dwell=error(f),action=error(g)))
print(len(rows)//4,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt'],r['arm'],r['start']) for r in rows}):
  group=[r for r in rows if (r['h'],r['dt'],r['arm'],r['start'])==k]
  print(*k,len(group),*[sum(r[m]<r['energy'] for r in group) for m in ('dwell','action')],*[round(statistics.median(r[m] for r in group),6) for m in ('energy','dwell','action')])
