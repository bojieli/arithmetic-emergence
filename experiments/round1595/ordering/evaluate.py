import csv,json
from pathlib import Path
def key(r):return int(r['seed']),float(r['h']),float(r['dt']),float(r['target'])
refs={key(r):r for r in csv.DictReader(open('../../round1591/ratio/summary.csv')) if r['loc']=='exact'}
seen=set();rows=[]
for f in sorted(Path('results/1560').glob('*/*.out')):
 g=json.loads(f.read_text())
 if not all(key(r) in refs for r in g):continue
 assert f.name not in seen
 seen.add(f.name)
 for r in g:
  assert abs(r['full']-float(refs[key(r)]['scan']))<1e-6
  assert (r['before'] is not None and r['before']>500)==(r['obstruction'] is not None and (r['stop'] is None or r['obstruction']<r['stop']))
  rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:
  if r['obstruction'] is not None:print(*r.values())
