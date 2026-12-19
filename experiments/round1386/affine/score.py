import json,csv
from pathlib import Path
files=sorted(Path('results/1370').glob('*/*.out'))
rows=[];checks=0;done=0
for f in files:
 g=Path('../../round1385/agreement')/f
 if not g.exists():continue
 prev={(r['noise'],r['eps'],r['detector']):r['peak'] for r in json.loads(g.read_text()) if r['method']=='end' and r['c']==1200 and r['peak'] is not None}
 data=json.loads(f.read_text())
 assert len(data)==2*len(prev)
 assert {(r['noise'],r['eps'],r['detector'],r['start']) for r in data}=={k+(s,) for k in prev for s in (1204,15004)}
 for r in data:
  (t,x,y),(u,z,w),(v,p,q)=r['witness']
  assert t<u<v and x<z<p
  bound=abs(w-y-(q-y)*(z-x)/(p-x))/2
  assert abs(bound-r['lower'])<1e-8 and abs(bound-r['upper'])<1e-7
  if r['start']==1204:
   assert abs(prev[r['noise'],r['eps'],r['detector']]-r['endpoint'])<1e-7
   checks+=1
  rows.append(r)
 done+=1
print(done,'of 24 batches',checks,'endpoint checks',len(rows),'verified bounds')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in sorted(rows,key=lambda x:(x['beta'],x['eps'],x['detector'],x['start'])):
  if r['noise']==1e-6 and r['eps'] in (0,.006):
   print(*[r[k] for k in ('beta','h','dt','eps','combined','detector','start')],round(r['lower'],7))
