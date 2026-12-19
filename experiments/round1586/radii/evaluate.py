from pathlib import Path
import csv,json
seen=set();rows=[]
for f in sorted(Path('results/1560').glob('*/*.out')):
 ref=Path('../../round1561/timing')/f
 if not ref.exists():continue
 orig=json.loads(ref.read_text())
 assert f.name not in seen
 seen.add(f.name)
 for i,r in enumerate(json.loads(f.read_text())):
  for n,b in enumerate(orig[2*i:2*i+2]):
   assert all(r[k]==b[k] for k in ['seed','h','dt','target'])
   assert abs(r['raw']-b['lateSite'])<1e-9
   r[['low','high'][n]]=b.get('lateRate')
  rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt'],r['target']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['target'])==k]
  print(k,len(g),'split',sum(r['remote']>.0005>=r['core'] for r in g),'maximum ppm',*[round(1e6*max(r[l] for r in g),3) for l in ['raw','aligned','core','inner','remote','outer','velocity']])
