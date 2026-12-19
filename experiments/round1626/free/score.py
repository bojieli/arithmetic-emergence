import csv,json
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'))
rows=[r for f in files for r in json.loads(f.read_text())]
print(len(files),'of 24 batches')
seen={}
for r in rows:
 key=r['seed'],r['h'],r['time'],r['radius']
 if key in seen:assert abs(seen[key]-r['free'])<1e-10
 seen[key]=r['free']
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt'],r['radius'],r['time']) for r in rows}):
  a=[r for r in rows if (r['h'],r['dt'],r['radius'],r['time'])==k]
  print(k,len(a),'max free, min native',max(r['free'] for r in a),min(r['native'] for r in a))
