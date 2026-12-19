import json,csv
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 ref=Path('../../round1640/periodic')/f
 prev=Path('../../round1622/inferred')/f
 for r in json.loads(f.read_text()):
  if r['trial']==1622 and prev.exists():
   b=next(b for b in json.loads(prev.read_text()) if b['noise']==r['noise'])
   assert b['valid']==r['valid']
  if r['valid'] and ref.exists():
   assert abs(r['clean']-max(b['maximum'] for b in json.loads(ref.read_text()) if b['site']=='sensor'))<1e-5
  rows.append(r)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt'],r['trial'],r['noise']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['trial'],r['noise'])==key]
  print(key,len(g),sum(r['valid'] for r in g),sum(r.get('passed',False) for r in g),*[max((r[k] for r in g if r['valid']),default=None) for k in ('maximum','short','deviation')])
