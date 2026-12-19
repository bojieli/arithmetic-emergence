from pathlib import Path
import csv,json
seen=set();rows=[]
for f in sorted(Path('results/1560').glob('*/*.out')):
 ref=Path('../../round1586/radii')/f
 if not ref.exists():continue
 orig=json.loads(ref.read_text())
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert len(data)==30
 for i,r in enumerate(data):
  b=orig[i//6]
  assert all(r[k]==b[k] for k in ['seed','h','dt','target'])
  if r['interval']=='late' and r['loc']!='pooled':assert abs(r['endpoint']-b[r['loc']])<1e-10
  assert abs(r['upper']-r['lower'])<1e-8 and r['upper']<=min(r['endpoint'],r['regression'])+1e-8
  rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt'],r['target'],r['interval']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['target'],r['interval'])==k and r['loc']=='pooled']
  print(k,len(g),'feasible',sum(r['upper']<=.0005 for r in g),'impossible',sum(r['lower']>.0005 for r in g),'max ppm individual, optimum, endpoints, regression',*[round(1e6*max(r[l] for r in g),3) for l in ['individual','upper','endpoint','regression']])
