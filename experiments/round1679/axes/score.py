import json,csv
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'));rows=[]
for f in files:
 ref=Path('../../round1675/sine')/f
 for r in json.loads(f.read_text()):
  if 'clean' in r and ref.exists():
   assert abs(r['clean']-max(b['maximum'] for b in json.loads(ref.read_text()) if b['site']=='sensor' and b['degree']==5))<1e-5
  rows.append(r)
print(len(files),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for r in rows:print(*[r.get(k) for k in ('seed','trial','noise','estimate','margin','exact','legible','gap','error','maximum','deviation','passed')])
