import base64,json,csv,statistics
from pathlib import Path
import numpy as np
data={}
for p in Path('results').glob('*/*/*.out'):
 _,h,d,_,_,seed=p.stem.split('_')
 k=float(h),float(d),int(seed)
 assert k not in data
 x=json.loads(p.read_text())
 x['y']=np.frombuffer(base64.b64decode(x.pop('history'),validate=True),dtype='<f8').reshape(60001,2)
 data[k]=x
rows=[]
for (h,d,s),x in sorted(data.items()):
 if s==158 or (h,d,158) not in data:continue
 ref=data[h,d,158]
 assert x['control']==ref['control']
 for j,arm in enumerate(['full','perpendicular']):
  for start,sl in [(0,slice(0,30001)),(15000,slice(30000,None))]:
   y=x['y'][sl,j];z=ref['y'][sl,1]
   a=x['energy'][j]/ref['energy'][1]
   norm=np.linalg.norm
   ok=norm(y)>0 and norm(z)>0 and a>0
   r=dict(h=h,dt=d,seed=s,arm=arm,start=start,scale=a,relative=norm(y-a*z)/norm(y) if ok else float('inf'),copy=norm(y-z)/norm(y) if ok else float('inf'),cosine=y@z/(norm(y)*norm(z)) if ok else None,peak=max(abs(y-a*z)))
   rows.append(r)
   if start:print(h,d,s,arm,*[round(r[key],5) for key in ('scale','relative','copy','peak')])
print(len(rows)//4,'of 24 batches',len(data),'inputs',max((r['check'] for r in data.values()),default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h,d in sorted({(r['h'],r['dt']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['start'])==(h,d,15000)]
  b,c=g[::2],g[1::2]
  assert [r['seed'] for r in b]==[r['seed'] for r in c]
  print('late',h,d,len(c),statistics.median(r['relative'] for r in c),sum(r['relative']<1 for r in c),sum(r['relative']<r['copy'] for r in c),sum(r['relative']<f['relative'] for r,f in zip(c,b)))
