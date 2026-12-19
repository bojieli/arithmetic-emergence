from pathlib import Path
import csv,json
rows=[];seen=set()
for f in sorted(Path('results').glob('*/*.out')):
 ref=Path('../../round1583/projection')/f
 if not ref.exists():continue
 assert f.name not in seen
 seen.add(f.name)
 for r,b in zip(json.loads(f.read_text()),json.loads(ref.read_text()),strict=True):
  assert all(r[k]==b[k] for k in ['seed','h','eps','unequal','accepted'])
  assert r['initial']==b['initial'] or abs(r['initial']-b['initial'])<1e-8
  if r['accepted']:assert r['exact']==b['exact']
  rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
 for r in rows:
  if not r['accepted']:print(r)
